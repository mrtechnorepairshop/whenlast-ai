# WHENLAST AI user guide

WHENLAST keeps a record of when you last did a task. The steps below use the English button labels. The interface also supports Marathi and Hindi.

## Open the application

1. Download **whenlast.html** from the release assets, or download **whenlast-v1.0.0.zip** and extract it. If you are reading this guide from the extracted ZIP, the HTML is already in its top-level folder. [GitHub Releases](https://github.com/mrtechnorepairshop/whenlast-ai/releases)
2. Open the saved HTML file in a desktop browser that runs local HTML and JavaScript. The browser’s **Open File** command also works where local files are allowed.
3. Use one open copy at a time. Return to the same saved file in the same browser profile to find your records.

Internet access is needed for the download. Once loaded in a compatible browser, typing, recording, searching and backing up through the app use local browser features. Physical Android and iPhone file opening, storage and offline reopening still need verification. A browser or system file preview may block the app from running. [Tested paths](../RELEASE_NOTES.md#compatibility-and-verification)

## Add and find an activity

1. Select **Add activity**. Enter a name such as **Bike service**.
2. Choose **Category** and check the **Completion date**. Today is filled in by default. You can enter a past date, or select **I don’t know the date** to save the activity without a completion.
3. Open **Optional details** for an **Expense (₹)** or **Next due date**. Enter an amount such as `800` or `125.50`. The expense belongs to the completion, and the due date belongs to the activity.
4. Select **Save**. The card shows the latest completion and how long ago it happened when a date is available.

Use **Search activities** to filter by name and choose a category from the menu. If filters hide the activity you want, select **Clear filters** from the empty results or clear the search and return the category to **All categories**.

## View history and record a repeat

- Select **Log today** on a card to add a completion dated today. The button shows **Logged today** if the activity already has a completion for today.
- Select **View history** to see earlier dates and their recorded expenses. Select **Add completion** to log a past occurrence or to record another occurrence with an expense.
- Use **Edit completion** or **Delete** beside the relevant entry. **Edit activity** changes the activity name, category or due date. **Delete activity** removes the activity and its entire history after confirmation.

## Use voice or type a sentence

### Record a completion

1. Select **Voice entry** on the dashboard and choose a **Speaking language**.
2. Select **Start listening** and follow your browser’s microphone prompt when it appears. You can instead type the whole sentence into **Speak or type**.
3. Choose **Review draft**. Check the name, completion date and any expense. Use **Add to** when shown to append to a saved activity or create a new one.
4. Select **Save** to record the completion. If you cancel the editor, the draft is discarded.

| Speaking language | Example |
| --- | --- |
| English | Today I serviced my bike and spent 800 rupees. |
| Marathi | आज माझ्या बाईकची सर्व्हिस केली, खर्च 800 रुपये. |
| Hindi | आज मैंने बाइक की सर्विस कराई, खर्च आठ सौ रुपये। |

The rules recognize common date phrases and INR amounts. For an exact past date, try a complete date such as **8 December 2026**. Review missing or uncertain fields in the editor. For example, Hindi **कल** by itself may need a date chosen manually.

### Ask for a saved date

1. Select the microphone beside the search field. Its accessible name is **Voice search**.
2. Speak or type an activity name or a question such as “When did I last service my bike?”
3. Select **Find answer**. Choose an activity if several match. The displayed date and days elapsed come from the saved history.
4. Select **Read answer aloud** if a local reading voice is available for your interface language. You can always read the result on screen.

## Change languages

Open **Settings → Language** and choose **English**, **मराठी** or **हिन्दी**. **Speaking language** in the voice dialog controls recognition separately. Browser permission prompts, date pickers and download dialogs follow the browser or operating system.

| English | Marathi | Hindi |
| --- | --- | --- |
| Settings | सेटिंग्ज | सेटिंग्स |
| Add activity | काम जोडा | काम जोड़ें |
| View history | इतिहास पहा | इतिहास देखें |
| Voice entry | आवाजातून नोंद | बोलकर दर्ज करें |
| Voice search | आवाजातून शोध | बोलकर खोजें |
| Back up JSON | JSON बॅकअप घ्या | JSON बैकअप लें |
| Restore JSON | JSON मधून नोंदी परत आणा | JSON से नोंदें वापस लाएँ |

## Back up, restore or move your records

**Export.** Open **Settings → Back up JSON**. Check your downloads for a file named like `whenlast-backup-2026-12-10.json`. Keep it in a private location. It contains readable records and the interface language. Export before clearing browser data, moving or replacing the HTML, or switching devices.

**Restore.** Back up the records currently visible in the app if you want to keep them. In **Settings → Restore JSON**, choose the saved backup and check the activity and entry counts. Select **Replace with backup** only when you want to replace the current records and language setting. Use **Cancel** to keep them. Import and storage validation errors leave the current records in place.

**Move to another browser or device.** Export from the old copy while you still have access to its records. Open the app on the destination, restore that JSON and check the activities before discarding the old copy or backup.

## Troubleshooting

| What you see | What to try |
| --- | --- |
| The file opens as a preview, or buttons do nothing | Open the saved HTML in a desktop browser that allows local files and JavaScript. A managed browser policy can block local files. |
| A microphone prompt was denied | Review the browser’s microphone permissions for the page or type in **Speak or type**. |
| **Download language pack** is shown | Select it if you want to use the browser's pack. This can require internet access. Choose **Start listening** again after the pack is ready. |
| On-device recognition or a reading voice is unavailable | Type in the voice dialog when recognition is unavailable. Use the displayed result if read-aloud is unavailable. Capabilities depend on the browser, device and language. |
| Records are missing after reopening | Check that you opened the same saved HTML file in the same browser profile. If the earlier copy still shows your records, export from it first. If you already have a JSON backup, restore it. |
| The browser can’t save here | Choose **Use with JSON backup**. Restore an existing backup if needed, then export after changes and before closing this session. |
| Saved data could not be read | Open Settings and select **Download damaged data** if you want a copy for recovery. Then use **Restore JSON** with a backup that the app can validate. |
| The backup is rejected | Choose a supported WHENLAST JSON backup. The app checks the format, contents and 1 MiB size limit before replacement. Keep the original file while you look for another backup. |

[Release notes](../RELEASE_NOTES.md) · [Project README](https://github.com/mrtechnorepairshop/whenlast-ai#readme)
