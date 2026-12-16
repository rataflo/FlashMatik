---
title: "Chemistry — RA-4 and B&W"
weight: 40
ref: "04"
---

## Principle: paper, not film

The FlashMatik uses **no film**: the camera (lens + mirror) exposes **photo
paper** directly. The paper comes off a **roll**, receives 4 shots, and is
**cut into a 20 × 4.x cm strip before development**. The strip is taken by
an arm's carrier and moves from tank to tank in the carousel.

## The circuit: 7 arms, 14 tanks of 2.25 L

- **14 tanks of 2.25 L** (≈ 31.5 L of chemistry in total), arranged on the
  ROT carousel.
- **7 arms**: each arm moves forward one position per rotation. A strip
  enters at tank 1 and leaves at tank 14.
- At each position, the Y carriage **lowers** the strip into the tank,
  **agitates** it with 175-step strokes for the whole bath time, **lifts**
  it, then lets it **drip** for 5 s.
- Default bath time: **25 s** (tanks 1/3/5/…/13) and **20 s**
  (tanks 2/4/…/14). These values are stored in EEPROM and set from the LCD
  menu.
- The tanks come from **Autofoto Barcelona**.
- The 3 tanks kept at 35 °C are heated by a **heating belt** (the best
  option, also from Autofoto Barcelona) or by aquarium heaters. This heating
  is not controlled by the firmware.

## Colour: reversal RA-4

This is the tank assignment coded in the firmware (`dev.cpp`):

| Tanks | Bath |
|---|---|
| 1–2 | **Black-and-white** developer (Ilford PQ or Multigrade type) |
| 3–5 | Water |
| 6 | Water + **second exposure** (light, Mega pin 8) |
| 7–8 | RA-4 colour developer |
| 9 | Water |
| 10–11 | Blix |
| 12–14 | Water, then delivery at tank 14 |

## Black and white: Slavich recipe

The booth can also run in **black and white** with the **Slavich** recipe,
on the same 14 tanks. The B&W developer is still an Ilford PQ or Multigrade
type.

<div class="note">To be completed: tank assignment, dilutions and
temperatures for the Slavich recipe, and the list of the 3 heated
tanks.</div>
