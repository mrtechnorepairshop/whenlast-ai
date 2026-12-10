# WHENLAST AI — Stage 1 of 8: Understand

**Date** · 10 December 2026

**Status** · Stage 1 findings were approved in PR #1. The current delivery proposal is in the [Stage 2 plan](../PLAN.md).

## 1. Problem and first users

The project brief describes a familiar question: “When did I last do this?” Examples include servicing a bike or AC, replacing a water filter or gas cylinder, and arranging household repairs. These events may be months apart. When the date matters, someone might have to search invoices or messages, ask another person, or rely on memory. These are plausible scenarios from the brief, and their frequency, severity and consequences still need validation.

The first audience to test is the person who usually handles household upkeep and uses a phone to look up information. A second group is people who arrange their own bike servicing. One household member recording their own activities is a manageable starting point. Shared responsibility is worth investigating because the person checking the date may be different from the person who did the work.

## 2. Existing solutions and limitations

**Evidence reviewed:** The statements in the middle column are documented features from the linked project READMEs, checked on 10 December 2026. The right column explains the trade-off we infer for this use case. This was a documentation review without hands-on product tests, interviews, survey responses or adoption data.

| Existing solution | Documented features | Inferred trade-off for WHENLAST users |
| --- | --- | --- |
| Joplin, a general notes app | Searchable notes organized in notebooks, mobile apps and offline access. [README](https://github.com/laurent22/joplin) | A dated note can work well, especially if the person already uses Joplin. Consistent activity names and dates depend on how the person keeps their notes. |
| Maint, a Home Assistant integration | Tracks household tasks, records a last-completed date, supports backdating and recurring schedules, and installs into Home Assistant. [README](https://github.com/chrisdoherty4/maint) | Its documented setup and scheduling make sense for existing Home Assistant users. Someone starting from a phone alone would have more setup. |
| HomeLogger, a home maintenance tracker | Records appliances, work, receipts and schedules. The documented self-hosted setup uses a server and a database. [README](https://github.com/FrancisLaboratories/homelogger) | Asset records and receipts can be valuable. The self-hosted route adds setup for someone who only wants a quick date lookup. |

Other possible alternatives include paper receipts, messaging apps, calendars and asking another person. Which of these people actually use, and how well they work, are interview questions. This small comparison cannot establish that the product idea is unique.

## 3. Practical differentiation

- Make **“When did I last do it?”** the first thing a person can answer. Show the latest recorded date and time elapsed together, with older entries available.
- Make a repeat entry quick. Let someone reuse an activity name, default to today's date, and choose a past date if they are logging later. Show “No date recorded” when the user has no saved date.
- Use one short workflow for both home and bike tasks. Offer familiar examples and allow custom names without setting up an asset catalog or a maintenance schedule.
- Let someone use an ordinary phone browser with no account. The core workflow should work offline after initial setup.

**Proposed first-release decision:** Prioritize recording, correcting and finding dates. Keep shared accounts, automatic notifications, receipt attachments and AI-generated answers outside the initial scope. Verify any competition requirements for runtime AI separately from the product scope.

## 4. Technical feasibility and adoption

A small, mobile-friendly web app can use static HTML, CSS and JavaScript with local browser storage. Stage 1 considered a hosted static site that would cache its files through a service worker after the first visit. Real-device tests are needed for offline reopening and record persistence. [MDN service workers](https://github.com/mdn/content/blob/main/files/en-us/web/api/service_worker_api/index.md) · [MDN local storage](https://github.com/mdn/content/blob/main/files/en-us/web/api/window/localstorage/index.md)

Stage 1 evaluated free GitHub Pages and a tagged source release with local run instructions. Stage 2 proposes a downloadable single HTML file, subject to real-phone checks. The product can operate without paid services, external databases or a hosted app. Stage 1 recorded no app, release or offline test results. [GitHub Pages documentation](https://github.com/github/docs/blob/main/content/pages/getting-started-with-github-pages/what-is-github-pages.md) · [GitHub Pages availability](https://docs.github.com/en/pages/getting-started-with-github-pages/about-github-pages) · [Stage 2 plan](../PLAN.md)

Adoption depends on two separate moments: remembering to record the activity and finding the date later. Fast entry may help, but someone whose receipt or message already answers the question may have little reason to switch. Rare tasks also make daily usage a poor measure. Test ease of use with short tasks and observe repeat use when another real activity occurs.

## 5. Risks and assumptions to validate

| Risk or assumption | How to check |
| --- | --- |
| Forgetting creates enough trouble to change a habit. | Interview people about recent incidents. Ask them to show how they looked up the date, if they are comfortable. Include people whose current method works. |
| People will remember to log completed work. | Ask what happened immediately after a recent job. In a follow-up pilot, count entries people made on their own when real activities occurred. |
| Users know the date and can distinguish similar items. | Test an older activity and two similar items, such as two bikes. Observe how they handle an unknown date and whether their chosen labels help them find the right record. |
| One phone is enough. | Ask who performs, records and checks each activity, and what happens when someone changes phones. Browser data can be lost if site data is cleared. Test whether users understand what stays on their device and whether they need a backup. |
| Offline access matters and works on the phones people use. | Ask where users normally look up dates. Test opening the release, then offline reopening, logging, correction and retrieval on target phones. |
| Reminders may matter more than history. | Ask what decision the person was trying to make and whether the missing information was a completion date, a future due date or both. |

## 6. Measurable success criteria

These are proposed targets, with zero participants or runs recorded in Stage 1. Use an initial convenience sample of five people who handle household upkeep or bike servicing. Report counts, task times and failures. Five people can reveal usability problems, and the results apply to that sample.

| Measure | Proposed target and test |
| --- | --- |
| Evidence of a problem | At least 3 of 5 describe a specific incident in the past six months where finding a last-completed date took extra effort or delayed a decision. |
| Easy to log | At least 4 of 5 record a completed activity correctly, without coaching, within 20 seconds from the main screen. |
| Easy to find | At least 4 of 5 find the correct latest date among several sample activities without coaching within 10 seconds. |
| Offline and persistence | On Android Chrome and iPhone Safari, after opening the release through the intended path, reopen in airplane mode, create and correct an entry, view its history, then reopen again and verify the corrected date persists. Require all scripted steps to pass on both. Report any unavailable device as untested. |
| Runnable and free | A tester follows the GitHub release instructions and completes a save-and-find task. Verify that the release runs without paid services. |
| Early repeat use | In a follow-up of up to 30 days, aim for at least 3 of the first 5 pilot users who encounter another relevant activity to log it without prompting. Record how many users had an opportunity. Mark the target inconclusive if fewer than five encounter a relevant activity. |

## 7. Five unbiased customer validation questions

Ask these before showing the idea. Invite specific examples and accept that the person may have had no difficulty.

1. Which household or vehicle upkeep tasks, if any, have you handled in the past six months?
2. Can you walk me through the most recent time, if any, when you wanted to know the date someone last did one of those tasks?
3. Where did you look or whom did you ask, if anyone, and what did you find?
4. How did having the date, or being unsure about it, affect what you did next, if at all?
5. After a task like that is completed, what usually happens to any record of it, and who uses that record later, if anyone?

## 8. मराठी सारांश

WHENLAST AI चा उद्देश “हे काम शेवटचे कधी केले?” या प्रश्नाचे उत्तर पटकन मिळवून देणे हा आहे. सुरुवातीला घराची देखभाल पाहणारे आणि स्वतःच्या दुचाकीची सर्व्हिस करणारे लोक यांच्याशी बोलून ही अडचण किती वेळा येते आणि तिचा काय परिणाम होतो हे तपासावे.

नोट्स अॅपमध्ये तारखा लिहून ठेवता येतात आणि काही देखभाल साधने शेवटची तारीखही दाखवतात. WHENLAST मध्ये कमी टप्प्यांत तारीख नोंदवता आणि शोधता येते का, हे तपासणे महत्त्वाचे आहे. अॅपची फाईल एकदा डाउनलोड केल्यावर ती इंटरनेटशिवाय उघडता यावी, असा Stage 2 चा प्रस्ताव आहे. फोन बदलल्यास किंवा ब्राउझरचा डेटा पुसल्यास जुन्या नोंदी हरवू शकतात.

पहिल्या चाचणीसाठी उद्दिष्ट असे आहे की पाचपैकी किमान चार जण मदतीशिवाय २० सेकंदांत नोंद करतील आणि १० सेकंदांत योग्य तारीख शोधतील. ही उद्दिष्टे आहेत. मुलाखती आणि चाचण्या अजून झालेल्या नाहीत. फोनवर फाईल उघडते आणि नोंदी टिकतात का, हे Stage 2 च्या आराखड्यानुसार प्रत्यक्ष तपासायचे आहे.
