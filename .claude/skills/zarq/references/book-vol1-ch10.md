# Eish, My First Robot! · Volume 1
# Chapter 10 · Grid Games: Writing Your First Algorithm

Status: draft for review (Dec 2026).

> **Part 4 · Think Like a Robot**
> Build level: [Cardboard Model]
> In this chapter you will:
> - learn what an algorithm is
> - use a grid to give robot instructions that are the same for everyone
> - write and test your first algorithm with arrow cards
> - find more than one way to solve the same problem

---

## 1. The masking-tape map

By the time the others arrived, Mam' Zola and Ayanda had covered part of the hall floor in masking tape. It made a big grid of squares, five squares across and five squares down, each one big enough to stand in.

"It's like a giant morabaraba board," said Naledi.

"Or a chessboard," said Lwazi. "I'm the king."

"Today, nobody is the king," said Mam' Zola. "Today, everyone is a robot. Every square is one **move**. Big legs, small legs, wheels, it doesn't matter. One square is one square."

Tumi stood in a square and looked at his feet, then at Mam' Zola's. "So now we're the same size?"

"On the grid, yes," said Ayanda. "That's the whole point."

---

## 2. Meet the big idea: algorithms

An **algorithm** (say: AL-guh-rith-um) is a set of clear steps to solve a problem or finish a task. A recipe is an algorithm. The steps for tying your shoes are an algorithm. A robot's program is made of algorithms.

On our grid, a robot only understands three commands:

| Card | Command | What the robot does |
|---|---|---|
| ⬆ | **Forward** | Moves one square forward, in the direction it's facing |
| ↰ | **Turn left** | Turns left on the spot (a quarter turn). It doesn't move to a new square. |
| ↱ | **Turn right** | Turns right on the spot (a quarter turn). It doesn't move to a new square. |

That's all. With just these three commands, a robot can reach any square on the grid.

**Important:** "left" and "right" are always from the **robot's** point of view, not yours. If the robot is facing you, its left is your right!

> **An algorithm needs:** a clear **start** (where the robot is and which way it faces), clear **steps**, and a clear **end** (where it should stop).

---

## 3. Real life: algorithms that find the way

- **Map apps** on phones use algorithms to find a route from one place to another, and to choose the quickest one when there's traffic.
- **Warehouse robots** in some big warehouses drive along grid lines or marked paths on the floor to bring shelves to the workers.
- **Robot vacuums** use algorithms to decide how to cover a whole room without missing a spot.
- **Taxi drivers** have their own algorithms in their heads: which roads to take at which time of day.

There is often **more than one** algorithm that works. Programmers try to find one that is short, quick and safe.

> **Hawu! Fun Fact**
> The word *algorithm* comes from the name of a mathematician called al-Khwarizmi, who lived and worked in Baghdad about 1,200 years ago. His books about solving number problems step by step were later translated, and his name turned into a new word.

---

## 4. Kasi conversation

*Panel 1. The crew sits on the wall outside Mr Dube's shop. A visitor with a backpack walks up, looking at her phone.*

**Visitor:** Excuse me, how do I get to the clinic?

**Lwazi:** Easy. Go down there, turn by the big tree, then go a bit, and it's by the place with the blue gate.

*Panel 2. The visitor looks more confused than before.*

**Naledi:** Eish. Let me try. Walk straight down this road to the second corner. Turn left. Walk past three houses. The clinic is the fourth building, on your right.

*Panel 3. Ayanda adds something, pointing the other way.*

**Ayanda:** Or you can go up this road and turn right at the school. It's a bit longer, but it has a pavement the whole way.

*Panel 4. The visitor smiles and waves thanks as she leaves.*

**Mr Dube** *(from the doorway)*: Two good algorithms. And one disaster.

**Lwazi:** Hawu, Mr Dube! Since when do you know algorithms?

**Mr Dube:** I've been giving directions to this clinic for thirty years.

---

## 5. Let's try it: the floor-grid robot game

### What you need
- Masking tape or chalk to make a 5 × 5 grid on the floor (or draw a small grid on paper and use a bottle cap as the robot)
- Arrow cards: lots of ⬆ (forward), ↰ (turn left) and ↱ (turn right)
- A "treasure" (a ball, a bag or a picture)
- A few "obstacles" (cushions or boxes)
- Groups of three: **Programmer**, **Robot** and **Checker**

### Steps
1. **Set up.** Put the Robot in a corner square, facing along one side of the grid. Place the treasure in another square.
2. **Write the algorithm.** The Programmer lays out arrow cards in a line, in order, from the start to the treasure. The Robot doesn't move yet.
3. **Check it.** The Checker follows the cards with a finger on the grid (or in their head) before the Robot moves. Spot any bugs?
4. **Run it.** The Robot follows the cards one by one. Turns happen on the spot. The Checker watches carefully.
5. **Debug.** Did the Robot reach the treasure? If not, find the card that went wrong and fix it.
6. **Add obstacles.** Put two or three obstacles on the grid. The Robot may not step on them. Write a new algorithm.
7. **Find another way.** Can you write a different algorithm that also works? Which one uses fewer cards?
8. Swap jobs.

> **Starter (Tumi's version)**
> Use a small paper grid and a toy or bottle cap. Use only **forward** cards to start, then add turns.
> First, the grown-up lays the cards and you move the toy. Then you lay the cards for them!

### Grid template (paper version)

|   | A | B | C | D | E |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |
| 4 | | | | | |
| 5 | | | | | |

---

## 6. Think about it

1. Why does a grid make instructions fairer and clearer than "steps"?
2. Did your group find more than one algorithm that worked? Which was best, and why?
3. Why does "turn left" not move the robot to a new square?
4. In the kasi conversation, what made Lwazi's directions a "disaster"? Use the word *clear* or *exact* in your answer.

---

## 7. Eish, something went wrong!

**The mistake:** Lwazi was the Programmer. His Robot, Tumi, was facing **towards** Lwazi. Lwazi laid a ↰ **turn left** card, pointing to *his own* left.

Tumi turned to *his* left, which was the opposite way. He walked straight into a cushion.

"Tumi! I said LEFT!"

"I did go left!" said Tumi, sitting in the cushion. "My left!"

**What went wrong?** Left and right depend on which way you're facing. Lwazi was thinking from his own point of view, not the robot's.

**How to fix your thinking:**
- Always imagine you're **standing inside the robot**, facing where it faces.
- Turn your own body the same way as the robot before you choose a card.
- Some programmers draw a small arrow on the robot (or stick a "nose" on its front) so they always know which way it's facing.

**Another common mistake:** forgetting the starting direction. An algorithm that works when the robot faces north won't work if it starts facing east. Always say where the robot starts **and** which way it faces.

---

## 8. Challenge accepted! [Level Up]

**Cattle crossing.**
Draw a 6 × 6 grid on paper. The robot starts in the bottom-left corner, facing up. The kraal is in the top-right corner.
1. Mark 5 squares as "cattle" (obstacles) anywhere you like, but leave at least one path open.
2. Write an algorithm using ⬆, ↰ and ↱ to reach the kraal without touching any cattle.
3. Count your cards. Now find the **shortest** algorithm you can. How many cards did you save?
4. Swap papers with a partner and test each other's algorithms with a bottle cap.
5. **Think deeper:** is the shortest algorithm always the best? What if one route goes past a muddy patch? What else might matter, apart from the number of steps?

---

## 9. Quick recap

- An **algorithm** is a set of clear steps to solve a problem.
- A **grid** makes moves exact: one square is one square, for everyone.
- Our grid robot knows three commands: **forward**, **turn left** and **turn right**. Turns happen on the spot.
- Left and right are always from the **robot's** point of view.
- An algorithm needs a clear **start** (place and direction), clear **steps** and a clear **end**.
- There's often more than one algorithm that works. Look for one that's short, quick and safe.

---

## 10. Check your understanding

**A. Follow the algorithm.** The robot starts in square A5 (bottom-left), facing up (towards row 1).
⬆ ⬆ ↱ ⬆ ⬆
1. Which square does the robot finish in?
2. Which way is it facing at the end?

**B. True or false?**
3. "Turn right" moves the robot into the square on its right.
4. There can be more than one algorithm that solves the same problem.
5. If the robot is facing you, its left is the same as your left.

**C. Think and explain.**
6. Why must an algorithm say which way the robot is facing at the start?

> **Teach it back**
> Draw a small grid at home and use a bottle cap as a robot. Ask someone to give it a destination, then write the algorithm to get there. Explain why left and right depend on the robot. Then colour in your Chapter 10 stamp in your Inventor Passport.

---

## 11. New words, no stress

| Word | What it means |
|---|---|
| **algorithm** | A set of clear steps to solve a problem or finish a task. |
| **grid** | A pattern of squares in rows and columns, like a chessboard. |
| **command** | One instruction a robot understands, like "forward". |
| **direction** | The way something is facing or moving. |
| **obstacle** | Something in the way. |
| **route** | The way you choose to get from one place to another. |

Sesotho and isiXhosa words to be added by first-language reviewers.

---

## Ending

At the end of the session, Lwazi wanted to beat everyone. He made a huge grid on paper, 10 squares by 10, and wrote an algorithm to get Chommie from one corner to the other, all the way around the edge.

It took two whole pages of arrow cards.

⬆ ⬆ ⬆ ⬆ ⬆ ⬆ ⬆ ⬆ ⬆ ↱ ⬆ ⬆ ⬆ ⬆ ⬆ ⬆ ⬆ ⬆ ⬆ ↱ ⬆ ⬆ ⬆ …

"Yoh," said Naledi, reading it. "That's a lot of the same card."

Ayanda looked at it for a long time. "It's the same thing again and again. Nine forwards, turn right. Nine forwards, turn right."

"It's a pattern," said Tumi, who had been colouring in the arrows.

Mam' Zola smiled. "Tumi's right. And next week, we'll find out how patterns can save you a lot of cards."

---

## Answer section (goes in the answer key at the back of the book)

1. C3. (From A5 facing up: forward to A4, forward to A3, turn right to face along row 3, forward to B3, forward to C3.)
2. Facing right (towards column E).
3. False. It turns on the spot.
4. True.
5. False. Its left is your right.
6. The same cards send the robot in a different direction if it starts facing a different way, so the algorithm wouldn't work. (Any similar answer.)

**Grid game (for facilitators):** check that Robots turn on the spot and that every group states the start square and direction. Encourage groups to find two different working algorithms and compare them. On the Level Up, accept any working algorithm; praise those who think about safety (mud, cattle) as well as length.

---

## Illustration briefs

Use the character "Look" lines from the book bible word for word, plus: "flat vector children's book illustration, light paper texture, warm natural light, South African setting".

- **IMG 10.1 · Chapter opener.** A large masking-tape grid on the hall floor. Tumi stands in one square comparing his small feet with Mam' Zola's; Lwazi poses like a king; Naledi and Ayanda kneel, finishing the tape lines.
- **IMG 10.2 · Three commands (diagram art).** Three arrow cards with a small top-view robot (with a clear "nose") showing: one square forward; a quarter turn left on the spot; a quarter turn right on the spot.
- **IMG 10.3 · Robot's left (diagram art).** A child facing the reader with a robot beside them, both labelled "MY LEFT" and "MY RIGHT", showing they're opposite to the reader's view.
- **IMG 10.4 · Hawu! al-Khwarizmi.** A scholar in a library in old Baghdad, writing numbers and diagrams in a large book, with shelves of scrolls behind. Respectful, historically inspired, no specific portrait claimed.
- **IMG 10.5 · Kasi conversation strip.** Four panels outside Mr Dube's spaza shop as described in section 4: a visitor (young adult woman with a backpack) asking for directions; Naledi pointing clearly; Mr Dube laughing in the doorway.
- **IMG 10.6 · Floor-grid game.** Three children: a Programmer laying arrow cards in a row, a Robot child turning on the spot in a square, a Checker following with a finger. Cushions as obstacles, a ball as treasure.
- **IMG 10.7 · Eish! wrong left.** Tumi sitting in a cushion, laughing, pointing to his own left; Lwazi pointing to *his* left, the opposite way. Small arrows show each one's left.
- **IMG 10.8 · Ending.** Lwazi proudly holding two long pages covered in arrow cards; Tumi colouring in the arrows; Ayanda circling a repeating chunk with her finger.

## Notes for review
- Fact-checked December 2026 (all confirmed): the word "algorithm" from the Latinised name of Muhammad ibn Musa al-Khwarizmi, who worked at the House of Wisdom in Baghdad in the 9th century (about 1,200 years ago). Warehouse robots that bring shelves to workers (goods-to-person systems) are in use in some large warehouses; wording kept general, no company named.
- Sources: https://findanexpert.unimelb.edu.au/news/81898-why-are-algorithms-called-algorithms
- Morabaraba is a traditional Southern African board game, used as a familiar comparison.
- Directions in the kasi conversation are fictional (Maluti View); no real streets named.
- Forward references: Chapter 11 (patterns), Chapter 12 (loops).
- Build level: Cardboard Model (unplugged programming).
- Estimated class time: one 60–90 minute session.
