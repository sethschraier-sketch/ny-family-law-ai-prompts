---
name: "spanish-client-message"
description: "Draft an email, text or plain-language explanation for a Spanish-speaking client in English, then produce a formal Latin American Spanish version with DeepL."
---

# Spanish client message (DeepL)

Use whenever the attorney needs to communicate with a Spanish-speaking client: emails, texts, court-date reminders, explanations of an order, stipulation or next steps. Also use when a client writes in Spanish (translate to English first with DeepL so the attorney can read it).

## Steps

1. **Draft in English first** in [YOUR WRITING STYLE]. Short sentences and plain words; avoid legal jargon or explain it in one clause. Short English translates more accurately. Put names, dates, times, courtroom/part and file numbers in exactly as they should appear.
2. **Translate with DeepL `translate-text`**: sourceLang `EN`, targetLangs `["ES-419"]` (Latin American Spanish). Pass the surrounding sentence as `context` when translating a fragment. Don't translate the content yourself; DeepL produces every Spanish sentence.
3. **Make it formal.** DeepL Free ignores `formality` and tends to use "tú". Run the Spanish through DeepL `rephrase-text` with targetLang `ES` and writingStyle `business`, which converts it to "usted". Check for usted forms (su, usted, acuda, traiga). If "tú" forms remain, rephrase once more; if they still remain, flag them instead of editing by hand. (DeepL Pro users can set `formality: more` in step 2 instead.)
4. **Check key legal terms.** Flag (don't silently change) any line where DeepL rendered one of these very differently:
   - Family Court: Tribunal de Familia
   - custody: custodia
   - visitation / parenting time: visitas / régimen de visitas
   - order of protection: orden de protección
   - petition: petición
   - violation petition: petición por incumplimiento
   - court date: fecha de corte / cita judicial
   - adjourned: aplazado
   - Attorney for the Child: abogado del menor
   - child support: manutención de menores
   - stipulation / agreement: acuerdo / estipulación
   - judge: juez / jueza; referee: árbitro judicial
5. **Check names, numbers and dates.** Every name, dollar amount, date, time, address and file number in the Spanish must match the English exactly.

## Output

Both versions as exact text, Spanish first (what gets sent), then English so the attorney can confirm what it says:

**Spanish (to send):**
> ...

**English (what it says):**
> ...

Then list anything flagged in steps 3 to 5, or "No issues flagged."

## Rules

- Never send the message. Create an email draft only if asked.
- For a document (order, stipulation, letter), use DeepL `upload-document` with target `ES-419` to keep the layout.
- If DeepL isn't connected or a limit is reached, stop and say so. Don't fall back to translating it yourself.
