---
title: "Vues de la machine"
weight: 10
---

Vues tirées du modèle Fusion 360 (SelfimatikV2 v292, camera v197). Dans les
vues éclatées, les pièces sont écartées pour montrer le montage ; les couleurs servent seulement à les
distinguer. Les noms `en code` sont ceux des pièces dans Fusion 360.

## La machine en mouvement

Un cycle simplifié, tiré du modèle et des courses du firmware : course de
311 mm, agitation de 35 mm, rotation d'un bac (25,7°). Les vitesses ne sont pas
réelles. L'ouverture des bras et l'attente entre les bains ne sont pas montrées.
Les bacs et la sortie sont transparents pour laisser voir les bandes.

![Machine en mouvement](../../images/mouvements-fr.gif)

## Machine complète

<div class="vues">

![Avant, côté gauche](../../images/machine-avant-gauche.jpg)

![Avant, côté droit](../../images/machine-avant-droite.jpg)

![Arrière, côté gauche](../../images/machine-arriere-gauche.jpg)

![Arrière, côté droit](../../images/machine-arriere-droite.jpg)

</div>

Avant, côté gauche · Avant, côté droit · Arrière, côté gauche · Arrière, côté droit.

| N° | Pièce |
|---:|---|
| 1 | Boîtier |
| 2 | Magasin du rouleau de papier (`paperBox`) |
| 3 | Obturateur |
| 4 | Avance du papier et cutter |
| 5 | Ouvreur des bras |
| 6 | Colonne Y et carrousel à 7 bras |
| 7 | Sortie papier |
| 8 | 14 bacs de 2,25 L |

## Boîtier

![Boîtier](../../images/boitier-eclate.jpg)

| N° | Pièce |
|---:|---|
| 1 | Magasin du rouleau `paperBox` |
| 2 | Panneau haut |
| 3 | Panneau bas |
| 4 | Panneau avant |
| 5 | Contre-cadre |
| 6 | Panneau arrière |
| 7 | Panneau gauche |
| 8 | Panneau droit |
| 9 | Cloison |
| 10 | Fixations du couvercle `lidFix1` à `3` |
| 11 | Support d'objectif `sptObjectif1` |
| 12 | Miroir et son support |

## Obturateur

![Obturateur](../../images/obturateur-eclate.jpg)

| N° | Pièce |
|---:|---|
| 1 | `plaqueObturateur` |
| 2 | Disque `obturator` |
| 3 | `bagueObturateur` |
| 4 | Écrou et rondelle |
| 5 | Roulement 5972K91 |
| 6 | Axe Ø 8 mm |
| 7 | `sptBearingShutter` |
| 8 | Roulement 5972K91 |
| 9 | `endstopShutter` |
| 10 | Poulie GT2 de l'axe |
| 11 | Courroie GT2 |
| 12 | Poulie 40T du moteur |
| 13 | Moteur NEMA17 |
| 14 | Microswitch de fin de course |

## Avance du papier

![Avance du papier](../../images/avance-papier-eclate.jpg)

| N° | Pièce |
|---:|---|
| 1 | Moteur NEMA17 |
| 2 | Poulie 20T |
| 3 | Courroie GT2 ≈ 200 mm |
| 4 | Poulie 60T |
| 5 | Roulement 5972K91 |
| 6 | `sptZZ6008` |
| 7 | Axes Ø 8 mm |
| 8 | `structPaperFeeder` |
| 9 | Rouleaux et engrenage `gearRod8mm` |
| 10 | `trappePaperFeeder` |
| 11 | Molette `knobPaper` |

## Descente du papier

![Descente du papier](../../images/descente-papier-eclate.jpg)

| N° | Pièce |
|---:|---|
| 1 | `backUp` |
| 2 | `upFront` |
| 3 | `backDown` |
| 4 | `downFront` |
| 5 | Axes Ø 8 mm |
| 6 | Rouleaux |
| 7 | Supports de roulement `sptBearing1` et `2` |
| 8 | Courroie GT2, synchronisée avec l'avance |
| 9 | Poulie GT2 |

## Cutter

Le moteur entraîne l'arbre intermédiaire (7) par la courroie courte (4) ; l'arbre tire le chariot porte-lame par la courroie longue (10).

![Cutter](../../images/cutter-eclate.jpg)

| N° | Pièce |
|---:|---|
| 1 | Moteur NEMA17 |
| 2 | `frame2` |
| 3 | Poulie 40T |
| 4 | Courroie 158-2GT |
| 5 | Poulie 20T |
| 6 | Roulement 608 |
| 7 | Arbre Ø 8 mm, ≈ 63 mm |
| 8 | Poulie 20T |
| 9 | Roulement 608 |
| 10 | Courroie du chariot, ≈ 426 mm |
| 11 | Galet tendeur lisse |
| 12 | Poulie 20T de renvoi |
| 13 | Axe Ø 8 mm |
| 14 | Barres Ø 6 × 173 mm |
| 15 | 2 LM6UU |
| 16 | `sliderLame` |
| 17 | Lame de cutter |
| 18 | `porteLame` |

## Carrousel

![Carrousel](../../images/carrousel.jpg)

| N° | Pièce |
|---:|---|
| 1 | 14 bacs |
| 2 | 7 bras avec leur carrier |
| 3 | Moyeu `sptArms_7` |
| 4 | Moteur de rotation |
| 5 | `sptNemaRot` |
| 6 | Moteur Y avec frein 17BK05-07 |
| 7 | `sptStepperY` |
| 8 | Profilé alu 500 mm |

## Bras (×7)

Les deux demi-chariots serrent les LM6UU et le haut du bras. Le carrier se visse à l'extérieur du bras.

![Bras (×7)](../../images/bras-eclate.jpg)

| N° | Pièce |
|---:|---|
| 1 | Moyeu `sptArms_7` |
| 2 | 2 tubes inox Ø 6 mm, ≈ 98 mm |
| 3 | `sptLM6U_Upper_tight_1mm` |
| 4 | 2 LM6UU |
| 5 | `sptLM6U_Lower_tight_1mm` |
| 6 | Vis M3 inox |
| 7 | `arm_short` |
| 8 | `carrier_Min1mm_gap1mm` |
| 9 | `stopper_new` |
| 10 | `posPen_vertical` |

## Rotation du carrousel

Pas de courroie : le pignon (3) engrène directement sur la couronne du moyeu (4).

![Rotation du carrousel](../../images/rotation-eclate.jpg)

| N° | Pièce |
|---:|---|
| 1 | Moteur NEMA17 |
| 2 | `sptNemaRot` |
| 3 | Pignon 17 dents |
| 4 | Moyeu `sptArms_7`, couronne 105 dents |
| 5 | Roulement 6814-2RS |
| 6 | `carriageSlider` |
| 7 | Galets de guidage sur le profilé |

## Axe Y

La courroie ouverte est refermée sur le chariot par des colliers (non représentés).

![Axe Y](../../images/axe-y-eclate.jpg)

| N° | Pièce |
|---:|---|
| 1 | Moteur avec frein 17BK05-07 |
| 2 | `sptStepperY` |
| 3 | Poulie GT2 |
| 4 | Courroie GT2, boucle ≈ 980 mm |
| 5 | Profilé alu 500 mm |
| 6 | Galet bas `PulleyGT2NoTeeth` |
| 7 | `sptStructSpider` |

## Moteur Y avec frein (17BK05-07)

StepperOnline **17BK05-07** : 42,2 × 42,2 × 60,1 mm + 32 mm de frein, 72 Ncm, 2,0 A, frein 24 V 0,5 Nm. [Plan](https://www.oyostepper.com/images/upload/File/17BK05-07.pdf).

![Moteur Y avec frein (17BK05-07)](../../images/moteur-y-17bk05-07.jpg)

## Ouvreur des bras

![Ouvreur des bras](../../images/ouvreur-eclate.jpg)

| N° | Pièce |
|---:|---|
| 1 | `sptServo` |
| 2 | Servo MG996R |
| 3 | Palonnier du servo |
| 4 | `gear` |
| 5 | `cartWithGear` |
| 6 | 4 LM6UU |
| 7 | 2 barres ≈ 317 mm |
| 8 | `sptRod` |

## Sortie papier

Les rouleaux et les courroies de la sortie restent à repositionner dans le modèle : ils ne sont pas montrés.

![Sortie papier](../../images/sortie-papier.jpg)

| N° | Pièce |
|---:|---|
| 1 | `structureExit` |
| 2 | `exit_bottom_autophotoNYC` |
| 3 | `railExit3` |
