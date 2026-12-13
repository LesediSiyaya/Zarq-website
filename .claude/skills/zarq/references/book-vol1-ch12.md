# Eish, My First Robot! · Volume 1
# Chapter 12 · Again and Again: Loops

Status: draft for review (Dec 2026).

> **Part 5 · Teach Your Robot to Make Decisions**
> Build level: [Cardboard Model] → [Simulation]
> In this chapter you will:
> - learn what a loop is and why robots use them
> - use "repeat" cards to shorten your grid programs
> - meet loops that count and loops that go on forever
> - try loops in a block-coding simulator

---

## 1. One line instead of two pages

Lwazi had stuck his famous one-line program on the WANTED wall:

> Repeat 4 times: 9 forwards, turn right.

Underneath, someone had drawn a small crown.

"Today," said Mam' Zola, "we teach Chommie to understand that word: *repeat*."

She held up a new card. It was bigger than the arrow cards and shaped like a curved arrow that came back to where it started.

"This is a **loop** card. Anything you put inside it, the robot does again and again."

Tumi took it and spun around in a circle. "Like this?"

"Exactly like that," said Mam' Zola. "Until you get dizzy. Which is why every loop needs to know when to stop."

---

## 2. Meet the big idea: loops

A **loop** tells a robot to repeat some instructions. Instead of writing the same steps over and over, you write them once and put them inside a loop.

There are two main kinds of loop in this book:

**1. Counting loop: "Repeat ___ times."**
The robot repeats the instructions an exact number of times, then carries on with the next instruction.
> Repeat 4 times: ⬆ ⬆ ↱
> *(The robot goes forward, forward, turns right, and does that 4 times.)*

**2. Forever loop: "Repeat forever."**
The robot repeats the instructions again and again, until it is switched off. Many robots run a forever loop inside them: *check the sensors, decide, act, check the sensors, decide, act…*
> Repeat forever: check the light sensor.

Remember the controller's three jobs from Chapter 6? **Read, check, send.** The controller does those inside a forever loop, many times every second.

> **Loop language:** each time the robot goes through the loop is called one **repeat** (programmers sometimes say one *iteration*). The instructions inside the loop are called the loop's **body**.

---

## 3. Real life: loops everywhere

- **Washing machines** loop: turn the drum left, then right, again and again, for the whole wash.
- **Traffic lights** loop: green, amber, red, all day and all night.
- **Factory robots** loop the same set of moves thousands of times a day.
- **Your body** loops! You breathe in and out, and your heart beats, all day, without you thinking about it.
- **Songs** loop their chorus. **Clocks** loop every 12 hours.

> **Hawu! Fun Fact**
> Your heart is one of the longest-running loops you'll ever meet. It beats about 100,000 times every day: squeeze, relax, squeeze, relax, without ever being told to start again.

---

## 4. Kasi conversation

*Panel 1. The taxi rank in town. The crew waits with Gogo Mabandla. A minibus taxi pulls in, fills up and drives off. Another arrives.*

**Tumi:** Gogo, where does the taxi go?

**Gogo Mabandla:** To Maluti View and back. Then again. All day.

*Panel 2. Ayanda counts on her fingers.*

**Ayanda:** So it's a loop. Repeat: fill up, drive to Maluti View, drop off, drive back.

**Lwazi:** Repeat forever?

*Panel 3. The driver, leaning on his taxi, overhears and laughs.*

**Driver:** Forever? Haibo! Until six o'clock. Then I go home and eat.

*Panel 4. Naledi writes in her notebook.*

**Naledi:** Repeat *until* six o'clock. That's a different kind of loop.

**Mam' Zola** *(who has just arrived)*: Yoh, Naledi. You're ahead of me. That one's in Volume 2.

---

## 5. Let's try it

### Part A: Loops on the floor grid [Cardboard Model]

**What you need:** your floor grid from Chapter 10, arrow cards, and some **loop cards** (draw a big curved arrow on card, with a space to write a number). Use string or a hoop to show what's *inside* the loop.

1. Put the robot in a corner of the grid, facing along one edge.
2. Write a program to make the robot walk all the way around the edge of the grid and back to the start. Use **only one** loop card.
3. Lay the arrow cards **inside** the loop (inside the string or hoop), and write the number of repeats on the loop card.
4. Run it. Did the robot get back to the start?
5. Now use a loop to make the robot walk in a smaller square in the middle of the grid.
6. Count your cards. How many would you have needed without the loop?

### Part B: Loops in a simulator [Simulation]

Use a free block-coding website or app that your club uses. Most have a "repeat" block that wraps around other blocks.

1. Find the blocks for **move** (or forward), **turn** and **repeat**.
2. Build: **repeat 4 times: move, turn right 90 degrees.** Run it. What shape does your sprite or robot trace?
3. Change the number of repeats to 2. What happens? To 8?
4. Try a **forever** block around **move** and **turn right 15 degrees**. What happens? How do you stop it?

No computer? Do Part B on squared paper with a pencil as your "robot".

> **Starter (Tumi's version)**
> Play *Loop Dance.*
> A grown-up holds up a loop card with a number on it, and two action cards inside: *clap* and *jump*.
> Do the actions as many times as the number says. Then try a "forever" card… until the grown-up shouts **"STOP!"**

---

## 6. Think about it

1. In Part A, which instructions went inside the loop, and which went outside? Why?
2. What's the difference between a counting loop and a forever loop? Give one example of each from real life.
3. Why do many robots need a forever loop running inside them?
4. The taxi driver loops "until six o'clock". How is that different from "repeat 4 times"?

---

## 7. Eish, something went wrong!

**Mistake 1: the wrong number of repeats.**
Lwazi wanted the robot to walk around the edge of a 5 × 5 grid. He wrote:
> Repeat 4 times: ⬆ ⬆ ⬆ ⬆ ⬆ ↱

The robot walked off the edge of the grid and into the chairs.

**What went wrong?** On a 5 × 5 grid, a robot starting in a corner square only needs **4** forwards to reach the next corner, not 5. Lwazi counted the *squares*, not the *moves between them*.

**How to fix it:** Before you set the number in a loop, test **one repeat** by hand. Does one run of the loop body end in the right place? If yes, the rest will too.

**Mistake 2: the never-ending loop.**
Naledi put her dance inside a **forever** loop, and her group kept dancing… and dancing… and dancing.
"Naledi, when do we STOP?" said Ayanda.

**What went wrong?** A forever loop never stops by itself. That's fine for a robot checking its sensors, but not for a dance with an ending!

**How to fix it:** Ask yourself: **should this loop ever end?** If yes, use a counting loop, or plan a way to stop it.

---

## 8. Challenge accepted! [Level Up] [Simulation]

**Shapes with loops.**
In a block-coding simulator (or on squared paper):
1. Draw a **square** with a loop: repeat 4 times: move, turn 90°.
2. Draw a **triangle** with a loop. (Hint: how many times? How far must you turn each time? The turns in any closed shape add up to one full turn: 360°.)
3. Draw a **hexagon** (6 sides).
4. Make a table:

| Shape | Number of repeats | Turn each time |
|---|---|---|
| Square | 4 | 90° |
| Triangle | | |
| Hexagon | | |

5. Spot the pattern in your table! Can you predict the numbers for a shape with 8 sides?

---

## 9. Quick recap

- A **loop** repeats instructions, so you don't have to write them again and again.
- A **counting loop** repeats an exact number of times. A **forever loop** repeats until the robot is switched off.
- Many robots run a forever loop inside: **read the sensors, decide, act**, again and again.
- Test **one repeat** by hand before you set the number.
- Always ask: **should this loop ever stop?**

---

## 10. Check your understanding

**A. Write it with a loop.**
1. ⬆ ↱ ⬆ ↱ ⬆ ↱ ⬆ ↱
2. clap, clap, clap, clap, clap, clap

**B. Counting loop or forever loop?**
3. A robot that checks its bumper sensor the whole time it's switched on
4. A robot arm that puts exactly 12 eggs into a box
5. A security light that keeps checking for movement all night

**C. True or false?**
6. A forever loop stops by itself after a while.
7. A loop makes a program shorter.

**D. Think and explain.**
8. Why should you test one repeat of a loop before running the whole thing?

> **Teach it back**
> Teach someone at home the Loop Dance. Then explain the difference between a counting loop and a forever loop. Colour in your Chapter 12 stamp in your Inventor Passport.

---

## 11. New words, no stress

| Word | What it means |
|---|---|
| **loop** | An instruction that makes a robot repeat some steps. |
| **counting loop** | A loop that repeats an exact number of times. |
| **forever loop** | A loop that keeps repeating until the robot is switched off. |
| **iteration** | One time through a loop. |
| **simulator** | A computer program that lets you test a robot or program on screen, without a real robot. |
| **sprite** | A character or object you control in a block-coding program. |

Sesotho and isiXhosa words to be added by first-language reviewers.

---

## Ending

That afternoon, the crew wrote Chommie's new program on a big card:

> **Repeat forever:**
> **If it is dark, move forward.**

"Now Chommie will keep checking," said Ayanda. "Not just once. Again and again."

Mam' Zola put Chommie on the black tape line. It rolled forward, checking, checking, checking… then the line curved. Chommie's sensor saw the bright floor.

Chommie stopped.

"It stopped!" said Tumi. "That's better than hitting Ayanda!"

"It's better," said Ayanda. "But it's not following the line. When it sees the bright floor, it needs to do something else. Not just stop."

Naledi frowned. "So it needs two rules. *If* it's dark, do this. *If not*, do that."

Mam' Zola tapped her nose, just like Gogo. "If this, then that. Next week."

---

## Answer section (goes in the answer key at the back of the book)

1. Repeat 4 times: ⬆ ↱
2. Repeat 6 times: clap
3. Forever loop.
4. Counting loop (repeat 12 times).
5. Forever loop.
6. False. It keeps going until the robot is switched off (or a person stops it).
7. True.
8. If the loop body has a mistake, the mistake is repeated every time. Testing one repeat shows if the loop body ends in the right place. (Any similar answer.)

**Part A (for facilitators):** on a 5 × 5 grid from a corner, the edge loop is "repeat 4 times: ⬆ ⬆ ⬆ ⬆ ↱" (4 forwards, not 5).

**Level Up:** square 4 × 90°; triangle 3 × 120°; hexagon 6 × 60°; octagon 8 × 45°. Pattern: turn = 360 ÷ number of sides. (Learners don't need to write the formula; noticing the pattern is enough.)

---

## Illustration briefs

Use the character "Look" lines from the book bible word for word, plus: "flat vector children's book illustration, light paper texture, warm natural light, South African setting".

- **IMG 12.1 · Chapter opener.** The WANTED wall with Lwazi's one-line program and a hand-drawn crown. Mam' Zola holds up a big curved-arrow loop card; Tumi spins in a circle, dizzy.
- **IMG 12.2 · Inside the loop (diagram art).** A loop card drawn as a curved arrow around three arrow cards, with the number 4; beside it, the path it makes on a grid. Teal highlight.
- **IMG 12.3 · Loops in life.** Spot drawings: washing machine drum; traffic light with circular arrows; heart with a gentle beat line; clock face.
- **IMG 12.4 · Kasi conversation strip.** Four panels at a busy taxi rank as described in section 4: a white minibus taxi (no brand), the friendly driver leaning on it, Gogo with a shopping bag, Mam' Zola arriving.
- **IMG 12.5 · Floor loops.** Children on the floor grid with a hoop on the ground holding arrow cards inside it and a loop card with "4".
- **IMG 12.6 · Simulator (diagram art).** A generic block-coding screen (no real product) with a "repeat 4" block wrapped around "move" and "turn right 90", and a square drawn on the stage.
- **IMG 12.7 · Eish! forever dance.** Naledi's group still dancing, sweaty and tired, Ayanda holding up a sign: "WHEN DO WE STOP?"
- **IMG 12.8 · Ending.** Chommie stopped at the curve of the black tape line, sensor over the bright floor; Tumi cheering; Ayanda and Naledi thinking.

## Notes for review
- Fact-checked December 2026 (all confirmed): average resting heart rate 60–100 beats per minute gives roughly 86,000–144,000 beats a day, so "about 100,000" is a fair figure for children's text (children's resting rates are a little higher).
- Sources: general reference (60–100 beats per minute × 1,440 minutes ≈ 86,000–144,000 a day)
- Simulator kept generic and kit-neutral ("a free block-coding website or app your club uses"). Options for the facilitator's guide: Scratch, MakeCode simulators, Code.org.
- Naledi's "repeat until" is flagged as Volume 2 content.
- Forward references: Chapter 13 (conditions), Chapter 14 (sense-decide-act loop).
- Build level: Cardboard Model then Simulation (paper alternative given).
- Estimated class time: one 90-minute session, or two sessions if a computer lab is used.
