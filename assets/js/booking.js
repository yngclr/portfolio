/* Booking calendar (contact.html#book)
   Talks to the Google Apps Script in booking/Code.gs:
     GET  <api>?action=slots        -> { ok, slots: ["2026-12-14T01:00:00.000Z", ...] }
     POST <api>  {start,name,...}    -> { ok, meet } or { ok:false, error }
   With no API set it shows a demo on localhost, and the email/WhatsApp fallback everywhere else. */
(() => {
  const root = document.querySelector('.bk');
  if (!root) return;
  const api = root.dataset.api.trim();
  const local = /^(localhost|127\.0\.0\.1)$/.test(location.hostname);
  const demo = !api && (local || new URLSearchParams(location.search).has('demo'));
  if (!api && !demo) {
    root.hidden = true;
    const fb = document.querySelector('.bk-fallback'); if (fb) fb.hidden = false;
    return;
  }

  const $ = s => root.querySelector(s);
  const tz = Intl.DateTimeFormat().resolvedOptions().timeZone;
  const len = +root.dataset.len || 30;
  $('.bk__tz').textContent = tz.replace(/_/g, ' ');

  const dayKey = d => d.toLocaleDateString('en-CA', { timeZone: tz });              // YYYY-MM-DD in visitor tz
  const fmtTime = d => d.toLocaleTimeString([], { hour: 'numeric', minute: '2-digit' }).toLowerCase();
  const fmtDay = d => d.toLocaleDateString([], { weekday: 'long', month: 'long', day: 'numeric' });

  let byDay = new Map(), month, chosenDay = null, chosen = null;

  /* ---------- data ---------- */
  const demoSlots = () => {   // weekdays 9:00–17:00 Manila (UTC+8), 30-min steps, from tomorrow
    const out = [], now = Date.now();
    for (let d = 1; d <= 30; d++) {
      const base = new Date(now + d * 864e5);
      const ymd = base.toLocaleDateString('en-CA', { timeZone: 'Asia/Manila' });
      const wd = new Date(ymd + 'T12:00:00+08:00').getUTCDay();
      if (wd === 0 || wd === 6) continue;
      for (let m = 9 * 60; m + len <= 17 * 60; m += len) {
        if ((d * 7 + m) % 5 === 0) continue;  // a few taken slots so it looks real
        const hh = String(Math.floor(m / 60)).padStart(2, '0'), mm = String(m % 60).padStart(2, '0');
        out.push(new Date(`${ymd}T${hh}:${mm}:00+08:00`).toISOString());
      }
    }
    return out;
  };

  const load = async () => {
    $('.bk__times').innerHTML = '<p class="bk__msg">Loading times…</p>';
    let slots = [];
    try {
      if (demo) slots = demoSlots();
      else {
        // Google can take a while to wake the calendar script after a quiet spell
        const slow = setTimeout(() => {
          const m = $('.bk__times .bk__msg');
          if (m) m.textContent = 'Waking up my calendar, a few more seconds…';
        }, 4000);
        const r = await fetch(api + (api.includes('?') ? '&' : '?') + 'action=slots').finally(() => clearTimeout(slow));
        const j = await r.json();
        if (!j.ok) throw new Error(j.error || 'failed');
        slots = j.slots;
      }
    } catch (err) {
      $('.bk__times').innerHTML = '<p class="bk__msg">Couldn’t load my calendar right now. Please email or WhatsApp me instead.</p>';
      return;
    }
    byDay = new Map();
    slots.map(s => new Date(s)).sort((a, b) => a - b).forEach(d => {
      const k = dayKey(d);
      if (!byDay.has(k)) byDay.set(k, []);
      byDay.get(k).push(d);
    });
    const first = [...byDay.keys()][0];
    const start = first ? new Date(first + 'T12:00:00') : new Date();
    month = new Date(start.getFullYear(), start.getMonth(), 1);
    renderMonth();
    if (first) pickDay(first); else {
      $('.bk__day').textContent = 'No open times';
      $('.bk__times').innerHTML = '<p class="bk__msg">My calendar is full for the next few weeks. Please email or WhatsApp me.</p>';
    }
  };

  /* ---------- month grid ---------- */
  const renderMonth = () => {
    $('.bk__month').textContent = month.toLocaleDateString([], { month: 'long', year: 'numeric' });
    const days = $('.bk__days'); days.innerHTML = '';
    const lead = (month.getDay() + 6) % 7;                 // Monday first
    const count = new Date(month.getFullYear(), month.getMonth() + 1, 0).getDate();
    for (let i = 0; i < lead; i++) days.appendChild(document.createElement('span'));
    for (let n = 1; n <= count; n++) {
      const d = new Date(month.getFullYear(), month.getMonth(), n);
      const k = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(n).padStart(2, '0')}`;
      const b = document.createElement('button');
      b.type = 'button'; b.textContent = n; b.dataset.day = k;
      const open = byDay.has(k);
      b.disabled = !open;
      b.className = 'bk__d' + (open ? ' is-open' : '') + (k === chosenDay ? ' is-on' : '');
      b.setAttribute('aria-label', d.toLocaleDateString([], { weekday: 'long', month: 'long', day: 'numeric' }) + (open ? ', times available' : ', no times'));
      b.addEventListener('click', () => pickDay(k));
      days.appendChild(b);
    }
    const keys = [...byDay.keys()];
    const ym = d => d.getFullYear() * 12 + d.getMonth();
    const firstM = keys.length ? ym(new Date(keys[0] + 'T12:00:00')) : ym(month);
    const lastM = keys.length ? ym(new Date(keys[keys.length - 1] + 'T12:00:00')) : ym(month);
    root.querySelector('[data-dir="-1"]').disabled = ym(month) <= firstM;
    root.querySelector('[data-dir="1"]').disabled = ym(month) >= lastM;
  };
  root.querySelectorAll('.bk__nav').forEach(b => b.addEventListener('click', () => {
    month = new Date(month.getFullYear(), month.getMonth() + +b.dataset.dir, 1); renderMonth();
  }));

  /* ---------- times ---------- */
  const pickDay = k => {
    chosenDay = k;
    root.querySelectorAll('.bk__d').forEach(b => b.classList.toggle('is-on', b.dataset.day === k));
    const list = byDay.get(k) || [];
    $('.bk__day').textContent = list.length ? fmtDay(list[0]) : 'Pick a day';
    const wrap = $('.bk__times'); wrap.innerHTML = '';
    list.forEach(d => {
      const b = document.createElement('button');
      b.type = 'button'; b.className = 'bk__t'; b.textContent = fmtTime(d);
      b.addEventListener('click', () => pickTime(d));
      wrap.appendChild(b);
    });
  };

  const show = step => root.querySelectorAll('.bk__step').forEach(s => { s.hidden = !s.classList.contains(step); });

  const pickTime = d => {
    chosen = d;
    const end = new Date(+d + len * 6e4);
    const when = `${fmtDay(d)} · ${fmtTime(d)} – ${fmtTime(end)}`;
    $('.bk__when').textContent = when;
    const c = $('.bk__chosen'); c.textContent = when; c.hidden = false;
    show('bk__form');
    $('.bk__form input[name="name"]').focus({ preventScroll: true });
  };
  $('.bk__back').addEventListener('click', () => { show('bk__pick'); $('.bk__chosen').hidden = true; });

  /* ---------- submit ---------- */
  const form = $('.bk__form'), err = $('.bk__err'), btn = $('.bk__submit');
  form.addEventListener('submit', async e => {
    e.preventDefault();
    const data = Object.fromEntries(new FormData(form));
    err.hidden = true;
    if (!data.name.trim()) return fail('Please add your name.');
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(data.email.trim())) return fail('Please add a valid email so I can send the invite.');
    btn.disabled = true; btn.textContent = 'Booking…';
    let res;
    try {
      if (demo) { await new Promise(r => setTimeout(r, 700)); res = { ok: true, demo: true }; }
      else {
        const r = await fetch(api, { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' },
          body: JSON.stringify({ ...data, start: chosen.toISOString(), tz }) });
        res = await r.json();
      }
    } catch (x) { res = { ok: false, error: 'network' }; }
    btn.disabled = false; btn.textContent = 'Confirm booking';
    if (res.ok) {
      $('.bk__done-when').textContent = $('.bk__when').textContent;
      $('.bk__done-note').textContent = res.demo
        ? 'Preview only: nothing was booked. Once the booking script is connected, this sends a real invite.'
        : `A calendar invite with the Google Meet link is on its way to ${data.email.trim()}.`;
      show('bk__done');
    } else if (res.error === 'taken') {
      fail('Someone just booked that time. Please pick another one.');
      setTimeout(() => { show('bk__pick'); $('.bk__chosen').hidden = true; load(); }, 1600);
    } else fail('Something went wrong and the booking didn’t go through. Please try again, or email me.');
  });
  const fail = msg => { err.textContent = msg; err.hidden = false; };

  load();
})();
