# Eish, My First Robot! · Volume 1
# Chapter 13 · If This, Then That: Conditions

Status: draft for review (Dec 2026).

> **Part 5 · Teach Your Robot to Make Decisions**
> Build level: [Cardboard Model] → [Simulation]
> In this chapter you will:
> - learn how robots make choices using conditions
> - use "if… then… else…" to give a robot two paths
> - play the traffic light game
> - write the rule that lets Chommie follow a line

---

## 1. Two roads

Mam' Zola drew a road on the board. Halfway along, it split into two.

"Every day you make hundreds of choices," she said. "If it's raining, you take an umbrella. If you're hungry, you eat. If Lwazi's shoelace is untied…"

"…he falls over," said Naledi.

"…he ties it," said Mam' Zola, "*if* he's clever."

Lwazi looked down. His lace was untied. He tied it, very slowly, while everyone watched.

"Chommie needs to make choices too," said Mam' Zola. "Last week it could only do one thing: *if* it's dark, move forward. Today, we give it a second road."

---

## 2. Meet the big idea: conditions

A **condition** is a question that has only two answers: **yes** or **no** (programmers also say **true** or **false**).

- *Is it dark?* Yes or no.
- *Is the bumper pressed?* Yes or no.
- *Is the light red?* Yes or no.

Robots use conditions to choose what to do. We write them like this:

> **If** *(condition)* **then** *(do this)*.

Sometimes we want the robot to do one thing if the answer is yes, and a **different** thing if the answer is no. For that, we add **else** (which means "otherwise"):

> **If** it is dark **then** turn on the light,
> **else** turn off the light.

Now the robot always knows what to do, whatever the answer.

### Inside a loop
Conditions are most powerful inside a **forever loop** (Chapter 12). The robot keeps asking the question, again and again, and changes what it does as the world changes:

> **Repeat forever:**
> **If** the bumper is pressed **then** turn right,
> **else** move forward.

> **Remember:** the **sensor** answers the question. The **controller** checks the condition and chooses. The **actuator** acts.

---

## 3. Real life: machines that choose

- **Automatic doors:** if someone is in front of the door, then open, else stay closed.
- **Kettles:** if the water is boiling, then switch off, else keep heating.
- **Street lights:** if it is dark, then switch on, else switch off.
- **Fridges:** if it's too warm inside, then switch the cooling on, else switch it off.
- **Pedestrian crossings:** if the green walking person is showing, then it's safe to cross, else wait.
- **Phones:** if the right fingerprint or PIN is entered, then unlock, else stay locked.

> **Hawu! Fun Fact**
> The world's first traffic light was put up in London in 1868, before cars existed. It was for horse carts, was lit with gas and was worked by hand by a policeman. A few weeks later, the gas leaked and the light exploded. Today's traffic lights are much safer, and many are run by controllers.

---

## 4. Kasi conversation

*Panel 1. A busy crossing in town. The crew and Gogo Mabandla wait at a pedestrian crossing. The signal shows a red standing person.*

**Lwazi:** There's no car coming. Let's go!

**Gogo Mabandla:** Haibo! *If* the red man is showing, *then* we wait.

*Panel 2. A taxi zooms past from around the corner, right where Lwazi would have been.*

**Lwazi:** …Okay. We wait.

*Panel 3. The signal changes to a green walking person. They start to cross.*

**Ayanda:** If green, then cross. Else, wait. Gogo, you think like a robot.

**Gogo Mabandla:** No, my child. Robots think like grannies. Careful.

*Panel 4. On the other side, Tumi puts his hands on his hips.*

**Tumi:** If I'm hungry, then I get a vetkoek. Else…

**Naledi:** Else nothing. You're always hungry.

**Tumi:** Then it's a forever loop.

---

## 5. Let's try it

### Part A: The traffic light game [Cardboard Model]

**What you need:** three cards or paper plates coloured **red**, **amber** and **green**; a clear space; one person to be the **Traffic Light**.

**The rules (the program):**
> **Repeat forever:**
> **If** green, **then** walk forward.
> **Else if** amber, **then** walk slowly on the spot.
> **Else** (red), **then** freeze.

1. Everyone is a robot. Stand at one end of the space.
2. The Traffic Light holds up one colour at a time, in any order, and changes it often.
3. Robots follow the rules. Anyone who breaks the rule goes back to the start.
4. First robot to reach the other end becomes the next Traffic Light.
5. **New program:** change the rules! For example: *if green, then hop; if amber, then turn around; else, sit down.* Play again.

### Part B: Follow the line, the human way [Cardboard Model]

This is how a robot with **one** light sensor can follow the edge of a line.
1. Make a curvy line on the floor with dark tape (or chalk), about as wide as your hand.
2. One person is **Chommie**. They walk slowly beside the line, looking only straight down at one spot just in front of their toes. That spot is their "sensor".
3. The program:
> **Repeat forever:**
> **If** the sensor sees **dark** (the tape), **then** step forward and turn a little to the **right**.
> **Else** (bright floor), **then** step forward and turn a little to the **left**.
4. Follow the line from one end to the other. Do you zigzag? That's what real line-following robots do!

### Part C: Conditions in a simulator [Simulation]

Use your club's block-coding website or app. Look for an **if… then… else** block.
1. Make a sprite or robot that moves forward forever.
2. Add: **if** it touches the edge (or a wall), **then** turn around.
3. Try: **if** a key is pressed, **then** change colour, **else** stay the same.

No computer? Draw your program on paper as a flowchart: a diamond shape for the question, with a "yes" arrow and a "no" arrow.

> **Starter (Tumi's version)**
> Play *If, If, If!*
> A grown-up says a rule: "**If** I touch my head, **then** you clap!" Then they do different actions. Only clap when the condition is true!
> Then try a rule with else: "If I touch my head, clap. Else, stamp."

---

## 6. Think about it

1. Why does a condition only have two answers?
2. What's the difference between "if… then" and "if… then… else"? When do you need else?
3. In Part B, why did you zigzag along the line instead of walking straight?
4. Gogo said robots think like grannies: careful. Why is it important for robots to check conditions *before* they act?

---

## 7. Eish, something went wrong!

**The mistake:** Lwazi wrote this program for a robot that should stay inside a box drawn on the floor:

> **Repeat forever:**
> **If** the sensor sees the line, **then** turn around.

He tested it, and it worked! The robot reached the edge and turned back. Then it reached the other edge… and turned back.

Then Naledi switched the main hall lights off. The robot rolled straight out of the box and under the table.

**What went wrong?** Lwazi forgot two things:
1. He never told the robot what to do when it **didn't** see the line. He got lucky: the robot was already moving forward from an earlier program.
2. He only tested in one kind of light. In the dark, the sensor couldn't see the line at all.

**How to fix it:**
- Add **else**, so the robot always knows what to do: *else, move forward.*
- **Test every path:** make sure you test what happens when the answer is **yes** *and* when it's **no**.
- Test in different conditions, just like in Chapter 5.

**Another common mistake:** checking conditions in the wrong order. If a robot checks "Is it day?" before "Is there a fire?", and only does the first one that's true, it might miss the fire! Put the most important (or most dangerous) question **first**.

---

## 8. Challenge accepted! [Level Up]

**Gogo's smart garden tap.**
Gogo wants a robot tap that waters her spinach, but she doesn't want to waste water.
The robot has two sensors: a **soil moisture sensor** (is the soil dry?) and a **light sensor** (is it night?).

1. Write a program with **if… then… else** that waters the garden only when the soil is dry **and** it's evening or night (so less water dries up in the sun).
2. Draw it as a flowchart, with a diamond for each question.
3. What should happen if it's raining? Do you need a third sensor, or does the soil sensor already handle it? Explain.
4. Which question should the robot ask **first**? Why?

---

## 9. Quick recap

- A **condition** is a question with two answers: **yes or no** (true or false).
- **If… then…** tells a robot what to do when the answer is yes.
- **If… then… else…** gives the robot a plan for **both** answers.
- Conditions inside a **forever loop** let a robot keep checking and react as things change.
- **Test every path,** in different conditions. Put the most important question first.

---

## 10. Check your understanding

**A. Finish the rule with "else".**
1. If it is raining, then take an umbrella, else ______.
2. If the bumper is pressed, then turn around, else ______.

**B. Condition or not a condition?** (A condition has a yes or no answer.)
3. Is the door open?
4. Turn left.
5. Is the water boiling?

**C. True or false?**
6. "Else" tells the robot what to do when the condition is false.
7. A robot only needs to test the "yes" path of its program.

**D. Think and explain.**
8. Write an if… then… else rule for a robot that switches a fan on when it's hot.

> **Teach it back**
> Teach someone at home the traffic light game, or play *If, If, If!* with them. Explain what "else" means. Then colour in your Chapter 13 stamp in your Inventor Passport.

---

## 11. New words, no stress

| Word | What it means |
|---|---|
| **condition** | A question with only two answers: yes or no (true or false). |
| **if… then** | A rule that says what to do when a condition is true. |
| **else** | "Otherwise": what to do when the condition is false. |
| **true / false** | Programmers' words for yes and no. |
| **flowchart** | A drawing of a program, with diamonds for questions and arrows for what happens next. |

Sesotho and isiXhosa words to be added by first-language reviewers.

---

## Ending

The crew turned Part B into Chommie's program:

> **Repeat forever:**
> **If** dark, **then** move forward and turn a little right.
> **Else**, move forward and turn a little left.

Mam' Zola put Chommie on the black tape. It rolled forward… wiggled right… wiggled left… wiggled right… and followed the curve all the way to the end of the line.

The whole crew cheered. Tumi did a victory dance. Gogo, who had come to collect Lwazi, clapped from the door.

Then Chommie reached the end of the tape, where Ayanda had left her toolbox on the floor. Chommie bumped into it. And kept pushing. And pushing.

"Eish," said everyone at once.

"It's following the line perfectly," said Naledi. "But it can't see what's *in front* of it."

Ayanda looked at Chommie, then at her toolbox. "It needs a second sensor. One that looks ahead."

---

## Answer section (goes in the answer key at the back of the book)

1. Any sensible answer, for example: leave the umbrella at home.
2. Any sensible answer, for example: move forward.
3. Condition.
4. Not a condition (it's an instruction).
5. Condition.
6. True.
7. False. Test both the "yes" and "no" paths.
8. For example: If it is hot, then switch the fan on, else switch the fan off.

**Part B (for facilitators):** the walker follows one edge of the tape, not the middle. Turning a little right on dark and a little left on bright makes them zigzag along the right-hand edge of the line (the tape stays on their left). Real single-sensor line followers work this way. Walkers who look up at the line ahead are "cheating" with extra sensors (their eyes!), which is a nice discussion point.

**Level Up:** one good answer is: Repeat forever: if the soil is dry, then (if it's dark, then open the tap, else close the tap), else close the tap. A soil sensor already handles rain, because rain makes the soil wet. Either question can go first in this case, but a good reason should be given; many learners will choose "Is the soil dry?" first because there's no point checking the time if the soil is wet.

---

## Illustration briefs

Use the character "Look" lines from the book bible word for word, plus: "flat vector children's book illustration, light paper texture, warm natural light, South African setting".

- **IMG 13.1 · Chapter opener.** Mam' Zola beside a board with a road splitting in two. Lwazi slowly tying his shoelace while the crew watches, amused.
- **IMG 13.2 · If, then, else (diagram art).** A simple flowchart: a diamond "Is it dark?" with a YES arrow to "Light on" and a NO arrow to "Light off", inside a looping arrow labelled "Repeat forever". Teal highlight.
- **IMG 13.3 · Machines that choose.** Spot drawings: automatic door opening; kettle with a switch clicking off; streetlight at dusk; a pedestrian signal with red standing and green walking figures; a phone fingerprint unlock.
- **IMG 13.4 · Hawu! first traffic light.** A Victorian London street with horse carts and a tall gas-lamp traffic signal with arms, a policeman operating it. Historic, gentle; no explosion shown.
- **IMG 13.5 · Kasi conversation strip.** Four panels at a town pedestrian crossing as described in section 4: Gogo's arm out stopping Lwazi; a taxi passing safely in its lane; then the green signal and the crew crossing; Tumi with a vetkoek.
- **IMG 13.6 · Traffic light game.** A child holding up a red paper plate while a line of children freeze in funny poses; one child wobbling.
- **IMG 13.7 · Human line follower (diagram art).** Top view of a curvy tape line with footprints zigzagging along its right-hand edge; a small "sensor spot" circle in front of the toes.
- **IMG 13.8 · Ending.** Chommie at the end of the tape line pushing against Ayanda's toolbox; the crew groaning "Eish"; Gogo at the door.

## Notes for review
- Fact-checked December 2026: first traffic signal installed outside the Houses of Parliament, London, on 9 December 1868 (some sources say 10 December); gas-lit and worked by a policeman; it exploded on 2 January 1869. Text says "a few weeks later" and leaves out injury details. Confirmed.
- Sources: https://en.wikipedia.org/wiki/History_of_traffic_lights
- Road safety: the kasi scene models waiting for the green signal; the taxi stays in its lane.
- "Else if" appears only in the traffic light game; keep it informal at this level.
- Part B describes real single-sensor edge-following.
- Forward references: Chapter 14 (obstacles and sensors together), Chapter 15 (debugging), Chapter 22 (alarms).
- Build level: Cardboard Model then Simulation (paper flowchart alternative given).
- Estimated class time: one 90-minute session.
