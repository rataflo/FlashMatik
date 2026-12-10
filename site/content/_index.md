---
title: "FlashMatik — Documentation de fabrication"
---

# FlashMatik

**Cabine photo argentique automatique.** La caméra expose le **papier photo**
(rouleau continu) — pas de pellicule — le circuit chimique développe l'image
**sur place**, la caméra découpe, et la trémie livre le tirage.

<div class="specs">
  <div class="spec"><span class="v">7</span><span class="l">bras S</span></div>
  <div class="spec"><span class="v">14</span><span class="l">bacs</span></div>
  <div class="spec"><span class="v">N&B / RA4</span><span class="l">chimie papier</span></div>
  <div class="spec"><span class="v">35 mm</span><span class="l">caméra contact</span></div>
  <div class="spec"><span class="v">230+</span><span class="l">STL / STEP</span></div>
</div>

> Ce site est le **dossier de fabrication** open source du FlashMatik :
> mécanique, électronique, logiciel, chimie, modèles 3D — et les questions
> posées au concepteur pour combler les points qui manquent encore.

## Sections

<div class="grid">
  <a class="card" href="mecanique/"><span class="no">01</span><h2>Mécanique</h2><p>Structure, 15 moteurs, transmission courroies GT2, circuit chimique 7 bras S / 14 bacs, BOM complète (Fusion 360).</p></a>
  <a class="card" href="electronique/"><span class="no">02</span><h2>Électronique</h2><p>Arduino Mega 2560, 12 canaux DRV8825, afficheurs I2C, pinout complet et câblage.</p></a>
  <a class="card" href="logiciel/"><span class="no">03</span><h2>Logiciel</h2><p>Firmware C++ (caméra, trémie), Python (Raspberry Pi, caméra, éclairage), variables partagées, séquence d'une photo.</p></a>
  <a class="card" href="chimie/"><span class="no">04</span><h2>Chimie</h2><p>Développement **papier** : révélateur noir et blanc (recette slavich) ou RA4 couleur, arrêt, fixateur, bacs chauffés.</p></a>
  <a class="card" href="modeles/"><span class="no">05</span><h2>Modèles 3D</h2><p>STL d'impression, STEP complets exportés depuis Fusion 360 (v286, caméra, sortie, sproc).</p></a>
  <a class="card" href="questions/"><span class="no">06</span><h2>Questions</h2><p>Questionnaire interactif : 14 questions pour finaliser la documentation, réponses sauvegardées.</p></a>
</div>
