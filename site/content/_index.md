---
title: "FlashMatik — Documentation de fabrication"
---

# FlashMatik

**Cabine photo argentique automatique.** La caméra expose directement le
**papier photo** — pas de pellicule. Le papier arrive d'un **rouleau**, reçoit
4 poses, puis est **coupé en bande de 20 × 4,x cm avant le développement**.
La bande traverse ensuite le carrousel de chimie (7 bras, 14 bacs), et
l'unité de sortie livre le tirage.

<div class="specs">
  <div class="spec"><span class="v">7</span><span class="l">bras</span></div>
  <div class="spec"><span class="v">14</span><span class="l">bacs de 2,25 L</span></div>
  <div class="spec"><span class="v">RA-4 / N&B</span><span class="l">chimie papier</span></div>
  <div class="spec"><span class="v">20 × 4,x cm</span><span class="l">bande papier</span></div>
  <div class="spec"><span class="v">5 + 1</span><span class="l">steppers (Mega + UNO)</span></div>
</div>

> Ce site est le **dossier de fabrication** open source du FlashMatik :
> mécanique, électronique, logiciel, chimie, modèles 3D.

## Voir la machine

<div class="grid feature">
  <a class="card" href="mecanique/animations/"><img src="images/vignette-animations.jpg" alt=""><h2>▶ Animations</h2><p>Voir la machine bouger : cycle complet, prise de vue, cutter, ouverture des bras, développement.</p></a>
  <a class="card" href="mecanique/eclates/"><img src="images/cutter-eclate.jpg" alt=""><h2>Vues éclatées</h2><p>Toutes les pièces, avec légendes : boîtier, obturateur, papier, cutter, carrousel, bras, axe Y, sortie. Et la machine complète des quatre côtés.</p></a>
</div>

## Sections

<div class="grid">
  <a class="card" href="mecanique/"><span class="no">01</span><h2>Mécanique</h2><p>Axes ROT, Y, PAPER, SCISSOR, SHUTTER, sortie papier et servo des bras ; carrousel 7 bras / 14 bacs ; BOM (Fusion 360).</p></a>
  <a class="card" href="electronique/"><span class="no">02</span><h2>Électronique</h2><p>MKS GEN_L V2.1 (Mega 2560) en 24 V, 5 drivers TMC2226 en UART, Arduino UNO de sortie, Raspberry Pi, pinout.</p></a>
  <a class="card" href="logiciel/"><span class="no">03</span><h2>Logiciel</h2><p>Firmware C++ de la Mega (axes, flashs, LCD) et de l'UNO de sortie ; Python sur le Pi (paiement, séquence, caméra de nuit).</p></a>
  <a class="card" href="chimie/"><span class="no">04</span><h2>Chimie</h2><p>RA-4 par inversion (révélateur N&B, 2e exposition, révélateur couleur, blix) ou N&B selon la recette Slavich.</p></a>
  <a class="card" href="modeles/"><span class="no">05</span><h2>Modèles 3D</h2><p>STL d'impression, STEP exportés depuis Fusion 360 (v292, caméra, sortie, support H2010).</p></a>
  <a class="card" href="bom/"><span class="no">06</span><h2>BOM</h2><p>Nomenclature complète : impression 3D (K2 Plus, PETG), moteurs, courroies GT2, visserie M3 + inserts, électronique, flashs Godox, chimie.</p></a>
  <a class="card" href="documents/"><span class="no">07</span><h2>Documents</h2><p>Documentation technique du dossier doc/ classée par thème : manuel, schémas, datasheets MKS et TMC2226, procédures Pi, chimie.</p></a>
</div>
