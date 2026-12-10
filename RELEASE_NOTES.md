# WHENLAST AI v1.0.0

The first downloadable version of WHENLAST helps you find when a recurring task was last done. Keep the latest date, days elapsed, past completions and optional expenses together.

## Download and open

1. Under **Assets** on GitHub, choose **whenlast.html** for the single-file app or **whenlast-v1.0.0.zip** for the same app with the user guide and these notes.
2. If you downloaded the ZIP, extract it and find **whenlast.html** in the extracted folder.
3. Open **whenlast.html** in a desktop browser that permits local HTML files and JavaScript. Use the same saved file and browser profile on later visits.
4. Select **Add activity**, enter a name such as **Bike service**, check the date and category, then select **Save**. Use **Search activities** to find it and **View history** to see or change earlier entries.

Internet access is needed to download the release. The app has no installation, account, API key, server or paid service requirement. The ZIP includes the full guide at `docs/USER_GUIDE.md`. The assets include `SHA256SUMS.txt` to verify both downloads.

## What's included

- A Liquid Glass dashboard with activity search, category filters, history and quick repeat logging.
- English, Marathi and Hindi interfaces, with optional INR expenses and manually chosen due dates.
- Browser storage where available, plus readable JSON export and validated replacement restore.
- Optional browser-provided on-device recognition and local read-aloud. **Voice entry** opens an editable draft and **Voice search** looks up saved activities. **Speak or type** works when speech recognition is unavailable.

## Back up before changing copies

In an existing copy, choose **Settings → Back up JSON** before moving or replacing the HTML or changing browser profiles. Open the new copy and, if you need the old records, choose **Settings → Restore JSON**. Review the preview before selecting **Replace with backup**. This replaces current records and the interface language. Keep the JSON private and keep a copy until you verify the restored history. If the browser blocks storage, choose **Use with JSON backup** and export before closing each session.

## Compatibility and verification

The standalone file was exercised in desktop Chromium over loopback, including a loaded page with network access turned off. Browser or system rules can block direct opening, persistent storage or file downloads. Physical Android and iPhone opening, offline reopening and backup round-trips are unverified.

Voice support varies by browser, language, permission and installed language packs. Downloading an available pack can require internet access. Native offline recognition and read-aloud in the three languages remain unverified. The typed fallback and lookup from saved records were exercised with recognition unavailable. [Full release verification](https://github.com/mrtechnorepairshop/whenlast-ai/blob/main/evidence/07-ship.md)
