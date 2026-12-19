---
title: "BOM — nomenclature du projet"
weight: 55
ref: "06"
---

Nomenclature de tout ce qu'il faut pour construire un FlashMatik : pièces
imprimées, moteurs, transmission, visserie, électronique, éclairage et
consommables. Le statut **✔** signifie que l'élément est confirmé par le
concepteur ou par le code. **≈** signifie estimé ou probable, à vérifier
avant de commander. **?** signifie inconnu.

Annexes : [BOM extraite de Fusion « SelfimatikV2 v286 »](../mecanique/bom/)
et [BOM du module caméra](../mecanique/bom-camera/).

## 1. Impression 3D

| Réglage | Valeur |
|---|---|
| Imprimante | **Creality K2 Plus** (volume 350 × 350 × 350 mm), nécessaire pour les grandes pièces |
| Matière | **PETG noir** pour toutes les pièces : opaque à la lumière, résistant aux produits chimiques, recyclable |
| Profil | Mode **« Strength »** de Creality Print |
| Couche / buse | **0,2 mm**, buse **0,4 mm** |

Pièces qui ne tiennent pas sur un plateau de 256 mm :

| Pièce | Dimensions (mm) |
|---|---|
| `camera/housing/lidFix3` | 325 × 60 × 15 |
| `spider/tankDisc` | 276 × 281 × 30 |
| `deliveryUnit/structureExit` | 277 × 193 × 175 |
| `deliveryUnit/exit_bottom_autophotoNYC` | 55 × 138 × 275 |
| `feedDown/frame2` | 66 × 255 × 135 |

### Pièces à imprimer (sous-dossiers de `3D/stl/`)

Quantité 1 sauf mention contraire. Les fichiers à la racine de `3D/stl/`
sont obsolètes, et `tests/` ne contient que des essais. `tools/` contient
l'outillage de montage.

| Sous-ensemble | Pièces |
|---|---|
| **Carrousel** `spider/` | `tankDisc`, `sptArms_7` (moyeu à 7 bras), `sptStructSpider`, `fix_bearing_sptArm`, `spacerForTankDisc`, `carriageSlider`, `sptNemaRot`, `sptStepperY`, `sptMSwitchSpider`, `sptH2010`, `stopper_new`, `riser`, `bulbcase`, `posPen_vertical` |
| **Moyeu des bras** `spider/` | **rotArm = `sptArms_7`**, pièce **unique** : les 14 tubes inox (2 par bras) s'y enchâssent, et tout le reste du bras vient dessus. ✔ |
| **Bras ×7** `spider/` | Par bras : 2 tubes inox enchâssés dans `sptArms_7`, 1 cart qui glisse sur ces barres = `sptLM6U_Upper_tight_1mm` + `sptLM6U_Lower_tight_1mm` (2 LM6UU pris en sandwich), 1 `carrier` qui porte la bande = `carrier_Min1mm_gap1mm`, vissé à l'extérieur du bras courbe `arm_short`, 1 butée `stopper_new` au bout des tubes avec son `posPen_vertical`. Les 7 bras sont dans le design Fusion (v292) : il faut tout imprimer **×7**. ✔ |
| **Ouverture des bras** `spider/openCloseMechanism/` | `cartWithGear`, `gear`, `sptRod`, `sptServo`. Le servo entraîne un engrenage qui actionne un bras d'ouverture (`armOpener`) : il ouvre et ferme chaque bras quand celui-ci passe devant. |
| **Outillage** `tools/` | `cutToolForRod` : gabarit pour couper chaque tube inox au profil d'enchâssement dans `sptArms_7`. Il utilise une **lame de cutter standard trapézoïdale**. ✔ |
| **Caméra** `camera/` | `upFront`, `downFront`, `backUp`, `backDown`, `plaqueObturateur`, `bagueObturateur`, `obturator`, `sptBearingShutter`, `endstopShutter`, `sptZZ6008`, `sptMirror`, `sptObjectif1`, `paperBoxSpt`, `structPaperFeeder`, `trappePaperFeeder`, `knobPaper` |
| **Boîtier caméra** `camera/housing/` | `lidFix1`, `lidFix2`, `lidFix3`, `contreCadre`, `paperDoor` |
| **Coupe** `feedDown/` | `frame1`, `frame2`, `capot1_Frame`, `capot3_Frame`, `backDown`, `downFront`, `porteLame`, `sliderLame`, `sptBearing1`, `sptBearing2` |
| **Sortie papier** `deliveryUnit/` | `structureExit`, `basStructureExit`, `caleStructure`, `exit_bottom_autophotoNYC`, `railExit1`, `railExit2`, `railExit3` |
| **Commun** `common/` | `gearRod8mm`, `rollerSptSmallReinforced`, `rollerSptWideReinforced`, `sptHeater` (×3 ≈, un par bac chauffé) |
| **Bacs** | Non imprimés : achetés chez **Autofoto Barcelona** (voir section 7) ✔ |

## 2. Moteurs

| Axe | Moteur | Qté | Statut |
|---|---|---:|---|
| SHUTTER, PAPER, SCISSOR (cutter) | NEMA17 « grand modèle » StepperOnline **17HS24-2104S** : 65 Ncm, 2,1 A, 42 × 42 × 60 mm | 3 | ✔ modèle (le plus gros NEMA17 StepperOnline), ≈ référence |
| Y (chariot) | NEMA17 **avec frein** : StepperOnline [**17BK05-07**](https://www.omc-stepperonline.com/p-series-nema-17-stepper-motor-72ncm-101-98oz-in-with-electromagnetic-brake-17bk05-07) (0,72 Nm, 2,0 A, frein 24 V 0,5 Nm) ; 42,2 × 42,2 × 60,1 mm + 32 mm de frein, axe Ø 5 × 24 mm ([plan](https://www.oyostepper.com/images/upload/File/17BK05-07.pdf)) | 1 | ✔ référence |
| ROT (carrousel) | NEMA17 standard récupéré sur une Tevo Tarantula : **17HD40005-22B** (Busheng, 40 mm) d'après la communauté | 1 | ≈ référence (lire l'étiquette du moteur) |
| EXIT (UNO) | NEMA17 + driver piloté par STEP 8 / DIR 9 / EN 7 / M0-M1 | 1 | **?** références |
| Bras | Servo **MG996R** | 1 | ✔ |

**Protéger les moteurs** : passer une couche de **vernis en bombe** sur
les moteurs pas à pas, sinon ils rouillent vite avec la chimie RA-4.

Les TMC2226 sont limités à **1,77 A RMS** : les moteurs de 2,1 A tournent
donc un peu sous leur courant nominal. Le frein de l'axe Y est commandé par
la pin 7. Sur la MKS GEN_L, c'est a priori la sortie MOSFET **HE1** en 24 V
(≈, à vérifier).

## 3. Transmission et guidage

| Élément | Détail | Statut |
|---|---|---|
| Courroies | **GT2 6 mm** | ✔ |
| Courroie axe Y | Courroie **ouverte**, tenue par des colliers plastiques sur le chariot. Boucle ≈ 980 mm (calculée) : prévoir un peu plus de 1 m | ✔, ≈ longueur |
| Cutter, moteur → arbre | Boucle fermée **158-2GT** (158 mm), 40T → 20T | ✔ (marquage de la courroie) |
| Cutter, arbre → chariot porte-lame | Longue courroie 20T → 20T, ≈ 426 mm (calculée) | ≈ longueur |
| PAPER | Boucle fermée 20T → 60T, ≈ 200 mm (calculée) | ≈ longueur |
| Obturateur | Boucle fermée | longueur **?** |
| Rotation du carrousel | **Pas de courroie** : pignon **17 dents** (alésage 5 mm) sur le moteur, en prise directe sur la couronne de 105 dents de `sptArms_7` | ✔ 17 dents, module **?** |
| Poulies GT2 achetées | 20T alésage 8 mm (McMaster 3764N107) ×3 pour le cutter ; 40T (3764N114) ×1 pour le moteur du cutter ; 60T (3764N118) ×1 pour le papier ; 20T alésage 5 mm ×2 pour les moteurs Y et PAPER. Obturateur non compté | ≈ (d'après le design) |
| Poulies lisses | `PulleyGT2NoTeeth` ×5, imprimées | ✔ |
| Douilles à billes | **LM6UU** : 2 par cart × 7 bras = **14**, plus celles du chariot Y / du rail (≈ 8 dans le design) | ✔ 14 pour les bras, total ≈ |
| Roulements | McMaster 5972K91 ×3 ; **608** (8 × 22 × 7) ×2 pour l'arbre du cutter ; roulement **6008 ZZ** de l'obturateur (`sptZZ6008`) | ≈ |
| Aimants des bras | Rectangulaires, **1 mm d'épaisseur**. 4 logements par bras dans le design (moyeu, chariot ×2, bout du bras) = **28**. Logement ≈ 21 × 11,5 mm, donc sans doute des aimants de 20 × 10 × 1 mm | ✔ épaisseur, ≈ format et quantité |
| Barres des bras | **Inox Ø 6 mm**, 2 par bras = **14 barres** de ≈ **98 mm** (longueur mesurée dans le design v292, soit ≈ 1,4 m de tube plus les coupes), enchâssées dans `sptArms_7` après découpe au profil avec `cutToolForRod` | ✔ qté, ≈ longueur |
| Autres tiges Ø 6 mm | 2 × 173 mm (coupe) ; 2 barres de ≈ 317 mm pour l'ouvreur (`armOpener`), Ø 6 mm à confirmer. Mesurées dans le design. **En inox** | ≈ |
| Tige Ø 8 mm | `gearRod8mm` | longueur **?** |
| Arbre intermédiaire du cutter | Ø 8 mm, ≈ 63 mm (mesuré dans le design) | ≈ |
| Profilé alu de l'axe X/Y | **500 mm**, **recouvert d'un vernis** pour le protéger de la chimie (McMaster 5537T911 dans le design) | ✔ longueur, section ? |
| Lame de la cisaille | Lame de cutter McMaster 38755A32 | ✔ (design) |
| Lame de l'outil `cutToolForRod` | Lame de cutter standard trapézoïdale | ✔ |

## 4. Visserie (non modélisée)

<div class="note"><strong>Toute la visserie doit être en inox</strong> (A2, ou
mieux A4) : vis, écrous, rondelles, tiges et barres. La chimie RA-4 est très
corrosive, y compris pour l'aluminium. À vérifier pour les inserts à chaud,
généralement en laiton : il existe des modèles en inox.</div>

Règle de conception : **vis M3 à tête cylindrique six pans creux** dans des
trous de **Ø 3,2 mm**, vissées dans des **inserts M3 à chaud** placés dans des
trous de **Ø 4,2 mm**. Les supports des grosses pièces sur la structure sont
probablement en **M5** (trous de Ø 5,2 mm, à confirmer).

Les trous ont été comptés automatiquement dans les STL des sous-dossiers,
avec les quantités ci-dessus. Le comptage en rate une partie : ce sont des
**minimums**.

| Article | Trous comptés | Longueurs relevées | À acheter (avec marge) |
|---|---:|---|---|
| Vis M3 six pans creux (ISO 4762) **inox** | ≥ 79 trous Ø 3,2–3,4 | Épaisseurs surtout 3–5 mm, quelques-unes 9–22 mm | Assortiment M3 de 6 à 30 mm, **≈ 150 vis** |
| Inserts M3 à chaud (trou Ø 4,0–4,2) | ≥ 48 | Profondeurs de 5 à 21 mm | **≈ 100 inserts** (type M3 × 5 × Ø 4) |
| Vis M5 **inox** + écrous / écrous en T | ≥ 21 trous Ø 5,2 | 5–15 mm | ≈ 30, longueurs **?** |
| Vis M3 directement dans le plastique (trous Ø 3,0) | ≥ 15 | 4–10 mm | Fixations des moteurs NEMA17 (M3 × 8–10) comprises |

Le design Fusion contient aussi quelques vis McMaster déjà modélisées
(91290A194 ×6, 91290A119 ×4, 91290A171, 91310A124), des rondelles
(93475A210 ×4, 98689A116) et des écrous Nylstop 97260A102 ×2.

## 5. Électronique

| Élément | Qté | Statut |
|---|---:|---|
| Carte **MKS GEN_L V2.1** (Mega 2560 intégré) | 1 | ✔ |
| Drivers **TMC2226** en mode UART (1 jumper UART par driver, jumper « Drive IC Power 5V ») | 5 | ✔ |
| **Arduino UNO** (exit board) + driver pas à pas | 1 | ✔ UNO, driver **?** |
| **Raspberry Pi** | 1 | modèle **?** |
| Écran **LCD 20×4 + encodeur**. Brochage identique au RepRapDiscount Smart Controller (EXP1/EXP2) | 1 | ≈ |
| Capteurs optiques **H2010** (ROT, papier) | 2 | ✔ |
| Micro-switchs : McMaster 7779K22 (chariot), 7779K42 (obturateur), 7658K11 (cisaille) | 3 | ≈ (design) |
| Bouton start | 1 | ✔ |
| Bande **NeoPixel** de 6 LED (pré-éclairage RGB) | 1 | ✔ |
| Matrice LED **MAX7219** (bibliothèque LedControl) | 1 | ≈ |
| Isolateur USB optique entre le Pi et la MKS | 1 | référence **?** |
| Petit circuit à transistor pour déclencher les flashs | 1 | schéma **?** |
| Alimentation **24 V DC** (MKS, moteurs, frein, exit board) | 1 | ✔ (puissance ?) |
| Alimentation **12 V + 5 V DC** | 1 | ✔ (référence ?) |
| Convertisseur 110 V → 110 / 220 V | 1 | ✔ (référence ?) |
| Paiement : lecteur cashless **MDB** ; monnayeur à impulsions (optionnel) | 1 | modèle **?** |
| Caméra de nuit du développement (Pi, picamera2) | 1 | modèle **?** |

## 6. Prise de vue et éclairage

| Élément | Qté | Statut |
|---|---:|---|
| **Flashs du haut** : 2 × **800 Ws** chez le concepteur ; **2 × 400 Ws suffisent**. Matériel **Godox** | 2 | ✔ (modèle exact ?) |
| **Flash du bas** : **Godox MS200** (200 Ws), **optionnel**, mais il donne de plus jolies photos | 1 | ✔ |
| Objectif (`sptObjectif1`) et miroir (`sptMirror`) | 1 + 1 | références **?** |
| Lampe G4 pour la 2e exposition RA-4 (`sptG4Bulb`, pin 8) | 1 | puissance et couleur **?** |

## 7. Chimie et consommables

| Élément | Détail | Statut |
|---|---|---|
| Bacs | 14 × **2,25 L** (≈ 31,5 L de chimie), achetés chez **Autofoto Barcelona** | ✔ (référence ?) |
| Chauffage (35 °C, 3 bacs) | **Ceinture chauffante** Autofoto Barcelona (recommandée) **ou** résistances d'aquarium | ✔ (référence ?) |
| Révélateur N&B | Type **Ilford PQ** ou **Multigrade** | ✔ |
| Couleur | Révélateur RA-4 + blix (procédé par inversion, voir [Chimie](../chimie/)) | produits **?** |
| N&B | Recette **Slavich** | détails **?** |
| Papier | Rouleau, coupé en bandes de **20 × 4,x cm** | référence et largeur exacte **?** |

<div class="note">Inspiration et réalisations : Instagram
<a href="https://www.instagram.com/no_filter_booth/">@no_filter_booth</a>,
<a href="https://www.instagram.com/_minute.papillons_/">@_minute.papillons_</a>,
site <a href="https://minutepapillons.org">minutepapillons.org</a>.</div>
