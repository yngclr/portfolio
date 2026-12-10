/**
 * Ellen's booking calendar: Google Apps Script backend.
 * Runs on your Google account, reads your Google Calendar's busy times,
 * and books calls with a Google Meet link + email invite.
 * Setup: see booking/SETUP.md. Change the settings below any time, then Deploy > Manage deployments > Edit > New version.
 */
const CONFIG = {
  TIMEZONE: 'Asia/Manila',          // your working time zone
  CALENDAR_ID: 'primary',           // your main Google Calendar
  LENGTH_MIN: 30,                   // call length
  BUFFER_MIN: 15,                   // free gap kept before/after your other events
  NOTICE_HOURS: 12,                 // earliest booking: this many hours from now
  DAYS_AHEAD: 30,                   // how far ahead people can book
  // Working hours per weekday (1 = Monday ... 7 = Sunday), in TIMEZONE. Empty list = day off.
  // 20:00-24:00 Manila = 7-11 AM New York / 4-8 AM Los Angeles, same weekday.
  HOURS: {
    1: [['20:00', '24:00']],
    2: [['20:00', '24:00']],
    3: [['20:00', '24:00']],
    4: [['20:00', '24:00']],
    5: [['20:00', '24:00']],
    6: [],
    7: [],
  },
  TITLE: 'Discovery call: {name} x Ellen',
  NOTIFY_ME: true,                  // also email you a summary when someone books
};

/* ---------- web app entry points ---------- */
function doGet(e) {
  try {
    if ((e.parameter.action || '') !== 'slots') return json_({ ok: true, service: 'booking' });
    return json_({ ok: true, slots: openSlots_().map(d => d.toISOString()) });
  } catch (err) {
    return json_({ ok: false, error: String(err) });
  }
}

function doPost(e) {
  const lock = LockService.getScriptLock();
  try {
    const d = JSON.parse(e.postData.contents || '{}');
    if (d.website) return json_({ ok: true });                         // honeypot: bots fill it
    const name = String(d.name || '').trim().slice(0, 100);
    const email = String(d.email || '').trim().slice(0, 200);
    if (!name || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return json_({ ok: false, error: 'invalid' });
    const start = new Date(d.start);
    if (isNaN(start)) return json_({ ok: false, error: 'invalid' });

    lock.waitLock(15000);                                              // one booking at a time
    const free = openSlots_().some(s => s.getTime() === start.getTime());
    if (!free) return json_({ ok: false, error: 'taken' });

    const end = new Date(start.getTime() + CONFIG.LENGTH_MIN * 60000);
    const business = String(d.business || '').trim().slice(0, 200);
    const notes = String(d.notes || '').trim().slice(0, 2000);
    const description = [
      'Booked from ellen-portfolio website.',
      '',
      'Name: ' + name,
      'Email: ' + email,
      business ? 'Business: ' + business : '',
      notes ? '\nWhat they need help with:\n' + notes : '',
      d.tz ? '\nTheir time zone: ' + d.tz : '',
    ].filter(Boolean).join('\n');

    const event = Calendar.Events.insert({
      summary: CONFIG.TITLE.replace('{name}', name),
      description: description,
      start: { dateTime: start.toISOString() },
      end: { dateTime: end.toISOString() },
      attendees: [{ email: email, displayName: name }],
      conferenceData: { createRequest: { requestId: Utilities.getUuid(), conferenceSolutionKey: { type: 'hangoutsMeet' } } },
      reminders: { useDefault: true },
    }, CONFIG.CALENDAR_ID, { conferenceDataVersion: 1, sendUpdates: 'all' });

    if (CONFIG.NOTIFY_ME) {
      const when = Utilities.formatDate(start, CONFIG.TIMEZONE, "EEE d MMM yyyy, h:mm a '(" + CONFIG.TIMEZONE + ")'");
      MailApp.sendEmail(Session.getEffectiveUser().getEmail(), 'New discovery call: ' + name + ', ' + when,
        description + '\n\nMeet: ' + (event.hangoutLink || 'see calendar event'));
    }
    return json_({ ok: true, meet: event.hangoutLink || '' });
  } catch (err) {
    return json_({ ok: false, error: String(err) });
  } finally {
    try { lock.releaseLock(); } catch (x) {}
  }
}

/* ---------- availability ---------- */
function openSlots_() {
  const now = new Date();
  const until = new Date(now.getTime() + (CONFIG.DAYS_AHEAD + 1) * 864e5);
  const fb = Calendar.Freebusy.query({
    timeMin: now.toISOString(), timeMax: until.toISOString(), timeZone: 'UTC',
    items: [{ id: CONFIG.CALENDAR_ID }],
  });
  const busy = ((fb.calendars[CONFIG.CALENDAR_ID] || {}).busy || [])
    .map(b => [new Date(b.start).getTime(), new Date(b.end).getTime()]);
  return computeSlots_(now.getTime(), busy, CONFIG, offsetFor_);
}

// "+08:00"-style UTC offset of TIMEZONE on a given YYYY-MM-DD
function offsetFor_(ymd, tz) {
  return Utilities.formatDate(new Date(ymd + 'T12:00:00Z'), tz, 'XXX');
}

/**
 * Pure slot calculator (kept free of Google services so it can be tested).
 * nowMs: current time; busy: [[startMs, endMs], ...]; offsetFn(ymd, tz) -> "+08:00".
 */
function computeSlots_(nowMs, busy, cfg, offsetFn) {
  const out = [];
  const earliest = nowMs + cfg.NOTICE_HOURS * 3600e3;
  const step = cfg.LENGTH_MIN * 60000, buf = cfg.BUFFER_MIN * 60000;
  const seen = {};
  for (let i = 0; i <= cfg.DAYS_AHEAD + 1; i++) {
    const probe = new Date(nowMs + i * 864e5);
    const off0 = offsetFn(probe.toISOString().slice(0, 10), cfg.TIMEZONE);
    const ymd = new Date(probe.getTime() + offsetToMs_(off0)).toISOString().slice(0, 10);  // date in TIMEZONE
    if (seen[ymd]) continue;
    seen[ymd] = true;
    const off = offsetFn(ymd, cfg.TIMEZONE);
    const wd = ((new Date(ymd + 'T12:00:00Z').getUTCDay() + 6) % 7) + 1;                 // 1=Mon..7=Sun
    (cfg.HOURS[wd] || []).forEach(([a, b]) => {
      const midnight = Date.parse(ymd + 'T00:00:00' + off);
      const mins = t => { const [h, m] = t.split(':'); return (+h * 60 + +m) * 60000; };  // '24:00' = end of day
      const from = midnight + mins(a), to = midnight + mins(b);
      for (let s = from; s + step <= to; s += step) {
        if (s < earliest || s > nowMs + cfg.DAYS_AHEAD * 864e5) continue;
        const clash = busy.some(([bs, be]) => s < be + buf && s + step > bs - buf);
        if (!clash) out.push(new Date(s));
      }
    });
  }
  return out;
}

function offsetToMs_(off) {
  const m = /^([+-])(\d\d):?(\d\d)$/.exec(off);
  if (!m) return 0;                                                    // "Z"
  return (m[1] === '-' ? -1 : 1) * (+m[2] * 60 + +m[3]) * 60000;
}

function json_(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}

/* Run this once from the editor to grant permissions and see your open slots in the log. */
function testSlots() {
  const s = openSlots_();
  Logger.log(s.length + ' open slots. First few: ' + s.slice(0, 5).map(d => Utilities.formatDate(d, CONFIG.TIMEZONE, 'EEE d MMM h:mm a')).join(', '));
}
