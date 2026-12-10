# Booking calendar setup (about 5 minutes, free)

The booking calendar on `contact.html#book` is part of the site. This small Google script connects it to your Google Calendar:

- it reads your busy times, so people only see the times you're free
- it creates the event with a Google Meet link
- it emails the invite to the person who booked, and a summary to you

## 1. Create the script

1. Signed in to your Google account, go to https://script.google.com and click **New project**.
2. Rename it (top left) to **Booking calendar**.
3. Delete everything in `Code.gs`, then paste in the full contents of `booking/Code.gs` from this folder.
4. Click the gear icon (**Project Settings**), tick **Show "appsscript.json" manifest file in editor**, go back to the editor, open `appsscript.json` and replace it with the contents of `booking/appsscript.json`.
5. Save (Cmd+S).

## 2. Allow it to use your calendar

1. In the function dropdown at the top, pick **testSlots** and click **Run**.
2. Google asks for permission. Click **Review permissions**, choose your account, click **Advanced**, then **Go to Booking calendar (unsafe)**, then **Allow**.
   (It says "unsafe" only because you wrote the script yourself and Google hasn't reviewed it.)
3. The log at the bottom should say something like `236 open slots. First few: ...`.

## 3. Publish it

1. Click **Deploy**, then **New deployment**.
2. Next to "Select type", click the gear, then **Web app**.
3. Set **Execute as: Me**, and **Who has access: Anyone**.
4. Click **Deploy** and copy the **Web app URL** (it starts with `https://script.google.com/macros/s/`).

## 4. Put the link on your site

Send the URL to Claude. Or do it yourself: in `data.py` set `"booking_api": "<that URL>",` then run `python3 build.py`, commit and push.

## Changing your hours later

Edit `CONFIG` at the top of the script (time zone, working hours, call length, buffer, notice, how far ahead), save, then **Deploy → Manage deployments → Edit (pencil) → Version: New version → Deploy**. The URL stays the same.
