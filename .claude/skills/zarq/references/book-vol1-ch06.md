# Eish, My First Robot! · Volume 1
# Chapter 6 · The Robot Brain: Controllers

Status: draft for review (Dec 2026).

> **Part 3 · Meet the Parts of a Robot**
> Build level: [Cardboard Model]
> In this chapter you will:
> - meet the controller, the part that makes a robot's choices
> - find out how a controller uses rules to turn inputs into outputs
> - discover controllers hiding in everyday machines
> - be the controller in a card game

---

## 1. The little green board

Chommie sat on the table with its new light sensor taped to the front. Mam' Zola pointed to the little green board inside.

"This is Chommie's controller," she said. "The brain."

Lwazi squinted at it. "That's a brain? It's smaller than my thumb."

"It doesn't need to be big," said Mam' Zola. "It doesn't think about lunch or soccer or what to say to Naledi. It does one thing: it reads the sensors, checks its rules and decides what to do next. Again and again, very fast."

"So it's like Lwazi," said Naledi, "but it follows rules."

"Haibo!"

Tumi put his ear against Chommie. "I can't hear it thinking."

"That's because," said Ayanda, "it's waiting for its rules."

---

## 2. Meet the big idea: the controller decides

In Chapter 5 you learnt that a sensor **notices**. Now meet the part that **decides**: the **controller**.

The controller is a small computer inside the robot. It does three things over and over:

1. **Read the inputs.** It checks what the sensors are reporting. *Is it dark? Is the bumper pressed?*
2. **Check the rules.** It looks at its instructions, called the **program**. *If the bumper is pressed, then stop.*
3. **Send the outputs.** It tells the robot's parts what to do. *Motors: stop. Light: on.*

This happens so fast that a robot can check its sensors many times every second.

Many robots use a **microcontroller**: a whole tiny computer on one small chip, built to control a machine.

> **Important:** The controller only does what its program says. If a rule is missing or wrong, the controller can't fix it by itself. People write the rules, so people are responsible for them.

---

## 3. Real life: controllers are hiding everywhere

Many machines at home and in town have a small controller inside, even if they're not robots.

- **Microwave oven.** *Input:* the buttons you press, and a switch that knows if the door is shut. *Rule:* heat for the time chosen, but only while the door is shut. *Output:* heating, a turning plate, a beep.
- **Washing machine.** *Input:* the programme you choose and sensors for water level. *Rule:* fill, wash, rinse, spin, in order. *Output:* opening the water valve, turning the drum.
- **Traffic lights (our robots!).** *Input:* a timer, and at some crossings a sensor that notices waiting cars. *Rule:* green, then amber, then red, in a safe order. *Output:* the lights.
- **Robot vacuum.** *Input:* the bumper and other sensors. *Rule:* if the bumper is pressed, back up and turn. *Output:* the wheel motors and brushes.

The washing machine and microwave aren't robots: they don't move around and decide where to go. But they have the same kind of brain inside.

> **Hawu! Fun Fact**
> The computer that helped fly astronauts to the Moon in 1969 had much less memory than a cheap phone today. A modern phone has many thousands of times more. The Moon computer worked because its programmers wrote very careful rules.

---

## 4. Kasi conversation

*Panel 1. Mr Dube's spaza shop. He puts two pies into a small microwave and presses some buttons.*

**Tumi:** Mr Dube, does the microwave have a brain?

**Mr Dube:** Ha! A small one. Smaller than mine, I hope.

*Panel 2. Lwazi reaches for the door while it's still humming.*

**Lwazi:** I want to check if they're hot.

**Mr Dube:** Wait, wait! …See? It stopped by itself.

*Panel 3. Ayanda leans in, looking at the door hinge.*

**Ayanda:** There must be a switch that senses the door opening. And a rule: door open, stop heating.

**Mr Dube:** Somebody made that rule so nobody gets hurt. Clever person.

*Panel 4. The microwave beeps. Mr Dube hands over the pies.*

**Lwazi:** So the microwave is clever?

**Naledi:** No, the person who wrote its rules is clever. The microwave just follows them.

**Mr Dube:** Like you two follow my rule. Pay first, then eat.

---

## 5. Let's try it: Be the Controller

### What you need
- Paper cut into cards (or the cut-out page at the back of the book)
- **Input cards:** DARK · BRIGHT · BUMPER PRESSED · CLAP · NOTHING
- **Output cards:** MOVE FORWARD · STOP · TURN LEFT · TURN RIGHT · LIGHT ON · LIGHT OFF · BEEP
- A **Rule sheet** (below)
- Groups of three: **Sensor**, **Controller** and **Motor** (the motor acts out what the controller says)

### Rule sheet: Program A
| IF the input is… | THEN the output is… |
|---|---|
| BUMPER PRESSED | STOP, then TURN RIGHT |
| DARK | LIGHT ON |
| BRIGHT | LIGHT OFF |
| CLAP | MOVE FORWARD |

### Steps
1. The **Sensor** shuffles the input cards and turns one over.
2. The **Controller** reads it, checks the rule sheet and holds up the matching output card or cards. No guessing: only the rule sheet counts.
3. The **Motor** acts it out: walk forward, stop, turn, switch on a torch, beep.
4. Play 10 rounds, then swap jobs.
5. **Round 2, new program:** Use the same input cards with this new rule sheet.

### Rule sheet: Program B
| IF the input is… | THEN the output is… |
|---|---|
| BUMPER PRESSED | BEEP, then TURN LEFT |
| DARK | STOP |
| BRIGHT | MOVE FORWARD |
| CLAP | LIGHT ON |

6. Talk about it: the robot's body didn't change. What changed? (The program, the rules in its brain.)

> **Starter (Tumi's version)**
> Play *Controller Says.*
> The facilitator holds up a picture card: a sun, a moon or a hand clapping. The rules are on the wall:
> **sun = walk, moon = sleep (crouch down), clap = jump.**
> Follow the rule, not the facilitator's face! The facilitator might try to trick you by pointing the wrong way.

---

## 6. Think about it

1. In Program A, the robot turned right after a bump. In Program B, it turned left. The robot's body was the same. What does that tell you about programs?
2. What happened when the Sensor turned over the NOTHING card? Was there a rule for it?
3. Mr Dube's microwave stops when the door opens. Why is it important that someone wrote that rule?
4. If you could write one rule for Chommie with its new light sensor, what would it be?

---

## 7. Eish, something went wrong!

**The mistake:** In the card game, Lwazi was the Controller. The Sensor turned over **NOTHING**.

Lwazi looked at the rule sheet. No rule for NOTHING. He froze. The Motor froze. Everyone waited.

"Do something!" said Naledi.

"I can't," said Lwazi, in his best robot voice. "Instruction unclear."

**What went wrong?** The rule sheet had no rule for "nothing is happening". A real controller with a missing rule might freeze, keep doing its last action, or do something nobody expected.

**How to fix your thinking:** When you write rules, check that **every possible input** has a rule, including "nothing". The crew added:

| IF the input is… | THEN the output is… |
|---|---|
| NOTHING | keep doing the last action |

**Another common mistake:** "The controller is clever, so it will work out what we meant."
No. A controller does exactly what the rules say, not what you meant. Chapter 9 is all about this.

---

## 8. Challenge accepted! [Level Up]

**Gogo's smart security light.**
Gogo Mabandla's light switches on whenever it senses movement, even in the middle of the day. That wastes electricity.

Write a rule sheet for a better controller. It has **two** sensors: a **motion sensor** and a **light sensor**.
1. List every combination of inputs. (Hint: there are four. Moving + dark, moving + bright, still + dark, still + bright.)
2. For each combination, write the output: LIGHT ON or LIGHT OFF.
3. Which combination is the only one that should switch the light on?
4. Extra challenge: add a rule so the light stays on for one minute after the movement stops. What new input does the controller need? (Hint: think about time.)

---

## 9. Quick recap

- The **controller** is the robot's brain. It **decides**.
- It reads the **inputs**, checks the **rules** in its **program**, and sends the **outputs**, over and over, very fast.
- Many robots use a **microcontroller**, a tiny computer on one chip.
- Change the program and the same robot behaves differently.
- A controller does exactly what its rules say, so every possible input needs a rule.
- People write the rules, so people are responsible for them.

---

## 10. Check your understanding

**A. Put the controller's three jobs in order.**
1. Send the outputs · Read the inputs · Check the rules

**B. Input, rule or output?**
2. "The bumper is pressed."
3. "If the bumper is pressed, then stop."
4. "The motors stop."

**C. True or false?**
5. A controller can work out what you meant, even if your rule is wrong.
6. The same robot can behave differently if you change its program.
7. A microwave has a small controller inside.

**D. Think and explain.**
8. Why should a rule sheet have a rule for "nothing is happening"?

> **Teach it back**
> Show someone at home a machine with a controller inside (a microwave, kettle, TV remote or washing machine). Explain one input, one rule and one output. Then colour in your Chapter 6 stamp in your Inventor Passport.

---

## 11. New words, no stress

| Word | What it means |
|---|---|
| **controller** | The robot's "brain": it follows instructions and makes choices. |
| **microcontroller** | A tiny computer on one chip, made to control a machine. |
| **program** | A set of instructions or rules that a computer follows. |
| **rule** | An instruction that says what to do in a certain situation: "If this, then that." |
| **input** | Information that goes into a robot, often from a sensor. |
| **output** | What a robot does or shows, like moving or lighting up. |
| **memory** | The part of a computer that stores the program and information. |

Sesotho and isiXhosa words to be added by first-language reviewers.

---

## Ending

By the end of the session, Chommie had a sensor and a brain. Ayanda wrote its very first rule on a card and stuck it to the WANTED poster:

> **IF it is dark, THEN move forward.**

"Why forward?" asked Naledi.

"The sensor will point down at the floor," said Ayanda. "While it sees the dark tape line, it keeps going. We'll make it better later."

Mam' Zola switched off the lights. Chommie's sensor noticed. Chommie's controller checked the rule. Chommie's controller sent the output: *move forward.*

Chommie didn't move.

"Eish," said Lwazi. "It's broken."

"It's not broken," said Mam' Zola, switching the lights back on. "It decided. But it has nothing to move *with*."

Everyone looked at Chommie's two little wheels, sitting loose in a box.

---

## Answer section (goes in the answer key at the back of the book)

1. Read the inputs → Check the rules → Send the outputs.
2. Input.
3. Rule.
4. Output.
5. False. It does exactly what the rule says, not what you meant.
6. True.
7. True.
8. Otherwise the controller doesn't know what to do when nothing happens. It might freeze or do something unexpected. (Any similar answer.)

**Be the Controller (for facilitators):** the key learning is that the body stays the same while the program changes the behaviour, and that missing rules cause problems. Watch for Controllers who "help" by guessing: gently point them back to the rule sheet.

**Level Up, Gogo's smart security light:**
| Motion | Light | Output |
|---|---|---|
| moving | dark | LIGHT ON |
| moving | bright | LIGHT OFF |
| still | dark | LIGHT OFF |
| still | bright | LIGHT OFF |
Only "moving + dark" switches the light on. For the extra challenge, the controller needs a **timer** (a clock) as an extra input.

---

## Illustration briefs

Use the character "Look" lines from the book bible word for word, plus: "flat vector children's book illustration, light paper texture, warm natural light, South African setting".

- **IMG 6.1 · Chapter opener.** Chommie on the table with a small light sensor taped to its front and its back panel open. Mam' Zola points to a small green circuit board; Lwazi holds up his thumb beside it to compare; Tumi presses his ear to Chommie.
- **IMG 6.2 · Read, check, send (diagram art).** A loop with three labelled stops: a sensor icon → "Read the inputs"; a small chip with a rule card → "Check the rules"; a wheel and a lamp → "Send the outputs". A curved arrow returns to the start. Teal highlight.
- **IMG 6.3 · Controllers around you.** Four spot drawings: microwave with a small chip shown inside a cut-away; washing machine; a traffic light at a four-way crossing; a robot vacuum turning at a wall.
- **IMG 6.4 · Hawu! Moon computer.** A simple retro computer keypad with number buttons beside a modern phone, with a small Moon and rocket in the background. No real logos or agency marks.
- **IMG 6.5 · Kasi conversation strip.** Four panels inside Mr Dube's spaza shop as described in section 4. Mr Dube: older man, flat cap, apron, friendly smile; hand-painted shop sign with no real brand names. Pies in a small generic microwave.
- **IMG 6.6 · Be the Controller.** Three children at a table: one flipping an input card (DARK), one checking a rule sheet, one acting as the Motor, switching on a torch. Cards drawn clearly enough to read.
- **IMG 6.7 · Controller Says (Starter).** Young children in a hall: some crouched "asleep" in front of a moon card, one giggling as the facilitator points the wrong way.
- **IMG 6.8 · Eish! Instruction unclear.** Lwazi frozen holding a rule sheet with a NOTHING card on the table; the Motor child frozen mid-step; Naledi with hands up in frustration.
- **IMG 6.9 · Ending.** Dark hall lit only by a doorway. Chommie on the floor next to a dark tape line, wheels loose in a cardboard box beside it; the crew looking at the wheels.

## Notes for review
- Fact-checked December 2026 (all confirmed): Apollo Guidance Computer memory (about 2,048 words of erasable memory and about 36,864 words of fixed "rope" memory, roughly 4 KB and 72 KB) compared with a basic modern phone (several gigabytes), so "many thousands of times more" is a safe understatement. Microwave door interlock switches stop heating when the door opens. Some traffic lights use vehicle sensors (for example loops in the road); others are timer-only, so the text says "at some crossings".
- Sources: https://www.righto.com/2019/07/software-woven-into-wire-core-rope-and.html
- No brand of microcontroller or kit named (kit-neutral).
- The cut-out cards should go on a printable page at the back of the book.
- Forward references: Chapter 7 (actuators and motors), Chapter 9 (instructions and sequences), Chapter 13 (conditions: "if this, then that").
- Build level: whole chapter is Cardboard Model. No electricity used by learners.
- Estimated class time: one 60–90 minute session.
