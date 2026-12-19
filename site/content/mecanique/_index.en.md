---
title: "Mechanics"
weight: 10
ref: "01"
---

The camera (lens + mirror) exposes **photo paper** directly, without film.
The paper comes off a **roll** and receives 4 shots. The cutter then **cuts it
into a 20 × 4.x cm strip before development**. The strip goes through the
chemistry carousel (**7 arms, 14 tanks of 2.25 L**), and the delivery unit
hands out the print.

<div class="grid feature">
  <a class="card" href="animations/"><img src="../../images/vignette-animations.jpg" alt=""><h2>▶ Animations</h2><p>See the machine move: full cycle, taking photos, cutter, arm opening, development.</p></a>
  <a class="card" href="eclates/"><img src="../../images/cutter-eclate.jpg" alt=""><h2>Exploded views</h2><p>Every part, with captions: housing, shutter, paper, cutter, carousel, arm, Y axis, delivery. Plus the full machine from all four sides.</p></a>
</div>

## Axes and drives

| Axis | Role | Motor | Homing | Key values |
|---|---|---|---|---|
| **ROT** | Tank carousel (**7 arms / 14 tanks** on the current machine) | Standard NEMA17 (salvaged from a Tevo Tarantula), mounted on `sptNemaRot`; 17-tooth pinion in direct mesh, no belt | H2010 opto (pin 6) | 17/105 teeth; 4940 steps/turn; 353/360 steps/position (even/odd) |
| **Y** | Carrier: lowers into the tank, agitates, lifts | NEMA17 72 Ncm **with brake** (StepperOnline **17BK05-07**), on `sptStepperY` at the top left of the column; open belt held by zip ties | Endstop (pin 3) + electromagnetic brake (pin 7) | 1555 steps full travel; 175 agitation steps |
| **PAPER** | Feeds paper from the roll (paper box), belt-synchronised with the feed down | NEMA17 65 Ncm (StepperOnline) | Paper opto (pin 18) | 20T/60T gearing (×3/2); 1797/3651/5361 steps (20.0 cm strip) |
| **SCISSOR** | Stepper-driven utility blade: cuts the strip before development | **NEMA17 65 Ncm / 2.1 A** (StepperOnline, 60 mm) | Endstop (pin 15) | 158-2GT belt 40T→20T (×2), shaft, then cart belt; 220 full steps = travel; MRES=8 |
| **SHUTTER** | Shutter (exposure time) | NEMA17 65 Ncm (StepperOnline) | Microswitch (pin 14) | 215 steps/turn |
| **EXIT** | Paper delivery after development — **Arduino UNO** | NEMA17 (UNO, STEP 8 / DIR 9) | — | DeliveryUnit firmware, started by Mega pin 2 |
| **SERVO** | Opens / closes the arms (pin 11) | Servo (MG996R) | EEPROM positions | idle/open/close ≈ 10…140 |

## Chemistry carousel

- **7 arms / 14 tanks of 2.25 L** (current machine; the V1.0 manual still
  describes 6/12). At each position the strip goes down into the tank, is
  agitated (175-step strokes), comes back up and drips, then the carousel
  turns by one position.
- **Tanks** bought from **Autofoto Barcelona**. The 3 tanks kept at 35 °C are
  heated by a **heating belt** (the best option, also from Autofoto
  Barcelona) or by aquarium heaters. Heating is not controlled by the
  firmware. No dryer.
- **Arms** (×7, all in the Fusion design since v292): each arm has 2 **stainless
  tubes Ø 6 mm** fitted into the single hub **rotArm (`sptArms_7`)**, after
  being cut to profile with the `tools/cutToolForRod` jig (standard
  trapezoid utility blade). A **cart** slides on these rods on 2 **LM6UU**
  bearings sandwiched in `sptLM6U_Upper/Lower`, and carries the
  curved arm `arm_short`; the **carrier** that holds the strip is bolted to
  its outer side. An end stop (`stopper_new`) closes the end of the tubes:
  with the cart against it, the carrier sits above the tank.
  Each tube is ≈ 98 mm long (measured in the design).
- **Opening / closing**: the MG996R servo drives a gear that moves the
  `cartWithGear` cart (`armOpener`); its finger pushes or pulls the arm's screw
  over ≈ 34 mm. When **open**, the arm receives the strip and dips into the
  tanks; when **closed** (empty), it stays in the centre of the carousel. See the
  [animation](animations/#opening-and-closing-the-arms).
- **Magnets**: each position is held by rectangular magnets, **1 mm thick**,
  embedded in the `sptArms_7` hub, in the arm cart (both faces) and in the arm
  tip (`stopper_new`).
- **Position sensor**: the arm tip carries `posPen_vertical`, which passes in
  front of the ROT opto placed **above the feed down**.
- **All hardware is stainless steel**: RA-4 chemistry is very corrosive, even
  to aluminium. The X/Y aluminium extrusion (500 mm) is varnished, and it is
  best to also give the **stepper motors a coat of spray varnish**: otherwise
  they rust quickly with RA-4.

![Exploded view of an arm](../../images/bras-eclate.jpg)

Key and other subassemblies: [Exploded views](eclates/).

- Bath order: see [Chemistry](../chimie/).
- Bath time: 25 s (tanks 1/3/…/13) / 20 s (tanks 2/4/…/14), 5 s drip —
  values stored in EEPROM.
- Bearings: **LM6UU** (2 per cart, 14 for the arms) and McMaster ball
  bearings **5972K91 ×3** — details in the [BOM](../bom/).

## Cutter drive

1. Motor with a **40T** pulley, closed **158-2GT** belt.
2. **20T** pulley on a Ø 8 mm intermediate shaft, carried by two 608 bearings
   in `frame2`. The motor mounting slots set the tension.
3. Second **20T** pulley on the same shaft, then a long belt pulling the blade
   cart to the opposite pulley, with a smooth tensioner.

![Exploded view of the cutter](../../images/cutter-eclate.jpg)

Key: [Exploded views](eclates/#cutter).

## Printed parts (current `3D/stl/` tree)

The files at the root of `3D/stl/` are **obsolete**; the subfolders are the
reference:

| Folder | Role |
|---|---|
| `spider/` | Carousel: arms, bearing holder, servo mount, openCloseMechanism/ (gear, rod, cartWithGear) |
| `camera/` (+`housing/`) | Camera housing, shutter, lens mount, endstop |
| `feedDown/` | Cutting mechanism: frames, blade holder, slider, bearing holders |
| `deliveryUnit/` | Paper delivery: structure, rails |
| `common/` | Gear rods, reinforced rollers, heater holder |
| `tests/`, `tools/` | Test parts and tooling |

## Bill of materials

- [BOM extracted from the Fusion design (91 unique components)](bom/) —
  McMaster parts already referenced in the design.
- **Printed** parts: see the folder table above; the « PulleyGT2NoTeeth »
  idlers (×5) are printed, the GT2 pulleys are **bought**
  (3764N107/N114/N118).

<div class="note">To be completed: shutter belt length, paper delivery belts, exact motor references.
Full bill of materials: <a href="../bom/">BOM</a>.</div>
