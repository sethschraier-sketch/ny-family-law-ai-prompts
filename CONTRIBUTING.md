# Contributing

Suggestions from other New York family law attorneys are welcome.

## Ground rules

1. **No client information, ever.** No names, initials tied to a case, file or index numbers, dates of real events, or details someone could connect to a real matter. Use placeholders like `[CLIENT]`.
2. **Initials only for people.** Every party, child and witness appears as initials (e.g. `Matter of A.B. v. C.D.`, "the witness, E.F."), the way public Family Court decisions identify them. The one exception is a reported case citation, which stays exactly as the official reporter prints it so the cite check can verify it.
3. **Draft only.** A prompt must never tell the AI to send, file, sign or submit without the attorney's explicit approval.
4. **Law first.** Prompts should only produce positions the law supports, and should send every citation through `ny-family-cite-check`.
5. **Plain language.** Write instructions the way you'd explain the task to a sharp new associate.

## How to suggest a change

- **Easiest:** open an Issue describing the change or the new prompt.
- **If you use GitHub:** fork the repo, add or edit a folder under `skills/` with a `SKILL.md` (copy the header format from an existing one), and open a pull request.

## Skill file format

```
---
name: "short-kebab-case-name"
description: "One sentence on when to use it. This is what tells Claude to pick it up."
---

# Title

Steps, rules, output.
```
