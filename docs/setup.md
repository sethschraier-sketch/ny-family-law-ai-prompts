# Setup: connectors each skill uses

Skills still work without these; Claude will just ask you to paste or upload what it would otherwise fetch.

| Connector | Used by | Why |
|---|---|---|
| CourtListener | ny-family-cite-check | Verifies case citations and reads opinions |
| OpenCase | ny-family-cite-check | Second citation check, case treatment, quote check, statutes |
| DeepL | spanish-client-message | Translation and formal (usted) rephrasing |
| Gmail / Outlook | most drafting skills | Pulls recent emails on the matter; creates drafts (never sends) |
| Google Drive | most drafting skills | Finds orders, disclosures and prior drafts |
| Google Calendar | ny-post-court-client-update | Adds court dates and deadlines with reminders |
| Claude in Chrome | afc-voucher-submission, acp-18b-voucher | Works in the lawguardian site in your own logged-in browser |

In the Claude app, connectors are added under Settings, then Connectors.

## Your own details

Several skills mention `[YOUR TIME RECORDS]`, `[YOUR CAPTION FORMAT]`, or `[YOUR WRITING STYLE]`. Either replace those with your own instructions, or add a line to your Claude preferences, for example: "My time records are in the Google Sheet called Time Ledger; 18-B and AFC entries need start and end times."
