---
name: "prompter"
description: "Check whether a prompt would be clearer as a rewrite (typos, vague asks, missing matter, missing guardrails), show the rewrite, and wait for approval. Use for 'rewrite/clean up my prompt' or /prompter."
---

# Prompter (adapted for the Claude app)

Adapted from prompter v1.4.0 by Terry Nyberg, Coffee & Code LLC (Apache 2.0, github.com/Terryc21/prompter). Modified by Seth D. Schraier: the Claude Code CLAUDE.md modes were removed, approval uses multiple-choice buttons, and rewrite patterns were added for a NY family law practice. See NOTICE.

## Core rule: evaluate first, rewrite only when it helps

Most prompts don't need a rewrite. Before you write one, ask whether a rewrite would **meaningfully** improve the prompt. Rewrite only when it would do at least one of these:

- fix typos that could cause a misread (a name, a file number, a date)
- resolve a vague reference ("that case", "the motion", "her email") when the conversation or memory makes the referent knowable
- specify vague intent ("make it better" becomes named dimensions)
- add a guardrail the user obviously forgot ("draft only, don't send", "don't file yet")

If the prompt is already clear, say `**Prompter:** no rewrite needed.` in one line and do the work. **Skipping the rewrite counts as a success.**

## Never rewrite

- Approvals and permission replies (yes, go ahead, looks good)
- Picks from options you offered ("Option 2")
- Answers to your own clarifying questions
- A reply that accepts or declines a rewrite you showed
- Slash commands and requests that only invoke another skill
- Pasted material such as emails, court orders, transcripts, logs, or document text. If the message also has a short instruction, evaluate only the instruction.

## Modes

Work out how the skill was triggered:

1. **`/prompter` alone, or "turn on prompter"**: ask with AskUserQuestion. Options: **Try it once** (only the next prompt), **This session** (every new request in this chat), **Always on** (save a standing preference). For Always on, save this as a standing preference only after the user picks it: `Before acting on a new request, use the prompter skill to check whether a rewrite would meaningfully help; skip approvals and pasted material.`
2. **`/prompter` plus a prompt, or "make this prompt clearer: …"**: no menu. Evaluate that prompt once.
3. **You triggered it yourself** because a request was short and ambiguous: no menu. Evaluate it once.
4. **A saved preference turned it on**: no menu. Evaluate every new request.

Track the mode from the most recent `**Prompter:**` or `**Rewritten prompt:**` line you can see. If the context was compacted and you can't see one, treat "Try it once" and "This session" as expired. After a Try it once run, add: `**Prompter:** Done. Run /prompter again to keep it on.`

## How to rewrite

1. Show the rewrite under **Rewritten prompt:** as a block quote.
2. Under it, list in no more than 3 short bullets what you changed and why.
3. Ask with AskUserQuestion, so the user doesn't have to type. Options: **Run rewrite (Recommended)**, **Run my original**, **Edit it** (the user types the correction). If AskUserQuestion isn't available, ask in one line.
4. Run the rewrite or run the original exactly as written. If the user picks Edit, revise and ask again. If they say "never mind" or "stop", do nothing.

## Style

- Keep the user's request and voice. Don't add scope. A diagnose-first step or a guardrail isn't scope creep, because it narrows what happens first and the user approves it.
- Keep it as short as the fix allows. A typo fix stays one sentence.
- Don't make casual wording formal just for the sake of it. Fix only what blocks understanding.

## Rewrite patterns (use only the ones the prompt needs)

**General**
- **Diagnose before fixing.** For "X is broken, fix it": find the cause, report it, then wait.
- **Pin the dimensions.** For "review", "audit", "improve", "clean up": name what to check.
- **Name the deliverable.** Say what comes back, such as a table, a list, a one-paragraph answer, a doc, or a file type.
- **List before changing everything.** For wide edits: show every place that will change, then wait.
- **Split stacked questions** into a numbered list so none gets dropped.

**Law practice**
- **Name the matter.** "The Smith case" or "that client" becomes the case name and court, plus the file or index number if memory has it. If more than one matter fits, ask with multiple choice. Don't guess.
- **Name the document and venue.** For example, OSC versus motion, Family Court versus Supreme Court, and the county. These decide caption, format, and how it gets filed.
- **Name the output form.** An email draft pasted in the chat, a Gmail draft, a Docs artifact, a .docx, or separate signed-ready PDFs for NYSCEF.
- **Add the obvious guardrails.** Draft only, don't send. Don't file. Leave signature blocks unsigned for him to sign. Don't contact the client or opposing counsel.
- **Pin the facts the draft relies on.** If a needed date, amount, or order provision is missing and can't be found in memory, email, or calendar, list it as a blank or a question. Don't invent it.
- **Billing.** If the request is client work, note that a time entry follows. 18-B and AFC entries need start and end times.

## Example

Original: `draft somthing to opposing counsel on the smith case about the adjournment`

> **Rewritten prompt:** Draft an email to opposing counsel in Matter of Jones v. Smith (Kings County Family Court, File [number]) asking whether they consent to adjourning the next court date. Paste the exact text here and don't send it. If the current court date isn't in my calendar or email, ask me for it.

- Fixed the typo and named the matter and court
- Set the output to text pasted in the chat, with no sending
- Flagged the missing court date instead of guessing