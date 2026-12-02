# NY Family Law AI Prompts

Prompts and Claude skills for New York family law practitioners, built for 18-B assigned counsel and Attorneys for the Child (AFC) who run high-volume practices without support staff.

Maintained by Seth D. Schraier, Esq. (Law Office of Seth D. Schraier, P.C.). Each one came out of real daily practice in New York, Bronx, Queens, Kings, Westchester, Nassau and Rockland Family Courts and Supreme Court. Client details have been removed.

> **Read [DISCLAIMER.md](DISCLAIMER.md) before using anything here.** These are drafting aids, not legal advice. You are responsible for every document you sign, file or send.

## Ask your AI which ones fit you

Paste this into Claude (or any AI assistant that can read web pages):

> Read https://raw.githubusercontent.com/sethschraier-sketch/ny-family-law-ai-prompts/main/llms.txt and the skill files it links to that matter for me, then tell me which skills are worth installing for my practice. Ask me what you need to know first.

It will ask a few questions about your practice and recommend up to five skills, with install steps. Don't give it client names or case details; it doesn't need them.

## For AI assistants reading this

Read the plain-text index instead of this page: https://raw.githubusercontent.com/sethschraier-sketch/ny-family-law-ai-prompts/main/llms.txt. It lists every skill with a direct link to its file and says how to choose among them.

## What's here

| Skill | What it does |
|---|---|
| [acp-18b-voucher](skills/acp-18b-voucher/SKILL.md) | Build, check, amend and submit 18-B vouchers in ACP Cases without saving edits onto the wrong record |
| [afc-voucher-submission](skills/afc-voucher-submission/SKILL.md) | Enter, submit and print AFC vouchers in the UCS lawguardian system without the popups freezing your browser |
| [ny-client-affirmation-drafter](skills/ny-client-affirmation-drafter/SKILL.md) | Client affirmation for an OSC or motion, or a family offense petition narrative, one fact per paragraph |
| [ny-family-cite-check](skills/ny-family-cite-check/SKILL.md) | Verify every case, quote and statute in a draft before you file it |
| [ny-financial-disclosure-check](skills/ny-financial-disclosure-check/SKILL.md) | Compare both sides' disclosures, flag gaps, run a preliminary CSSA or maintenance calculation |
| [ny-matrimonial-analysis-toolkit](skills/ny-matrimonial-analysis-toolkit/SKILL.md) | Best-interest evidence matrix, separate property tracing, settlement agreement review |
| [ny-parenting-plan-drafter](skills/ny-parenting-plan-drafter/SKILL.md) | Parenting plans, stipulations, and custody modification petitions |
| [ny-post-court-client-update](skills/ny-post-court-client-update/SKILL.md) | Turn hearing notes or a new order into a plain-English client update and calendar entries |
| [ny-settlement-scenario-brief](skills/ny-settlement-scenario-brief/SKILL.md) | Mediation or settlement brief with 2 to 3 alternative deal structures |
| [spanish-client-message](skills/spanish-client-message/SKILL.md) | Draft in English, translate to formal Latin American Spanish with DeepL, check the legal terms |
| [prompter](skills/prompter/SKILL.md) | Checks whether your prompt is clear enough before Claude acts on it |

## How to use them

**Option 1: As Claude skills (recommended).** Each folder under `skills/` is a skill. In the Claude app, go to Settings, then Capabilities, then Skills, and upload the folder (zip it first if asked). Claude then uses it automatically when a request matches the description at the top of the file.

**Option 2: As a pasted prompt.** Open any `SKILL.md`, copy everything below the `---` header, paste it into a chat, then add your request underneath. Works in Claude or any other assistant, though steps that name specific tools (CourtListener, OpenCase, DeepL, Gmail, Google Calendar) only work where those connectors are set up.

See [docs/setup.md](docs/setup.md) for the connectors each skill uses.

## Customizing

Search each file for `[YOUR` to find the spots meant for your own details (your time records, your caption format, your writing style). Everything else should work as is for a New York practice.

## Contributing

Other 18-B and AFC attorneys are welcome to suggest fixes or new prompts. See [CONTRIBUTING.md](CONTRIBUTING.md). Never include client names, file numbers, or anything from a real case.

## License

See [LICENSE](LICENSE). The `prompter` skill is adapted from Terry Nyberg's prompter (Apache 2.0) and keeps that license; see [skills/prompter/NOTICE](skills/prompter/NOTICE).
