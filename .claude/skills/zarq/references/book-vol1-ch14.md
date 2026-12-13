# Eish, My First Robot! · Volume 1
# Chapter 14 · Watch Out! Obstacles and Sensors Together

Status: draft for review (Dec 2026).

> **Part 5 · Teach Your Robot to Make Decisions**
> Build level: [Cardboard Model] → [Simulation]
> In this chapter you will:
> - put sense, decide and act together in one loop
> - give a robot two sensors and two jobs
> - run an obstacle course with a "sensor" partner
> - solve a maze with one simple rule

---

## 1. Chommie gets a second eye

Mam' Zola opened a small bag and took out a new part. It had two round silver "eyes" side by side on a little board.

"Yoh, it's got a face!" said Tumi.

"It's a **distance sensor**," said Ayanda, who had read ahead. "One side sends out a sound that's too high for us to hear. The other side listens for the echo. Like the bat in Chapter 5."

"So now Chommie has two sensors," said Naledi. "One looking down at the line, and one looking ahead."

"And one brain to listen to both," said Mam' Zola. "That's today's puzzle. What should Chommie do when the line says *go* but the distance sensor says *something's in the way*?"

Lwazi raised his hand. "Crash bravely?"

"Try again," said everyone.

---

## 2. Meet the big idea: the sense–decide–act loop

You've met all the pieces. Now we put them together.

Every robot that moves safely runs a loop like this, again and again, many times a second:

> **Repeat forever:**
> 1. **Sense:** read all the sensors.
> 2. **Decide:** check the conditions, in order of importance.
> 3. **Act:** send the outputs to the motors, lights or speaker.

This is called the **sense–decide–act loop** (some engineers call it the *sense–think–act* loop). Because it repeats so fast, a robot can react to things that change, like a person stepping in front of it.

### Two sensors, one decision
When a robot has more than one sensor, the controller must decide **which one matters most right now**. Safety comes first:

> **Repeat forever:**
> **If** something is close in front, **then** stop and turn.
> **Else if** the line sensor sees dark, **then** move forward and turn a little right.
> **Else** move forward and turn a little left.

The obstacle question comes **first**. If something is in the way, the robot doesn't even bother with the line until the way is clear.

---

## 3. Real life: robots that dodge

- **Robot vacuums** use bump sensors and other sensors to avoid walls, furniture and stairs. Some have "cliff sensors" underneath that notice when the floor drops away, so they don't fall down steps.
- **Reversing sensors** in cars beep faster as the car gets closer to something. Some cars can even brake by themselves.
- **Warehouse robots** use sensors to stop if a person walks into their path.
- **Lawnmower robots** turn back at the boundary wire and stop their blades if they are lifted up.
- **Self-driving test cars** use many sensors at once: cameras, radar and laser sensors. Their controllers combine all the information to decide what to do.

> **Hawu! Fun Fact**
> Some robot vacuums have a small spinning tower on top that shines an invisible laser around the room many times a second. By timing the reflections, the robot builds a map of the room, so it knows where it's been and where it still needs to clean.

---

## 4. Kasi conversation

*Panel 1. Naledi's Aunt Mpho has a new robot vacuum. It hums across her lounge floor. The crew sits on the couch with their feet up.*

**Aunt Mpho:** Watch it go around the coffee table. It never bumps the same leg twice.

*Panel 2. The vacuum rolls towards the edge of the step down to the kitchen. It stops just at the edge and turns.*

**Lwazi:** Hawu! It saw the step!

**Ayanda:** There must be a sensor underneath, looking down. If the floor disappears, then stop.

*Panel 3. Tumi lies on the floor in its path, giggling.*

**Tumi:** Will it eat me?

**Aunt Mpho:** It will bump you very gently and go around. You're just another obstacle, Tumi.

*Panel 4. The vacuum taps Tumi's shoulder, turns and rolls away.*

**Tumi** *(offended)*: It didn't even say sorry.

**Naledi:** It doesn't have a sorry sensor.

---

## 5. Let's try it

### Part A: Obstacle course with a sensor partner [Cardboard Model]

This builds on the Human Sensor game from Chapter 5, but now the Robot follows a **written program**, just like a real controller.

**What you need:** a clear space, soft obstacles (cushions, boxes, bags), a tape "line" on the floor that weaves between them, a blindfold (optional), and groups of four: **Robot**, **Line Sensor**, **Distance Sensor** and **Safety Spotter**.

> **Safety:** Move slowly. The Safety Spotter stays beside the Robot and can call "FREEZE!" at any time. Robots can walk, roll or move a toy car on a table.

**The program (stick it on the wall):**
> **Repeat forever:**
> **If** the Distance Sensor says "CLOSE!", **then** stop, turn right on the spot, and step forward once.
> **Else if** the Line Sensor says "DARK", **then** step forward and turn a little right.
> **Else** step forward and turn a little left.

1. The Robot closes their eyes and stands at the start of the line.
2. The **Line Sensor** watches the floor just in front of the Robot's feet and says "DARK" or "BRIGHT" before every step.
3. The **Distance Sensor** watches ahead and says "CLOSE!" if an obstacle is within one step.
4. The Robot follows the program exactly, one step at a time.
5. Run the course. Then put an obstacle right **on** the line. What does the Robot do?
6. Swap jobs. Then try changing the program so the robot gets back to the line after going around an obstacle.

### Part B: Avoider in a simulator [Simulation]
In your club's block-coding website or app:
1. Make a sprite or robot move forward in a **forever** loop.
2. Draw a few "walls" (coloured shapes) on the stage.
3. Add: **if** touching the wall colour, **then** turn 90° (or back up and turn).
4. Run it. Does it get stuck anywhere? Try turning a different amount.

> **Starter (Tumi's version)**
> Play *Bumper Cars, Robot Style.*
> Everyone walks slowly around the room with arms held out in front like bumpers. **If** your bumper touches something, **then** stop, say "beep!", turn and walk again. No running, no pushing!

---

## 6. Think about it

1. Why does the obstacle question come **before** the line question in the program?
2. What happened when an obstacle was right on the line? How could you fix the program?
3. Aunt Mpho's vacuum stops at the step. Which sensor do you think does that, and where is it?
4. Tumi said the vacuum didn't say sorry. Should robots that work around people be polite? How could a robot show that it noticed someone?

---

## 7. Eish, something went wrong!

**Mistake 1: stuck in the corner.**
Lwazi was the Robot. His program said: *if close, then turn right.* He walked into a corner. Wall in front: turn right. Wall in front again: turn right. Wall in front again…

He turned around and around in the corner until Naledi was dizzy just watching.

"Lwazi, you're stuck in a loop!"

"I'm following the program!" said Lwazi, still spinning.

**What went wrong?** In a corner, turning right only a little brings the robot straight back to a wall. Turning the same small amount, the same way, every time, can trap a robot.

**How to fix it:** Turn **further** (for example, a half turn), or **back up** a step before turning, or sometimes turn left and sometimes right.

**Mistake 2: too fast to notice.**
Naledi made her Robot take big, fast steps to win. The Distance Sensor shouted "CLOSE!", but by then the Robot was already in the cushions.

**What went wrong?** The robot moved further between checks than its sensor could see. In real robots, the controller must check the sensors often enough for the speed it's going.

**How to fix it:** Go slower, take smaller steps, or check the sensors more often.

---

## 8. Challenge accepted! [Level Up]

**The right-hand rule maze.**
There's a famous rule for getting out of many mazes:
> **Keep your right hand on the wall, and keep walking.**

1. Draw a maze on squared paper (or build one with books and boxes on the floor). Keep all the walls joined to the outside edge.
2. Write the rule as a robot program with conditions. *(Hint: you'll need to ask: Is there a wall on my right? Is there a wall in front?)*
3. Test it with a bottle cap or a person. Does it reach the exit?
4. Now build a maze with a wall in the middle that **isn't** joined to anything (an "island"). Start next to the island. Does the rule still work? Why or why not?

---

## 9. Quick recap

- Safe robots run a **sense–decide–act loop**, again and again, many times a second.
- With **two or more sensors**, the controller must decide which matters most. **Safety first.**
- Put the most important condition **first** in the program.
- Robots can get **stuck** if they always react the same way. Plan for corners.
- A robot must check its sensors **often enough** for how fast it moves.

---

## 10. Check your understanding

**A. Put the loop in order.**
1. Act · Sense · Decide

**B. Which should come first in the program? Why?**
2. "If the line is dark, then turn right" or "If something is close, then stop"?

**C. True or false?**
3. A robot only needs to check its sensors once, at the start.
4. A robot vacuum can use a sensor underneath to notice a step.
5. Turning the same small amount every time can make a robot get stuck in a corner.

**D. Think and explain.**
6. Why must a fast robot check its sensors more often than a slow one?

> **Teach it back**
> Play *Bumper Cars, Robot Style* with someone at home (slowly!). Then explain the sense–decide–act loop. Colour in your Chapter 14 stamp in your Inventor Passport.

---

## 11. New words, no stress

| Word | What it means |
|---|---|
| **sense–decide–act loop** | The loop a robot repeats: read the sensors, choose what to do, then do it. |
| **obstacle** | Something in the way. |
| **distance sensor** | A sensor that measures how far away something is. |
| **priority** | Which thing is most important and must come first. |
| **maze** | A puzzle of paths and walls with a way out. |

Sesotho and isiXhosa words to be added by first-language reviewers.

---

## Ending

With its new distance sensor fitted and the new program loaded, Chommie rolled along the black tape. Wiggle right, wiggle left. Mam' Zola placed Ayanda's toolbox on the line.

Chommie's distance sensor noticed it. Chommie stopped. Turned. Rolled forward. Then wandered off across the hall floor, nowhere near the line.

"It didn't crash!" said Tumi.

"But it's lost," said Naledi. "It went around and never came back to the line."

Lwazi looked at the program. He looked at Chommie. He looked at the program again, his eyes moving slowly down each line.

"There's a bug in here," he said. "I can feel it. Give me a week."

Everyone stared at him.

"What?" said Lwazi. "I've made enough mistakes this year. I know what they look like."

Mam' Zola smiled. "Next week, Lwazi. Next week is your week."

---

## Answer section (goes in the answer key at the back of the book)

1. Sense → Decide → Act (then repeat).
2. "If something is close, then stop" should come first, because safety matters most. If there's an obstacle, the robot should deal with it before following the line.
3. False. It must keep checking, again and again.
4. True (often called a cliff sensor).
5. True.
6. A fast robot travels further between checks. If it doesn't check often enough, it can hit something before it notices. (Any similar answer.)

**Part A (for facilitators):** when an obstacle sits on the line, the program in the book turns the robot away but doesn't bring it back. That's on purpose: it sets up Chapter 15. Groups who fix it (for example by adding "then turn left and step forward until the Line Sensor says DARK") deserve praise.

**Level Up:** the right-hand rule works in any maze where all the walls are connected to the outside edge. If the robot starts next to an "island" wall that isn't connected, it can walk around the island forever. (This is a nice link to forever loops.)

---

## Illustration briefs

Use the character "Look" lines from the book bible word for word, plus: "flat vector children's book illustration, light paper texture, warm natural light, South African setting".

- **IMG 14.1 · Chapter opener.** Mam' Zola holds a small distance sensor with two round silver "eyes"; Tumi delighted that it looks like a face; Lwazi's hand up with a cheeky grin.
- **IMG 14.2 · Sense–decide–act loop (diagram art).** A circle with three stops: an eye/sensor icon, a chip with a question diamond, a wheel. Inside: a small robot with a line sensor underneath and a distance sensor in front. Teal highlight.
- **IMG 14.3 · Robots that dodge.** Spot drawings: robot vacuum stopping at the edge of a step with a small sensor shown underneath; car reversing with beep lines; warehouse robot stopping as a worker walks past.
- **IMG 14.4 · Hawu! laser map.** A robot vacuum with a small spinning tower, faint lines spreading out across a lounge, and a simple floor map appearing as a thought bubble.
- **IMG 14.5 · Kasi conversation strip.** Four panels in Aunt Mpho's lounge as described in section 4. Aunt Mpho at home in casual clothes; a generic round robot vacuum (no brand); Tumi lying on the floor; the vacuum tapping his shoulder.
- **IMG 14.6 · Obstacle course.** Four-person groups: a Robot with eyes closed, a Line Sensor kneeling and pointing at the tape, a Distance Sensor calling "CLOSE!", a Safety Spotter beside them.
- **IMG 14.7 · Eish! corner spin.** Lwazi spinning in a corner with dizzy swirl lines; Naledi holding her head.
- **IMG 14.8 · Ending.** Chommie wandering across the hall away from the line; Lwazi studying the program card closely, the others looking at him in surprise.

## Notes for review
- Fact-checked December 2026 (all confirmed): robot vacuum cliff sensors (downward infrared sensors); lidar towers on some robot vacuums for mapping; robotic mowers stopping blades when lifted (lift sensors); warehouse robots stopping for people. The right-hand (wall-follower) rule works for simply connected mazes and can loop forever around a free-standing wall.
- Sources: https://www.dreametech.com/blogs/blog/lidar-navigation-robot-vacuum
- The distance sensor in the story is described as ultrasonic (sound echo), matching Chapter 5; no kit or model named.
- Forward references: Chapter 15 (debugging; Lwazi becomes Doctor Debug), Chapter 19 (programming a real robot).
- Build level: Cardboard Model then Simulation.
- Estimated class time: one 90-minute session.
