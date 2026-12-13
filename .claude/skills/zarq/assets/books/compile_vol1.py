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
    toc.append(f"{num}. {title}")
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

n = len(chapters)
manuscript = [
    "# Eish, My First Robot!",
    "*Build it. Code it. Fix it. A robotics adventure for young South African inventors*",
    "ZARQ Young Inventors · Volume 1",
    f"Review draft · {n} of 28 chapters · December 2026",
    "---",
    "## Contents",
    "\n".join(toc),
    "---",
    "\n\n---\n\n".join(body),
    "---",
    "## Answer key",
    "\n\n".join(answers),
]
(OUT / "book-vol1-manuscript.md").write_text("\n\n".join(manuscript) + "\n")
(OUT / "book-vol1-production-notes.md").write_text(
    "# Eish, My First Robot! · Production notes\n\n"
    "Illustration briefs and review notes, by chapter.\n\n"
    + "\n\n---\n\n".join(notes) + "\n")
print(f"Compiled {n} chapters")
