---
name: "ny-family-cite-check"
description: "Check every case and statute citation in a brief, motion, affirmation or memo with CourtListener and OpenCase before it is filed or sent."
---

# NY Family Law Cite Check

Run this on every legal document drafted with AI that cites authority (motions, OSC affirmations, memoranda of law, appellate briefs, letters to the court), and on any document the attorney asks to check. Run it before handing the draft over, not after.

## Steps

1. **Pull the full text** of the draft. Keep the citations exactly as written.
2. **Verify case citations with CourtListener.** Pass the whole text to `analyze_citations`. For each citation, record: FOUND, NOT FOUND, or a case-name mismatch WARNING.
3. **Second check with OpenCase** for anything NOT FOUND or mismatched: `verify_citations_in_text` or `check_case_validity`. Also run `get_case_treatments` on every case that carries a key point (custody standard, relocation, modification, support deviation, counsel fees) to catch reversed or criticized cases.
4. **Check quotations.** For every quoted sentence attributed to a case, run OpenCase `check_quote`. If a quote can't be matched, flag it. Do not reword it to make it pass.
5. **Check statutes.** CourtListener does not verify statutes. Check each DRL, FCA, CPLR, 22 NYCRR and Social Services Law cite with OpenCase `get_legal_authority`, and confirm the subdivision exists and says what the draft says.
6. **Pin cites.** Where a pin cite is given, open the opinion (`read_document` / `search_document`) and confirm the proposition appears on or near that page. If page numbers aren't available, say so instead of guessing.
7. **Format.** NY courts expect Official Reports style (e.g. *Matter of Wilson v McGlinchey*, 2 NY3d 375 [2004]). Note cites that don't follow the NY Law Reports Style Manual; leave it to the attorney whether to change them.

## Report

A short table, problems first:

| # | Citation as written | Result | Problem / note | Link |

Result is one of: Verified, Not found, Name mismatch, Bad treatment, Quote not matched, Statute issue, Pin cite unconfirmed.

Then one line: "X of Y citations verified. Fix the flagged ones before filing."

## Rules

- Never quietly delete, replace or "fix" a citation. Flag it and suggest a verified replacement only if one clearly supports the same point.
- Never present an unverified citation as good law. If neither tool can confirm it, it is flagged.
- If a case doesn't support the point it's cited for, say so plainly.
- If a connector isn't available, stop and say which one, rather than skipping the check.
