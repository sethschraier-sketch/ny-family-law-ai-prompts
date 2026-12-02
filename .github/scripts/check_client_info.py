"""Block changes that look like they contain client or case details.

Scans every Markdown and text file in the repo for court file numbers,
index numbers, docket numbers, email addresses, phone numbers, and
captions that use full party names instead of initials.
Placeholders in square brackets (e.g. [FILE NO.]) are fine.
Exits 1 and lists each hit if anything is found.
"""
import pathlib
import re
import sys

PATTERNS = {
    "docket number": r"\b[A-Z]{1,2}-\d{3,6}-\d{2}\b",
    "index number": r"\b\d{3,6}/\d{4}\b",
    "file or index number": r"\b(?:File|Index|Docket)\s*(?:No\.?|#|Number)?\s*:?\s*\d{4,}",
    "email address": r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
    "phone number": r"\(?\b\d{3}\)?[-. ]\d{3}[-. ]\d{4}\b",
    # A caption with a full name on either side ("Jones v. Smith").
    # Initials ("A.B. v. C.D.") pass.
    "party name (use initials)": r"\b[A-Z][a-z]{2,}\s+v\.?\s+[A-Z][a-z]+|\b[A-Z](?:\.[A-Z])*\.?\s+v\.?\s+[A-Z][a-z]{2,}",
    "party name after Matter of (use initials)": r"\bMatter of [A-Z][a-z]{2,}",
}

# Reported citations keep the official caption, so lines with a reporter
# cite are exempt from the party-name checks.
REPORTER = re.compile(r"\b(?:NY[23]d|AD[23]d|Misc ?[23]d|NYS[23]d|NY Slip Op|US|F\.[234]d)\b")

# Addresses that are fine to publish.
ALLOWED = {"noreply@anthropic.com"}

hits = []
root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
for path in sorted(root.rglob("*")):
    if path.suffix.lower() not in {".md", ".txt"} or ".git" in path.parts:
        continue
    for n, line in enumerate(path.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
        for label, pattern in PATTERNS.items():
            for m in re.finditer(pattern, line):
                if m.group(0) in ALLOWED:
                    continue
                if label.startswith("party name") and REPORTER.search(line):
                    continue
                hits.append(f"{path}:{n}: possible {label}: {m.group(0)}")

if hits:
    print("Possible client or case details found. Replace them with placeholders like [FILE NO.], and names with initials:")
    print("\n".join(hits))
    sys.exit(1)
print("No client or case details found.")
