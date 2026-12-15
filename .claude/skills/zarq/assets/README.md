# ZARQ skill assets

Templates expect an `assets/` folder next to them (fonts from `public/fonts/`, photos from `public/`).

## reels/
- `classes-reel.html`, `digital-reel.html` - animated reels; render with
  `REEL=classes-reel.html node render.cjs <this folder> <frames dir> '<warp json>'`
  Needs in `assets/`: geist-400/500/600, geist-mono-500, instrument-serif-400(-italic) woff2;
  classes: robotics.webm (VP9 cut of Pexels 7868196), robotics-car.jpg, zarq-site-mobile.jpg, kids-robotics-class.jpg;
  digital: zarq-site-desktop.jpg, zarq-site-mobile.jpg.
- `mix.py <warp.json> <voice> <out.wav>` (classes) and `mix_digital.py <warp.json> <out.wav> [voice]`;
  set ZARQ_AUDIO_SRC to a folder with music.mp3 and the effect files named in references/video.md.

## instagram/
- `posts.html` - all launch-week slides, profile picture and highlight covers (1080x1350 / 1080x1920);
  `node render.cjs <this folder>` writes one PNG per `section[id]` into `out/`.
  Needs in `assets/`: the fonts, founder-lesedi-headshot.jpg, kids-robotics-class.jpg, robotics-car.jpg, robotics-wiring.jpg.

## academy/
- `ZARQ-Academy-registration-pack.pdf`: 8-page fillable registration pack (application, parent consent, terms, POPIA and media consent, code of conduct). Formal monochrome edition (Rev. 1, Dec 2026): ruled form grid, Q seal from favicon.svg (qpath.txt), awaiting Lesedi's approval.
- `ZARQ-Academy-ZA-06-placement-letter-template.pdf`, `ZARQ-Academy-ZA-07-learner-pass-template.pdf` (8 bank-card passes, front + back), `ZARQ-Academy-ZA-08-skills-and-pathways-guide.pdf`: learner documents in the same formal edition (Dec 2026), awaiting Lesedi's approval. Learner numbers are 9 digits, numbers only: 2-digit year + group digit (1 Juniors, 2 Youth, 3 Future) + 6-digit running number, e.g. 273000001. Certificate wording only, never "accreditation"; free external courses are "recommended free online learning", no partnership claims or logos. Certificate of completion template (ZA-09) deferred.
- Rebuild: `python3 build_docs.py - <outdir>` (blank templates) or `python3 build_docs.py learner.json <outdir>` (filled letter + pass), then `node render.cjs <outdir>/<file>.html` per file. Filled learner copies hold personal information: keep them out of the repo.
- Rebuild (pack): `python3 build.py` (writes pack.html) → `node render.cjs $PWD/pack.html` (design.pdf + fields.json) → `python3 fill.py` (adds the fillable fields). Run in a scratch copy of the folder.
