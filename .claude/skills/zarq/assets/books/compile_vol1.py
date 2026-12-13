#!/usr/bin/env python3
"""Compile Volume 1 chapter drafts into two review files.

- book-vol1-manuscript.md: the reader's text, chapters in order, with the
  answer sections gathered into an answer key at the back.
- book-vol1-production-notes.md: illustration briefs and review notes per chapter.

Run from anywhere: python3 compile_vol1.py
"""
import re
from pathlib import Path

REF = Path(__file__).resolve().parents[2] / "references"
OUT = Path(__file__).resolve().parent

chapters = sorted(REF.glob("book-vol1-ch[0-9][0-9].md"))
toc, body, answers, notes = [], [], [], []

for path in chapters:
    text = path.read_text()
    m = re.search(r"^# Chapter (\d+) · (.+)$", text, re.M)
    num, title = m.group(1), m.group(2).strip()
    toc.append(f"Chapter {num} · {title}")
    # split off production sections
    reader, _, prod = text.partition("\n## Illustration briefs")
    reader, _, ans = reader.partition("\n## Answer section")
    # drop the volume line and the status line
    reader = re.sub(r"^# Eish, My First Robot! · Volume 1\n", "", reader)
    reader = re.sub(r"^Status:.*\n\n?", "", reader, flags=re.M)
    reader = reader.replace(f"# Chapter {num} ·", f"## Chapter {num} ·", 1)
    # demote headings inside the chapter by one level
    lines = []
    for line in reader.strip().splitlines():
        if line.startswith("## ") and not line.startswith(f"## Chapter {num} ·"):
            line = "#" + line
        lines.append(line)
    body.append("\n".join(lines).rstrip("-\n "))
    ans = ans.split("\n", 1)[1] if ans else ""
    answers.append(f"### Chapter {num} · {title}\n\n{ans.strip().rstrip('-').strip()}")
    notes.append(f"## Chapter {num} · {title}\n\n### Illustration briefs{prod.rstrip()}")


def extra(name, label):
    """Front or back matter: reader text plus production notes."""
    path = REF / name
    if not path.exists():
        return "", ""
    text = path.read_text()
    reader, _, prod = text.partition("\n## Illustration briefs")
    reader = re.sub(r"^# .*\n", "", reader, flags=re.M)
    reader = re.sub(r"^Status:.*\n\n?", "", reader, flags=re.M)
    notes.append(f"## {label}\n\n### Illustration briefs{prod.rstrip()}")
    heads = re.findall(r"^## (.+)$", reader, re.M)
    return reader.strip().rstrip("-\n "), heads


front, front_heads = extra("book-vol1-front-matter.md", "Front matter")
back, back_heads = extra("book-vol1-back-matter.md", "Back matter")
toc = front_heads + toc + back_heads + ["Answer key"]
# chapter notes were collected first; put front matter notes before them
notes = [x for x in notes if x.startswith("## Front")] + \
    [x for x in notes if x.startswith("## Chapter")] + \
    [x for x in notes if x.startswith("## Back")]

n = len(chapters)
manuscript = [
    "# Eish, My First Robot!",
    "*Build it. Code it. Fix it. A robotics adventure for young South African inventors*",
    "ZARQ Young Inventors · Volume 1",
    f"Review draft · {n} of 28 chapters · December 2026",
    "---",
    "## Contents",
    "\n".join(f"- {t}" for t in toc),
    "---",
    front,
    "---",
    "\n\n---\n\n".join(body),
    "---",
    back,
    "---",
    "## Answer key",
    "\n\n".join(answers),
]
(OUT / "book-vol1-manuscript.md").write_text("\n\n".join(manuscript) + "\n")
(OUT / "book-vol1-production-notes.md").write_text(
    "# Eish, My First Robot! · Production notes\n\n"
    "Illustration briefs and review notes: front matter, chapters, back matter.\n\n"
    + "\n\n---\n\n".join(notes) + "\n")
print(f"Compiled {n} chapters")
