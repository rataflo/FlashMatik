---
title: "FlashMatik — Build documentation"
---

# FlashMatik

**Automatic analog photo booth.** The camera exposes **photo paper**
directly — no film. The paper comes off a **roll**, receives 4 shots, and is
**cut into a 20 × 4.x cm strip before development**. The strip then goes
through the chemistry carousel (7 arms, 14 tanks), and the delivery unit
hands out the print.

<div class="specs">
  <div class="spec"><span class="v">7</span><span class="l">arms</span></div>
  <div class="spec"><span class="v">14</span><span class="l">2.25 L tanks</span></div>
  <div class="spec"><span class="v">RA-4 / B&W</span><span class="l">paper chemistry</span></div>
  <div class="spec"><span class="v">20 × 4.x cm</span><span class="l">paper strip</span></div>
  <div class="spec"><span class="v">5 + 1</span><span class="l">steppers (Mega + UNO)</span></div>
</div>

> This site is the open-source **build file** of the FlashMatik:
> mechanics, electronics, software, chemistry, 3D models.

## See the machine

<div class="grid feature">
  <a class="card" href="mecanique/animations/"><img src="../images/vignette-animations.jpg" alt=""><h2>▶ Animations</h2><p>See the machine move: full cycle, taking photos, cutter, arm opening, development.</p></a>
  <a class="card" href="mecanique/eclates/"><img src="../images/cutter-eclate.jpg" alt=""><h2>Exploded views</h2><p>Every part, with captions: housing, shutter, paper, cutter, carousel, arm, Y axis, delivery. Plus the full machine from all four sides.</p></a>
</div>

## Sections

<div class="grid">
  <a class="card" href="mecanique/"><span class="no">01</span><h2>Mechanics</h2><p>ROT, Y, PAPER, SCISSOR and SHUTTER axes, paper delivery and arm servo; 7-arm / 14-tank carousel; BOM (Fusion 360).</p></a>
  <a class="card" href="electronique/"><span class="no">02</span><h2>Electronics</h2><p>MKS GEN_L V2.1 (Mega 2560) on 24 V, 5 TMC2226 drivers in UART mode, Arduino UNO delivery board, Raspberry Pi, pinout.</p></a>
  <a class="card" href="logiciel/"><span class="no">03</span><h2>Software</h2><p>C++ firmware for the Mega (axes, flashes, LCD) and the delivery UNO; Python on the Pi (payment, sequence, night camera).</p></a>
  <a class="card" href="chimie/"><span class="no">04</span><h2>Chemistry</h2><p>Reversal RA-4 (B&W developer, second exposure, colour developer, blix) or B&W with the Slavich recipe.</p></a>
  <a class="card" href="modeles/"><span class="no">05</span><h2>3D models</h2><p>Print-ready STL, STEP exported from Fusion 360 (v292, camera, delivery, H2010 mount).</p></a>
  <a class="card" href="bom/"><span class="no">06</span><h2>BOM</h2><p>Full bill of materials: 3D printing (K2 Plus, PETG), motors, GT2 belts, M3 screws + inserts, electronics, Godox flashes, chemistry.</p></a>
  <a class="card" href="documents/"><span class="no">07</span><h2>Documents</h2><p>Technical documents from the doc/ folder, by topic: manual, schematics, MKS and TMC2226 datasheets, Pi procedures, chemistry.</p></a>
</div>
