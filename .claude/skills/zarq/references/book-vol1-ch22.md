# Eish, My First Robot! · Volume 1
# Chapter 22 · Beep Beep! Alarms and Detectors

Status: draft for review (Dec 2026).

> **Part 7 · Become a Robot Problem-Solver**
> Build level: [Cardboard Model] → [Simulation] → [Real Robot] [Adult needed]
> In this chapter you will:
> - find out how alarms sense, decide and warn
> - learn about false alarms and missed alarms
> - design an alarm that everyone can notice, including people who can't hear it
> - build a door alarm three ways: a model, a simulation and a real circuit

---

## 1. Mr Dube's back room

Mr Dube had a problem.

"When I go to the back room to fetch stock," he told the crew, "customers come in and I don't hear them. Some wait and wait. Some leave. And some…" He looked at the sweet jar, which was a little emptier than it should have been.

"You need an alarm," said Lwazi. "A big one. WAAA-WAAA-WAAA!"

"Hawu, no!" said Mr Dube. "Then my customers will run away."

"A doorbell, then," said Naledi. "Something that tells you someone came in, but nicely."

Ayanda was thinking. "What if you're in the back room with the radio on? Or what if one day you can't hear so well?" She looked at Mr Dube's hearing aid, which she'd noticed weeks ago but never mentioned.

Mr Dube smiled. "You notice everything, Ayanda."

"Then it needs a sound *and* a light," said Ayanda.

---

## 2. Meet the big idea: alarms sense, decide and warn

An **alarm** is a machine that **senses** when something happens, **decides** whether it matters, and **warns** people.

> **Repeat forever:**
> **If** the sensor detects *(something)*, **then** warn: sound, light or vibration.
> **Else** stay quiet.

A **detector** is the sensing part. Different alarms use different detectors:
- **Door alarms** use a switch that notices when a door opens.
- **Smoke alarms** detect smoke in the air.
- **Motion alarms** detect warm moving bodies (the motion sensor from Chapter 5).
- **Water alarms** detect water where it shouldn't be, like a leaking geyser.
- **Pressure mats** detect when someone steps on them.

### Two kinds of mistakes
Every alarm can make two kinds of mistakes:
- A **false alarm**: it warns when nothing is wrong. *The alarm beeps because a cat walked past.* Too many false alarms, and people start to ignore the alarm, or switch it off.
- A **missed alarm**: it stays quiet when something *is* wrong. *Someone walks in, but the alarm doesn't notice.* This can be dangerous.

Engineers adjust an alarm's **sensitivity** to balance these two mistakes.

### Warnings for everyone
A good alarm warns in a way that the people who need it can notice:
- **Sound** for people who can hear it.
- **Flashing light** for people who are Deaf or hard of hearing, or in noisy places.
- **Vibration** (like a phone) for people who are asleep or can't see a light.

Many alarms use **two or more** of these together.

---

## 3. Real life: alarms that keep us safe

- **Smoke alarms** in homes save lives by waking people up if there's a fire. They should be tested regularly by pressing the test button.
- **Reversing beepers** on trucks and TLBs warn people behind them.
- **Fridge door alarms** beep if the door is left open too long.
- **Car seatbelt reminders** beep until you buckle up.
- **Flood and early-warning systems** use sensors in rivers to warn communities if water levels rise fast.
- **Accessible doorbells and alarms** flash lights or vibrate a wristband or pillow pad for people who are Deaf or hard of hearing.

> **Hawu! Fun Fact**
> Many smoke alarms "see" smoke with a tiny beam of light hidden inside a dark chamber. Normally the light shines straight past a sensor. When smoke gets in, the tiny smoke particles bounce some of the light onto the sensor, and the alarm goes off.

---

## 4. Kasi conversation

*Panel 1. A week later. Mr Dube's shop. Ayanda and Naledi are fitting a small cardboard model to the door frame. Mr Dube watches.*

**Mr Dube:** So what happens when the door opens?

**Naledi:** The switch notices. The controller decides. A soft beep, and a light flashes in your back room.

*Panel 2. Lwazi bursts through the door at full speed.*

**Lwazi:** TESTING! TESTING!

**Mr Dube:** Haibo, Lwazi, the door has hinges, not wings!

*Panel 3. In the back room, a small red light blinks on a shelf.*

**Mr Dube** *(peeking in)*: Yoh. I can see that even with my radio on.

*Panel 4. A real customer, Mam' Nomsa, walks in. The light blinks. Mr Dube comes straight out.*

**Mam' Nomsa:** Dube! You came so fast today.

**Mr Dube** *(winking at the crew)*: I have a new team. Very modern.

---

## 5. Let's try it: build a door alarm three ways

### Way 1: Cardboard model [Cardboard Model]
**What you need:** a shoebox (the "shop"), with a door cut in one side by an adult and folded so it opens and closes; card; foil; tape; a paper "light" and "speaker".

1. Make the door of your shoebox shop open and close on a fold.
2. Design a **switch** that notices when the door opens. Draw it on card and label it: where is the sensor? What touches what?
3. Add a cardboard **controller** box and two **outputs**: a paper "speaker" and a paper "light".
4. Write the program on the side of the box:
> **Repeat forever: If the door is open, then beep and flash. Else, stay quiet.**
5. Act it out with a partner: one opens the door, the other is the controller and holds up the BEEP and FLASH cards.

### Way 2: Simulation [Simulation]
In your club's block-coding tool, or with your robot kit's buttons:
1. Use a **button** (or a key on the keyboard) as the "door switch".
2. Write: **forever: if the button is pressed, then play a sound and show a picture (or flash a light); else, clear the screen.**
3. Test it. Then change the program so it only beeps **once** each time the door opens, not again and again. (Hint: you may need a **wait** block.)

### Way 3: Real circuit with a pressure mat [Real Robot] [Adult needed]

> [Adult needed] Adult present for the whole activity. AA batteries only. Check the circuit before the batteries go in.

**What you need:**
- A **2 × AA battery holder** with wires and 2 AA batteries
- A **3 V buzzer** (a small "active" buzzer that beeps by itself when powered)
- **1 LED** (red, yellow or green) and **1 resistor** of about 100 Ω
- Two pieces of thick card about 15 cm × 15 cm
- A piece of sponge or folded card about 1 cm thick, with a big hole cut in the middle
- Kitchen foil, tape

**Build the pressure mat (a switch):**
1. Cover the middle of each piece of card with a square of foil. Leave a strip of foil running to one edge as a "tail" to connect wires.
2. Put the sponge "spacer" on one card, with the hole over the foil. Put the other card on top, foil side down. The two foil squares should face each other through the hole, **without touching**.
3. Tape the edges together. Now when someone steps on the mat, the foil squares touch through the hole and close the circuit. When they step off, the spacer pushes them apart.

**Connect the circuit:**
4. With the batteries **out**, connect: battery **+** → buzzer **+** (the buzzer's longer leg or red wire) → buzzer **–** → one foil tail of the mat → other foil tail → battery **–**.
5. **Add the light:** connect the LED and resistor in a second path beside the buzzer, from battery + to the first foil tail. (Long leg of the LED towards +.) Ask your adult to check.
6. **Adult check:** make sure no bare wires or foil touch where they shouldn't.
7. Put the batteries in. Step on the mat. **Beep and flash!** Step off: quiet.
8. Put the mat inside a doorway (on the floor, flat, where nobody can trip on wires).

> **Starter (Tumi's version)**
> Play *Alarm Guard.* One person is the alarm, sitting with eyes closed beside a "door" (two chairs). Others try to tiptoe through. If the alarm hears someone, they shout "BEEP!" and point. Then try again with the alarm using a hand on the floor to feel footsteps instead of listening. Which works better?

---

## 6. Think about it

1. What's the difference between a false alarm and a missed alarm? Which is more dangerous for a smoke alarm? For a shop doorbell?
2. Why did Ayanda want a light as well as a sound?
3. In the simulation, why might you want the alarm to beep only once, instead of beeping the whole time the door is open?
4. Who in your community might need an alarm that flashes or vibrates?

---

## 7. Eish, something went wrong!

**Mistake 1: the alarm that never stopped.**
Lwazi's first pressure mat beeped all the time, even with nobody on it.

"It's a very nervous alarm," said Tumi.

**What went wrong?** The spacer was too thin. The foil squares were touching even when nobody stood on the mat. The switch was always closed.

**How he fixed it:** a thicker spacer with a slightly smaller hole. Now the foil only touches when someone presses down.

**Mistake 2: the alarm nobody noticed.**
Naledi's mat worked perfectly. But she put it under a rug in the back of the hall, and the buzzer was so quiet that nobody heard it over the noise of the club.

**What went wrong?** An alarm is only useful if the **right people notice it**, in the **right place**.

**How to fix it:** put the warning (buzzer and light) where the person who needs it will be, not next to the sensor. That's why Mr Dube's light was in the back room, not at the door.

**Another common mistake:** making the alarm so loud and so sensitive that it goes off for everything. People get annoyed and switch it off, and then it can't help at all.

---

## 8. Challenge accepted! [Level Up]

**An alarm for someone who can't hear it.**
Choose one situation:
- a doorbell for a Deaf family
- a baby monitor for a parent who is hard of hearing
- a smoke-alarm helper for someone who sleeps very deeply

1. Find out (by asking, reading or asking an adult) how people in this situation know when something happens.
2. Design an alarm that warns them **without sound**. Will you use a light? Vibration? Something else? Where will the warning be?
3. Draw your design, with labels: sensor, controller, output.
4. Write the program, using **if… then… else**.
5. Think about **false alarms** and **missed alarms**: which would be worse in your situation? How would you balance them?

---

## 9. Quick recap

- An **alarm** senses something, decides if it matters, and **warns** people.
- A **detector** is the sensing part: switches, smoke sensors, motion sensors, pressure mats.
- **False alarms** warn when nothing is wrong. **Missed alarms** stay quiet when something is wrong. Balance them with **sensitivity**.
- Put the warning **where the right person will notice it**.
- Use **sound, light and vibration** so everyone can be warned.

---

## 10. Check your understanding

**A. False alarm or missed alarm?**
1. A smoke alarm beeps because someone made toast.
2. A door alarm doesn't beep when a customer walks in.
3. A car alarm goes off because of a loud thunderstorm.

**B. True or false?**
4. A good alarm only uses sound.
5. Too many false alarms can make people ignore an alarm.
6. A pressure mat is a kind of switch.

**C. Think and explain.**
7. Why did the crew put Mr Dube's warning light in the back room instead of next to the door?

> **Teach it back**
> Find an alarm or detector at home (a smoke alarm, a car alarm, a phone alarm, a microwave beep). Explain what it senses, what it decides and how it warns. With an adult, check if your home has a smoke alarm and press its test button. Colour in your Chapter 22 stamp in your Inventor Passport.

---

## 11. New words, no stress

| Word | What it means |
|---|---|
| **alarm** | A machine that warns people when something happens. |
| **detector** | The part of an alarm that senses something. |
| **false alarm** | When an alarm warns but nothing is wrong. |
| **missed alarm** | When something is wrong but the alarm doesn't warn. |
| **sensitivity** | How easily a sensor or alarm reacts. |
| **switch** | A part that opens or closes a circuit. |
| **buzzer** | A small part that makes a beeping sound when electricity flows through it. |

Sesotho and isiXhosa words to be added by first-language reviewers.

---

## Ending

At the end of the month, Mr Dube put a handwritten sign in his shop window:

> **WE HEAR YOU. WE SEE YOU. COME IN.**

Underneath, in smaller letters, someone had added:
> *Alarm by Maluti View Robot Club.*

The crew stood outside, looking at it.

"Gogo's cart," said Naledi, counting on her fingers. "Bra Jabu's trolley. Mr Dube's door."

"None of them were really robots," said Lwazi.

"But all of them used what we learnt about robots," said Ayanda. "Sensing. Deciding. Acting. And listening to people first."

Mam' Zola came to stand beside them. "That's engineering. And next, we're going to talk about the biggest question of all."

"Bigger than robots?" asked Tumi.

"About robots," said Mam' Zola. "And something people keep calling AI."

Tumi frowned. "Hawu. Aren't they the same thing?"

Mam' Zola smiled. "Hold that question."

---

## Sharp sharp! Part 7 complete

You've finished **Part 7: Become a Robot Problem-Solver**. You can now:
- design for a real person by listening first, and separate needs, wants and constraints
- sort materials by their properties, and design technology that helps people instead of replacing them
- build alarms that sense, decide and warn, and balance false alarms and missed alarms
- make designs that work for everyone

Colour in your **Part 7 badge** in your Inventor Passport. You're officially a problem-solver for your community.

---

## Answer section (goes in the answer key at the back of the book)

1. False alarm.
2. Missed alarm.
3. False alarm.
4. False. Good alarms often use light and vibration too.
5. True.
6. True.
7. Mr Dube is in the back room when he needs the warning. A light by the door wouldn't help him there. (Any similar answer.)

**Pressure mat (for facilitators):** check that the spacer is thick enough that the foil doesn't touch when nobody stands on it. Use an *active* 3 V buzzer (it beeps by itself with DC power). Keep wires flat and taped down so no one trips. Use the LED with a resistor as in Chapter 8. Remove batteries after the activity.

**Simulation:** to beep once per door opening, learners can add "wait until the button is released" (or a short wait) after the beep.

---

## Illustration briefs

Use the character "Look" lines from the book bible word for word, plus: "flat vector children's book illustration, light paper texture, warm natural light, South African setting".

- **IMG 22.1 · Chapter opener.** Mr Dube in his spaza shop doorway explaining, with the back room door ajar behind him; Lwazi miming a loud siren; Ayanda thoughtful. Mr Dube wears a small hearing aid (shown naturally, not highlighted).
- **IMG 22.2 · Sense, decide, warn (diagram art).** Door switch → controller → three outputs: speaker (sound), lightbulb (light), phone with vibration lines.
- **IMG 22.3 · False vs missed alarm (diagram art).** Two panels: an alarm beeping at a cat (false alarm); a silent alarm while a person walks in (missed alarm).
- **IMG 22.4 · Hawu! smoke alarm inside.** A cut-away of a smoke alarm showing a dark chamber, a light beam passing a sensor; second view with smoke particles scattering light onto the sensor.
- **IMG 22.5 · Kasi conversation strip.** Four panels at Mr Dube's shop as described in section 4. Mam' Nomsa: older woman, shopping basket, cheerful. Small red light blinking in the back room.
- **IMG 22.6 · Pressure mat (diagram art).** Exploded view: bottom card with foil, sponge spacer with a hole, top card with foil; then the assembled mat with a foot pressing down and the foil touching; circuit to a buzzer and an LED with resistor and a 2 × AA holder.
- **IMG 22.7 · Eish! nervous alarm.** Lwazi's mat beeping with nobody on it; Tumi covering his ears and laughing. Inset: Naledi's quiet mat under a rug while the club is noisy.
- **IMG 22.8 · Ending.** Mr Dube's shop window with the handwritten sign; the crew outside looking proud; Mam' Zola walking up.
- **IMG 22.9 · Part 7 badge.** Round passport badge: a heart, a shopping cart wheel and a small alarm bell, with "PROBLEM-SOLVER" and "PART 7" lettering, Glacier Teal accent.

## Notes for review
- Fact-checked December 2026 (all confirmed): photoelectric smoke alarms use light scattering in a dark chamber (ionisation alarms work differently, hence "many smoke alarms"); flashing and vibrating alerting devices for Deaf and hard-of-hearing people (doorbells, pillow shakers); river-level early-warning sensors.
- Sources: https://webarchive.library.unt.edu/eot2008/20090508081916/http:/epa.gov/radiation/sources/smoke_photo.html
- Safety: pressure-mat circuit uses 2 × AA, an active 3 V buzzer, an LED with a resistor, flat taped wires; adult present. Smoke-alarm testing at home with an adult.
- Inclusion: Mr Dube's hearing aid is shown naturally; Deaf and hard-of-hearing users are designed for, not pitied. Use "Deaf" (capital D) for the Deaf community.
- New minor character: **Mam' Nomsa**, customer (one scene).
- Forward references: Part 8 (Chapter 23: robots and AI).
- Build level: all three (Cardboard Model, Simulation, Real Robot with Adult needed).
- Estimated class time: two 90-minute sessions.
