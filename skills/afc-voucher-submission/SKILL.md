---
name: "afc-voucher-submission"
description: "Use when entering, finalizing, submitting or printing NY AFC (Attorney for the Child) vouchers in the UCS lawguardian system (iapps.courts.state.ny.us/lawguardian)."
---

# AFC voucher entry and submission (UCS lawguardian)

Requires a browser tool working in the attorney's own logged-in browser (e.g. Claude in Chrome). The attorney logs in (same UCS login as NYSCEF). Never type the attorney's password.

## Popups: always work in a tab you control
The system opens Affirmation, Bulk Activities and PDF windows as popups, and they can freeze the tab or be blocked. Never rely on the popup.
- Override `alert`/`confirm`/`window.open` in the voucher frame (`window.frames[0]`) before clicking anything that might prompt.
- Open these pages directly in a separate tab instead. They use the voucher currently loaded in the session:
  - `https://iapps.courts.state.ny.us/lawguardian/Affirmation`
  - `https://iapps.courts.state.ny.us/lawguardian/BulkOOCActivity` (up to 25 out-of-court activities per batch; the alert at 25 is normal)
- Don't navigate the main tab to /Index between "Submit" and "I Affirm". That drops the voucher from the session (HTTP 500 "voucher ID null").

## Entering time
- Enter only time the attorney's records show was actually spent. Use the start time and duration from those records.
- Every entry needs a start time and a duration, with no overlaps with any other AFC or 18-B voucher. After saving, run Find Conflict(s) with the Doc ID to see the exact clashing times, and show them to the attorney to resolve. Touching end and start times are allowed.
- In-court entries: pick the appearance (V docket first) and accept grouping. In-court time falls within court hours (Monday to Friday, 9 AM to 1 PM and 2 PM to 4:30 PM).
- Client Contact (meeting with the child) must include a location or method ("at AFC office", "by video call"). Bill only meetings the attorney confirms and has a record of. If one is missing, ask.
- Descriptions: specific and descriptive. Generic "file management," bare "review file," or routine notice entries are the kind the AFC office questions.

## Submitting (only with the attorney's explicit approval)
1. Confirm the Doc ID and the total match the attorney's timesheet, and that there are no "overlaps" warnings.
2. In the voucher frame, call `printComplete()` (Submit and Print Voucher) with `confirm` overridden.
3. In the separate tab, open /lawguardian/Affirmation and check that it shows the same Doc ID. Draft the `txtAffirmation` text for the attorney to approve, check each warning checkbox only after the attorney confirms it is accurate, and click **I Affirm** only on the attorney's go-ahead.
4. If the voucher is still on Open Vouchers, repeat steps 2 and 3. The first pass sometimes only saves the text.
5. Verify in Reports, Submitted Voucher Report for today's date (status "Submitted", SFS #).

## Sample affirmation language (edit to fit the facts)
- No appeal: "No notice of appeal was prepared or filed on behalf of the subject child. The proceeding concluded with [disposition] on [date], and no appeal was warranted."
- Late (more than 90 days after the last activity): "This voucher is submitted more than 90 days after the last activity date because [actual reason]."
- Number the items when there is more than one warning.

## Printing for signature
- Submitted Voucher Report: POST `SubmitedVoucherReport` with `submitValue=<DocID>_1`, then GET `/lawguardian/PDF`. Download through a blob link; Chrome must allow multiple downloads for iapps.courts.state.ny.us.
- Save as a plain PDF. Never add the attorney's signature or /s/. The attorney signs.

## Known blockers
- "A voucher for Primary Day … has been Sent to OSC" blocks a new voucher on that file. Contact the AFC office.
- If the attorney is listed as "Retained Attorney" (not AFC or 18-B) on a docket, no State voucher is possible until the court corrects the attorney type.
