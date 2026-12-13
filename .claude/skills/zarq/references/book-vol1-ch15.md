# Eish, My First Robot! · Volume 1
# Chapter 15 · Eish, It's Broken! Becoming a Debugger

Status: draft for review (Dec 2026).

> **Part 5 · Teach Your Robot to Make Decisions**
> Build level: [Cardboard Model]
> In this chapter you will:
> - learn that bugs are normal, and how to find them
> - use the Eish Loop to test and fix step by step
> - meet the most common kinds of bugs
> - go on a bug hunt with broken programs

---

## 1. Lwazi's week

Lwazi arrived early again. This time he had brought a cardboard sign. It said, in big wobbly letters: **DOCTOR IS IN.**

"What doctor?" asked Tumi.

"Doctor Debug," said Lwazi, and pointed at himself.

Naledi rolled her eyes, but she was smiling. "Since when?"

"Since I realised something," said Lwazi. "Every week, I make the most mistakes. The robot crashes, the dance never stops, the sandwich has a whole jar of jam on it. And every week, I'm the one who has to work out what went wrong."

He put the sign on the table next to Chommie.

"So I've had the most practice," he said. "Bring me your broken programs."

Mam' Zola laughed. "Then let's open the clinic."

---

## 2. Meet the big idea: bugs are normal

A **bug** is a mistake in a program or a design that makes it do something you didn't want. **Debugging** means finding and fixing bugs.

Here's a secret: **every programmer makes bugs.** Beginners, experts, people who build rockets. The difference is that good programmers have a plan for finding them.

### The Eish Loop
Every build in this book follows the same six steps. Now you know why:

1. **Predict:** What do I think will happen?
2. **Build:** Make it or write it.
3. **Test:** Try it. Watch carefully.
4. **Eish!** Something went wrong. That's normal!
5. **Fix:** Find the bug and change *one thing*.
6. **Explain:** What was wrong? How did I fix it? What did I learn?

Then go round again: predict, build, test…

### Doctor Debug's rules
- **Stay calm.** Getting angry doesn't find bugs.
- **Read the program slowly**, step by step, and act it out in your head.
- **Find where it goes wrong.** Did the first step work? The second? Find the first step that's wrong.
- **Change one thing at a time,** then test again. If you change five things at once, you won't know which one fixed it, or which one made it worse.
- **Explain it to someone else** (or to a toy, or to Chommie!). Saying it out loud often helps you spot the bug yourself.

---

## 3. Real life: the most common bugs

| Kind of bug | What it looks like | Example |
|---|---|---|
| **Wrong order** | Steps are there but in the wrong sequence | "Spread the jam" before "open the jar" (Chapter 9) |
| **Missing step** | Something important is left out | No instruction to stop (Chapter 9) |
| **Wrong number** | A count is too big or too small | 5 forwards instead of 4 in a loop (Chapter 12) |
| **Wrong direction** | Left and right mixed up | Thinking from your own view, not the robot's (Chapter 10) |
| **Never-ending loop** | A loop that never stops | The forever dance (Chapter 12) |
| **Missing else** | The robot doesn't know what to do when the answer is "no" | The robot under the table (Chapter 13) |
| **Wrong order of conditions** | A less important question is checked first | Line before obstacle (Chapter 14) |
| **Hardware bug** | The program is fine, but a part isn't | A loose wire, a flat battery, a dirty sensor |

> **Hawu! Fun Fact**
> In 1947, engineers working on an early computer found a real moth stuck inside it, causing a problem. They taped the moth into their logbook with a note: "First actual case of bug being found." Engineers already used the word "bug" for problems before then, but this moth made the story famous.

---

## 4. Kasi conversation

*Panel 1. Mr Dube's shop. His card machine beeps an error. A queue is forming. He looks stressed.*

**Mr Dube:** Eish! This machine. It worked this morning!

*Panel 2. Lwazi steps forward, standing tall.*

**Lwazi:** Doctor Debug, at your service. What changed since this morning?

**Mr Dube:** Nothing! …Well, I moved it to the other side of the counter.

*Panel 3. Ayanda points at the plug lying on the floor behind the counter.*

**Ayanda:** Is that its charging cable?

**Mr Dube:** Hawu. It came out when I moved it. The battery is finished.

*Panel 4. Mr Dube plugs it back in. The machine beeps happily. The queue cheers.*

**Mr Dube:** Doctor Debug! What do I owe you?

**Lwazi:** One cool drink. And remember: always ask *what changed?*

**Naledi:** And always check the plug first.

---

## 5. Let's try it: the bug hunt

### What you need
- **Bug cards** (below), copied or written out
- Your floor grid and arrow cards from Chapter 10, or paper grids and bottle caps
- A red pen or pencil for marking bugs
- A "DOCTOR IS IN" sign for each group (optional, but fun)

### Steps
1. Work in pairs. Take one bug card.
2. **Predict:** read the goal and the program. What *should* happen?
3. **Test:** act out the program exactly, on the grid or with your fingers.
4. **Eish!** Find the **first** step where it goes wrong. Circle it in red.
5. **Fix:** change **one thing**. Test again.
6. **Explain:** write what kind of bug it was (use the table in section 3).
7. Swap cards with another pair.

### Bug cards

**Bug card 1.** *Goal:* The robot starts in A5 (bottom-left) facing up. It should reach A1 (top-left) and stop.
> Repeat 5 times: ⬆

**Bug card 2.** *Goal:* Make a cup of tea.
> 1. Pour the boiling water into the cup. 2. Switch on the kettle. 3. Put a teabag in the cup. 4. Fill the kettle with water.

**Bug card 3.** *Goal:* A robot should stop when it bumps something, and move forward otherwise.
> Repeat forever: If bumper pressed, then stop.

**Bug card 4.** *Goal:* A night light should switch on when it's dark.
> Repeat forever: If dark, then light off. Else, light on.

**Bug card 5.** *Goal:* The robot starts in A5 facing up. It should walk to E5 (bottom-right).
> ↰ ⬆ ⬆ ⬆ ⬆

**Bug card 6.** *Goal:* Clap 3 times, then bow.
> Repeat forever: clap. Then bow.

**Bug card 7 (hardware).** *Goal:* Chommie should follow the line. The program has been checked by three people and it's correct. But Chommie just spins in circles.
> What could be wrong? List three things you'd check.

> **Starter (Tumi's version)**
> Play *Spot the Silly Step.*
> A grown-up gives instructions for something everyone knows, like getting ready for bed. One step is silly or in the wrong place: *"Put on your pyjamas, take off your shoes, take off your pyjamas, brush your teeth…"*
> Shout **"BUG!"** when you hear it, and say how to fix it.

---

## 6. Think about it

1. Why is it important to change only **one thing** at a time when debugging?
2. Which bug card was the hardest? What made it hard?
3. Mr Dube's machine problem wasn't in the program at all. Why is it good to check simple things first?
4. How did Lwazi change from Chapter 1 to now? What does that tell you about making mistakes?

---

## 7. Eish, something went wrong!

**The mistake:** this time, it wasn't Lwazi's. It was Ayanda's.

Ayanda was helping fix Chommie's program from last week. She was sure the problem was in step three. She changed step three. Chommie still got lost. She changed step three again. Still lost. She changed it a third time.

"Let's check step three again," she said quietly, for the fourth time.

Lwazi pulled his chair next to hers. "Can I ask the doctor question?"

Ayanda nodded.

"Did you check step one?"

She hadn't. Step one was fine. Step two was fine. Step three was fine. But at the very end of the program, there was no instruction to turn back towards the line. The bug was in the step that **wasn't there**.

**What went wrong?** Ayanda was so sure where the bug was that she only looked in one place.

**How to fix your thinking:**
- Don't decide where the bug is before you test. Start at the **beginning** and check every step.
- Remember: sometimes the bug is a step that's **missing**.
- Ask someone else to look. A fresh pair of eyes helps, even for clever people.

"Thank you, Doctor," said Ayanda. And for the first time, she didn't keep her idea to herself until it was perfect. She shared it, half-finished, with the whole crew.

---

## 8. Challenge accepted! [Level Up]

**Make a bug card for someone else.**
1. Write a short program (5–8 steps) that does something useful: a grid route, a recipe, a dance, a robot rule.
2. Test it to make sure it works.
3. Now hide **one** bug in it. Choose a kind from the table in section 3.
4. Swap with a partner. Time how long it takes them to find and fix your bug.
5. **Extra challenge:** hide **two** bugs of different kinds. Does your partner find both? Which one was harder to spot, and why?

---

## 9. Quick recap

- A **bug** is a mistake that makes a program or design do the wrong thing. **Debugging** is finding and fixing it.
- **Everyone makes bugs.** Good programmers have a plan for finding them.
- Use the **Eish Loop:** Predict → Build → Test → Eish! → Fix → Explain.
- Start at the beginning. Find the **first** wrong step. **Change one thing at a time.**
- Check simple things first (power, plugs, wires), and ask **what changed?**
- Sometimes the bug is a step that's **missing**.

---

## 10. Check your understanding

**A. Put the Eish Loop in order.**
1. Fix · Test · Predict · Explain · Build · Eish!

**B. What kind of bug is it?** (Use the table in section 3.)
2. A robot turns left when it should turn right.
3. A loop repeats 6 times when it should repeat 5.
4. A program has no instruction to stop.

**C. True or false?**
5. Expert programmers never make bugs.
6. When debugging, it's best to change lots of things at once to save time.
7. Sometimes a problem is in the hardware, not the program.

**D. Think and explain.**
8. Why is asking "What changed?" a good debugging question?

> **Teach it back**
> Play *Spot the Silly Step* with someone at home. Then teach them the six steps of the Eish Loop. Colour in your Chapter 15 stamp in your Inventor Passport.

---

## 11. New words, no stress

| Word | What it means |
|---|---|
| **bug** | A mistake in a program or design. |
| **debug** | To find and fix mistakes. |
| **predict** | To say what you think will happen before you test. |
| **test** | To try something out to see if it works. |
| **hardware** | The physical parts of a robot or computer, like wires, motors and sensors. |
| **software** | The programs and instructions that tell hardware what to do. |

Sesotho and isiXhosa words to be added by first-language reviewers.

---

## Ending

With the missing step added, Chommie rolled along the line, met the toolbox, stopped, turned, went around it, turned back and found the line again.

The crew was silent for one second. Then the hall exploded with cheering. Tumi ran a lap. Naledi hugged Ayanda. Mam' Zola clapped slowly, the way she only did when something was truly earned.

Lwazi stood very straight next to his sign.

"Doctor Debug," said Naledi, and bowed. "Okay. You've earned it."

From then on, nobody called him anything else when something broke.

Mam' Zola put Chommie back in its box. "You've taught Chommie to sense, decide and act. You can find and fix your own mistakes. You're ready for the big one."

"What big one?" asked Tumi.

"Part 6," said Mam' Zola. "You're going to design and build your *own* robots."

---

## Sharp sharp! Part 5 complete

You've finished **Part 5: Teach Your Robot to Make Decisions**. You can now:
- use **loops** to repeat instructions
- use **if… then… else** to help a robot choose
- put sensors together in a **sense–decide–act loop**, safety first
- find and fix bugs with the **Eish Loop**

Colour in your **Part 5 badge** in your Inventor Passport. You're officially a debugger. Doctor Debug would be proud.

---

## Answer section (goes in the answer key at the back of the book)

1. Predict → Build → Test → Eish! → Fix → Explain.
2. Wrong direction.
3. Wrong number.
4. Missing step.
5. False. Everyone makes bugs.
6. False. Change one thing at a time, so you know what fixed it.
7. True.
8. If something worked before and now doesn't, the change is often where the bug is. (Any similar answer.)

**Bug cards (for facilitators):**
1. Wrong number: from A5 to A1 is 4 moves, not 5. Fix: repeat 4 times.
2. Wrong order: fill the kettle → switch on the kettle → put a teabag in the cup → pour the boiling water (the teabag step can also come first).
3. Missing else: add "else, move forward".
4. Wrong way round (swapped then and else): if dark, then light **on**; else, light **off**.
5. Wrong direction: from A5 facing up, turn **right** (↱) to face E, then ⬆ ⬆ ⬆ ⬆.
6. Never-ending loop: use "repeat 3 times: clap", then bow.
7. Hardware: for example, one motor not connected or wired backwards, a loose wheel, flat or wrongly inserted batteries, a dirty or loose sensor.

---

## Illustration briefs

Use the character "Look" lines from the book bible word for word, plus: "flat vector children's book illustration, light paper texture, warm natural light, South African setting".

- **IMG 15.1 · Chapter opener.** Lwazi proudly placing a wobbly cardboard sign "DOCTOR IS IN" next to Chommie; Tumi puzzled; Naledi smiling while rolling her eyes.
- **IMG 15.2 · The Eish Loop (diagram art).** The six-step circle icon at full size: Predict (thought bubble), Build (hands with cardboard), Test (play button), Eish! (exclamation burst), Fix (spanner), Explain (speech bubble). Teal ring with a Sunrise Yellow "Eish!" step.
- **IMG 15.3 · Hawu! the moth.** An open 1940s logbook with a real moth taped to the page and handwritten notes; old computer panels with valves in the background. No real names.
- **IMG 15.4 · Kasi conversation strip.** Four panels in Mr Dube's spaza shop as described in section 4: a generic card machine with an error beep, a queue of customers, Ayanda pointing at the unplugged cable, the queue cheering.
- **IMG 15.5 · Bug hunt.** Pairs at tables with bug cards, red pencils and paper grids; one pair has a small "DOCTOR IS IN" sign.
- **IMG 15.6 · Eish! Ayanda's step three.** Ayanda frowning at a program card with step three crossed out several times; Lwazi pulling up a chair beside her, gentle and kind.
- **IMG 15.7 · Ending.** Chommie rolling around the toolbox and back onto the black line; the crew mid-cheer, Tumi running, Naledi hugging Ayanda; Lwazi standing straight beside his sign.
- **IMG 15.8 · Part 5 badge.** Round passport badge: a magnifying glass over a tiny bug next to a loop arrow and an if-diamond, with "DEBUGGER" and "PART 5" lettering, Glacier Teal accent.

## Notes for review
- Fact-checked December 2026 (all confirmed): the 1947 moth found in the Harvard Mark II computer and taped into the logbook with the note "First actual case of bug being found" (the logbook is held by the Smithsonian); the word "bug" for technical faults is older (used in the 1800s, including by Edison). Text says this so it doesn't claim the moth invented the word.
- Sources: https://www.si.edu/object/log-book-computer-bug:nmah_334663
- Character arcs: Lwazi becomes "Doctor Debug" (bible: by Chapter 15) and Ayanda learns to share ideas before they're perfect (bible: her growth). Both happen here; later chapters can build on them.
- Bug card 7 links to the hardware/software words.
- Forward references: Part 6 (Chapters 16–19), Chapter 27 (Build, Test, Eish, Repeat).
- Build level: Cardboard Model (unplugged).
- Estimated class time: one 60–90 minute session.
