# Eish, My First Robot! · Volume 1
# Chapter 19 · Plug In the Brain: Program a Real Robot

Status: draft for review (Dec 2026).

> **Part 6 · Build Your First Robot**
> Build level: [Simulation] / [Real Robot] [Adult needed]
> In this chapter you will:
> - connect sensors, a controller and motors in one working robot
> - write a real program with blocks and send it to a robot
> - test, debug and improve your program
> - use a simulator if your club doesn't have a robot kit

> **For facilitators:** this chapter works with whatever robot kit your club has, or with a free online simulator. The steps are written for any block-coding robot. Check your kit's own guide for how to connect it and send programs.

---

## 1. Thando comes to visit

On the day Chommie was going to be programmed for real, Lwazi brought a visitor. She was tall, wore a college hoodie and had a laptop bag over her shoulder.

"This is my cousin, Sis Thando," said Lwazi proudly. "She's studying electrical engineering at college in the city."

"Lwazi says you have a robot," said Thando, "and a doctor."

"Doctor Debug," said Naledi. "That's him."

Thando laughed. "In my class, we'd make him the team leader. Everyone writes bugs. The person who finds them is the most popular person in the lab."

Lwazi stood a little taller.

Mam' Zola connected Chommie to the laptop with a cable. Coloured blocks appeared on the screen, just like in the simulator.

"Everything you've learnt this year," she said, "goes in here. Sensors, decisions, loops, motors. Today, Chommie stops pretending."

---

## 2. Meet the big idea: from cards to code

All year, you've acted out programs with cards. Now you'll write the **same** programs in **code**: instructions in a language the robot's controller understands.

In this book, we use **block coding**. Each block is one instruction. You drag blocks together like puzzle pieces, and the computer turns them into code the robot can run.

### The four steps of real robot programming
1. **Write** the program on the computer, using blocks.
2. **Send** the program to the robot's controller (often called *uploading* or *downloading* to the robot). Usually this is done with a cable, or sometimes without wires.
3. **Run** the program. The robot follows it, all by itself.
4. **Test and debug.** Watch closely. If something goes wrong, change the program, send it again and test again: the **Eish Loop**.

### Blocks you'll recognise
Most block-coding tools have blocks like these:

| Block type | Looks like… | You've already met it in… |
|---|---|---|
| **Motor blocks** | *move forward*, *turn left*, *stop*, *set speed* | Chapter 7 (actuators) |
| **Sensor blocks** | *light level*, *distance*, *is the button pressed?* | Chapter 5 (sensors) |
| **Loop blocks** | *repeat 4 times*, *forever* | Chapter 12 (loops) |
| **Condition blocks** | *if… then… else* | Chapter 13 (conditions) |
| **Wait blocks** | *wait 1 second* | Chapter 9 (exact instructions) |

> **The best news:** if you can write a program with cards, you can write it with blocks. The thinking is the same.

---

## 3. Real life: programs everywhere

- **Every robot** in this book, from robot vacuums to milking robots, runs a program written by people.
- **Programmers** write code in many languages. Some use blocks, many use typed words. They all use the same ideas: sequences, loops, conditions and debugging.
- **Updates:** when a phone or robot vacuum gets an "update", it's receiving a new, improved program, often to fix bugs someone found.
- **Testing on simulators:** engineers often test programs in a simulator first, before running them on an expensive real robot. If the simulated robot crashes, nothing breaks.

> **Hawu! Fun Fact**
> In 2021, a small helicopter called *Ingenuity* flew on Mars. It was planned to make just five test flights. It made 72. Because messages take minutes to reach Mars, Ingenuity flew using its own program and sensors. Engineers on Earth could only send instructions before each flight and wait to hear how it went.

---

## 4. Kasi conversation

*Panel 1. During a break, the crew sits outside the hall with Thando, sharing vetkoek.*

**Ayanda:** Sis Thando, how did you know you wanted to be an engineer?

**Thando:** I didn't, at first. I fixed my granny's radio when I was twelve. Then the kettle. Then the neighbours started bringing me things.

*Panel 2. Lwazi grins.*

**Lwazi:** Just like me and Mr Dube's card machine!

**Thando:** Exactly like that. I asked so many questions that my teacher said, "Thando, go and study this properly."

*Panel 3. Tumi, with sugar on his face, looks up.*

**Tumi:** Is it hard?

**Thando:** Yoh, sometimes. Maths is hard. Some days nothing works. But the day it works…

*Panel 4. Thando smiles at Chommie through the hall window.*

**Thando:** …the day it works, you feel like you can build anything.

**Naledi** *(quietly to Ayanda)*: I want that feeling.

**Ayanda:** We're about to get it.

---

## 5. Let's try it: program a real robot

> [Adult needed] An adult helps connect the robot to the computer and checks cables and batteries. Robots run on the floor, away from stairs and table edges. Keep fingers clear of wheels and gears when the robot is switched on. Switch off before changing parts.

### What you need
- Your club's robot kit (any kit that can be programmed with blocks and has at least a light or line sensor and two motors), **or** a free online robot simulator
- A computer, tablet or laptop with the coding tool for your kit
- The connecting cable, if your kit needs one
- Charged or fresh AA batteries for the robot
- Black tape to make a line on a light floor, and an obstacle (a box)

No kit **and** no computer? Use the paper version at the end of this section.

### Mission 1: Hello, robot
1. Connect the robot and open the coding tool.
2. Write: **move forward for 1 second, then stop.**
3. Send the program to the robot and run it.
4. Your first real program! Now change the time to 2 seconds. Predict how far it will go. Test.

### Mission 2: Draw a square
1. Use a **repeat 4 times** loop with **move forward** and **turn right** inside.
2. Run it. Does the robot finish where it started?
3. If not, debug: change the turn time or the turn angle a little, and test again. (Real robots don't turn perfectly. Engineers call this **calibration**.)

### Mission 3: Follow the line
1. Make a curvy black-tape line on a light floor.
2. Write the program from Chapter 13:
> **Forever:**
> **If** the light sensor sees dark, **then** turn a little right while moving forward.
> **Else** turn a little left while moving forward.
3. Test. If it loses the line, try a slower speed, or smaller turns.

### Mission 4: Line plus obstacle (if your robot has a distance or touch sensor)
1. Add the obstacle check from Chapter 14 **first**, inside the forever loop:
> **If** something is close, **then** stop.
2. Put a box on the line. Does the robot stop before it touches it?
3. **Extra challenge:** add steps to go around the box and find the line again (Chapter 15).

### The paper version (no kit, no computer)
Write each mission as a program on paper, using drawn blocks. Then act it out on your floor grid with a partner as the robot, just like before. You're doing the same thinking a programmer does.

> **Starter (Tumi's version)**
> With a grown-up, do **Mission 1** only. You choose how many seconds the robot moves. Then make it go forward, wait, and go backward to come home. Can you make it stop exactly on a sticker on the floor?

---

## 6. Think about it

1. Which mission was hardest? Why?
2. In Mission 2, the robot didn't turn perfectly. Why might a real robot be different from the robot in your plan?
3. How was writing a program in blocks like using cards? How was it different?
4. Thando said the best part of engineering is "the day it works". What was your best moment this chapter?

---

## 7. Eish, something went wrong!

**The mistake:** the crew loaded the line-following program into Chommie and switched it on. Chommie spun in a circle. Round and round, faster and faster, like the brushbot.

"Eish!" said everyone.

Lwazi didn't touch the program. "What changed?" he asked. "The program worked in the simulator."

"So the program is probably fine," said Ayanda. "It's something on the real robot."

They checked, one thing at a time:
1. **Are the batteries fresh?** Yes.
2. **Is the sensor clean and pointing at the floor?** Yes.
3. **Are both motors working?** Lwazi held Chommie in the air and ran a simple test: *left motor forward*. The left wheel spun forward. *Right motor forward*. The right wheel spun… **backwards**.

The right motor's wires were connected the wrong way round. When the program said "forward", one wheel went forward and one went backward, so Chommie spun.

Mam' Zola switched Chommie off and swapped the two wires on the right motor. They switched on again.

Chommie rolled forward. Wiggle right, wiggle left. Along the line. Around the curve. All by itself.

**How to fix your thinking:**
- If a program works in the simulator but not on the real robot, check the **hardware**: batteries, wires, sensors, motors.
- **Test one part at a time.** Run tiny test programs, like "left motor forward", to check each part separately.
- Switch off before changing wires.

**Another common mistake:** forgetting to **send** the new program after changing it. The robot runs the *old* program and you wonder why nothing changed!

---

## 8. Challenge accepted! [Level Up]

**Make Chommie useful.**
Choose one mission and program it, using the robot kit or the simulator.

1. **Night patrol:** Chommie drives forward slowly. **If** the room gets dark, **then** it stops and switches on a light (or shows a picture on its screen).
2. **Doorbell bot:** Chommie waits. **If** its button (or touch sensor) is pressed, **then** it plays a sound and drives forward 20 cm to "greet" the visitor, then drives back.
3. **Safe sweeper:** Chommie drives forward. **If** something is close, **then** it backs up, turns a random amount and drives forward again.

For your mission:
- Draw the program as a **flowchart** first.
- Write it in blocks.
- Test it at least three times and keep a **test log**.
- Write one sentence about a bug you found and how you fixed it.

---

## 9. Quick recap

- **Code** is instructions in a language a robot's controller understands. **Block coding** uses blocks you drag together.
- Real robot programming: **write → send → run → test and debug**.
- The ideas you learnt with cards (**sequences, loops, conditions, sensors, debugging**) are the same in code.
- Real robots aren't perfect. **Calibrate** turns and speeds by testing.
- If it works in the simulator but not on the robot, check the **hardware**, one part at a time.
- Always **send** the new program after you change it.

---

## 10. Check your understanding

**A. Put the steps in order.**
1. Run · Write · Test and debug · Send

**B. Which block type?** (Motor, sensor, loop, condition or wait)
2. *forever*
3. *if… then… else*
4. *move forward*
5. *distance*

**C. True or false?**
6. If a program works in a simulator, it will always work perfectly on a real robot.
7. After changing a program, you must send it to the robot again.

**D. Think and explain.**
8. Chommie spins in a circle instead of going forward. Name two things you would check.

> **Teach it back**
> Show someone at home your program (on screen, on paper or in a photo). Explain what each block does and one bug you fixed. Colour in your Chapter 19 stamp in your Inventor Passport.

---

## 11. New words, no stress

| Word | What it means |
|---|---|
| **code** | Instructions written in a language a computer or robot understands. |
| **block coding** | Programming by dragging and joining blocks, each one an instruction. |
| **upload** | To send a program from a computer to a robot (some tools say *download*). |
| **calibrate** | To adjust and test until a machine does exactly what you want. |
| **engineer** | A person who uses science and maths to design and build things that solve problems. |
| **update** | A new, improved version of a program. |

Sesotho and isiXhosa words to be added by first-language reviewers.

---

## Ending

That evening, the crew stayed late. Chommie followed the line twelve times in a row. Then Ayanda put her toolbox on the line, and Chommie stopped, turned, went around it, and found the line again.

Thando filmed it on her phone. "I'm showing this to my lecturer," she said. "Grade 5 and 6 kids, programming a robot from scratch."

Tumi tugged her hoodie. "And Grade 2."

"And Grade 2," said Thando, and gave him a high five.

When Chommie reached the end of the line, Mam' Zola switched it off. The screen on its face showed two dot eyes and a smile.

"So that's it," said Lwazi. "We built a robot. We're finished."

"Finished?" Mam' Zola laughed. "You've learnt how to build a robot. Now you're going to learn the most important part."

"What's that?" asked Naledi.

Mam' Zola pointed out of the window, towards Gogo Mabandla's house, Mr Dube's shop and the busy road beyond.

"Who it's *for*."

---

## Sharp sharp! Part 6 complete

You've finished **Part 6: Build Your First Robot**. You can now:
- design a robot with a blueprint, for a real user
- build a strong cardboard model with wheels and moving parts
- build a brushbot that moves with real power, safely
- write, send, test and debug a real robot program (or a simulated one)

Colour in your **Part 6 badge** in your Inventor Passport. You've officially built and programmed a robot.

---

## Answer section (goes in the answer key at the back of the book)

1. Write → Send → Run → Test and debug.
2. Loop.
3. Condition.
4. Motor.
5. Sensor.
6. False. Real robots have hardware differences, like motors that aren't identical, wires and batteries.
7. True.
8. Any two, for example: are both motors wired the right way round? Are the batteries fresh? Is the sensor clean and pointing at the floor? Did I send the new program?

**Missions (for facilitators):** kits differ, so let learners find the matching blocks in your tool. Mission 2 almost never makes a perfect square on the first try; that's the calibration lesson. For Mission 3, slower speeds and smaller turns usually help. If no kit is available, the simulator or paper version meets the same learning goals.

---

## Illustration briefs

Use the character "Look" lines from the book bible word for word, plus: "flat vector children's book illustration, light paper texture, warm natural light, South African setting".

- **IMG 19.1 · Chapter opener.** Lwazi proudly introducing Sis Thando: a young woman (about 20), tall, college hoodie (no real college name), laptop bag, warm confident smile. Mam' Zola connecting Chommie to a laptop with a cable.
- **IMG 19.2 · Cards to blocks (diagram art).** Left: the paper program cards from earlier chapters. Right: the same program as generic coloured coding blocks (forever, if/else, move). An arrow between them.
- **IMG 19.3 · Write, send, run, test (diagram art).** Four steps in a loop: laptop with blocks; cable or wireless signal to the robot; robot moving; magnifying glass over the robot.
- **IMG 19.4 · Hawu! Mars helicopter.** A small four-legged helicopter with two stacked rotors hovering over red Martian ground, a rover's wheel tracks nearby. No agency logos.
- **IMG 19.5 · Kasi conversation strip.** Four panels outside the hall as described in section 4: vetkoek in a paper bag; Thando telling her story; Tumi with sugar on his face; Naledi and Ayanda looking through the window at Chommie.
- **IMG 19.6 · Missions.** Four small scenes: robot rolling forward to a sticker; robot tracing a slightly wonky square; robot following a curvy black line; robot stopping in front of a box.
- **IMG 19.7 · Eish! spinning Chommie.** Chommie spinning in circles; then Lwazi holding Chommie in the air with one wheel spinning the wrong way (arrows); Mam' Zola swapping two wires with Chommie switched off.
- **IMG 19.8 · Ending.** Evening light in the hall; Chommie going around Ayanda's toolbox on the line; Thando filming; Tumi giving her a high five; Mam' Zola pointing out of the window towards the neighbourhood.
- **IMG 19.9 · Part 6 badge.** Round passport badge: a small robot with a laptop and a cardboard box, with "ROBOT MAKER" and "PART 6" lettering, Glacier Teal accent.

## Notes for review
- Fact-checked December 2026 (all confirmed): Ingenuity Mars helicopter (first flight 19 April 2021; planned up to five test flights; completed 72 flights before its mission ended in January 2024; flew autonomously because of the signal delay).
- Sources: https://www.jpl.nasa.gov/news/after-three-years-on-mars-nasas-ingenuity-helicopter-mission-ends/
- Kit-neutral: no kit or coding tool named. The facilitator's guide can map the missions to the club's chosen kit and to free simulators.
- "Upload" and "download" are both used by different tools; both are explained.
- New supporting character: **Sis Thando**, Lwazi's cousin, electrical engineering student. Sets up Chapter 25 (jobs of the future). Add to the bible if approved. No real college named.
- "Sharp sharp" appears in the Part-complete page (as planned) and once in Chapter 18 dialogue as a genuine "all good, agreed" from Naledi to Gogo.
- Forward references: Part 7 (Chapters 20–22, robots for real people), Chapter 25 (careers).
- Build level: Simulation or Real Robot with Adult needed; paper version for no-kit clubs.
- Estimated class time: two 90-minute sessions.
