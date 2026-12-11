# ZARQ email kit (Zoho Mail)

- `sig-*.html`: the four signatures saved in Zoho (Lesedi full, Lesedi short for replies, ZARQ Info, ZARQ Admin). Text-only, inline styles, Georgia/Arial fallbacks.
- `templates-build.py`: source of the four Zoho templates (quote, welcome & next steps, class registration received, partnership intro). Run it in this folder to regenerate `templates.json` and `preview.html`.
- Voice: warm, human, lightly youthful ("Welcome aboard!", "Free, no catch"), no emojis or slang. Yellow `[brackets]` are fill-ins.
- Templates carry no signature (Zoho adds it per From address) and no launch-price end date (not decided).
- Saving: Zoho Mail connector `ZohoMail_save_mail_template` (account 6974499000000008002). Zoho has no template name field; the subject is the name.
- `style-guide.html`: the 2-page Email Style Guide v1.0 (render to A4 PDF with Playwright, printBackground). Fonts load from public/fonts.
