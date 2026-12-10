# WHENLAST AI

Remember when you last completed a task. Record it in one place, find the date later, and keep your records on your device. The interface is available in English, Marathi and Hindi.

## Open the app

1. Download [whenlast.html](whenlast.html) using GitHub's **Download raw file** action.
2. Open the downloaded file in a browser. Keep that copy and use the same browser profile when you return.
3. Choose **Add activity**. Use **Log today** on its card the next time you complete it. Open **View history** to review or correct past entries.

The app is a single file with no sign-in, server or runtime network requests. Phone layout was checked in desktop browser emulation. Opening the downloaded file and keeping records on physical Android and iPhone devices still need verification.

## Voice entry and search

- **Voice entry** opens a form for a short description. Speak or type a phrase such as “Today I serviced my bike and spent 800 rupees.” Review and edit the draft before saving. Supported dates include today, yesterday, and complete calendar dates. Amounts can use INR digits or common number words. Unclear details need manual review.
- **Voice search** finds a saved activity by name or a question such as “When did I last service my bike?” The answer comes from saved history. **Read answer aloud** needs a local voice for the interface language.

The microphone is requested only after **Start listening**. Recognition uses the browser's on-device feature, which varies by browser, device and language. A one-time browser language pack download may require internet. Typing works when speech is unavailable. Native offline recognition has not been verified for this build.

## Keep your records

Use **Settings → Back up JSON** before moving or replacing the HTML file or clearing browser data. The backup contains readable personal records. **Restore JSON** validates the file and shows what will replace the current records before asking you to confirm.

If the browser blocks storage, **Use with JSON backup** lets you work for the current session. Download a backup after changes and restore it next time. Browser file opening and download behavior vary by platform.

[Development plan](PLAN.md) · [Build evidence](evidence/03-build.md)
