---
title: "Mécanique"
weight: 10
ref: "01"
---

La caméra (objectif + miroir) expose directement le **papier photo**, sans
pellicule. Le papier vient d'un **rouleau**, reçoit 4 poses, puis le cutter le
**coupe en bande de 20 × 4,x cm avant le développement**. La bande traverse le
carrousel de chimie (**7 bras, 14 bacs de 2,25 L**), et l'unité de sortie livre
le tirage.

## Axes et entraînements

| Axe | Rôle | Moteur | Recadrage (home) | Valeurs clés |
|---|---|---|---|---|
| **ROT** | Carrousel de cuves (**7 bras / 14 cuves** machine actuelle) | NEMA17 standard (récupéré sur une Tevo Tarantula) | Opto H2010 (pin 6) | 4940 pas/tour ; 353/360 pas/position (pair/impair) |
| **Y** | Carrier : descente sous bac, agitation, remontage | NEMA17 65 Ncm **avec frein** (StepperOnline) ; courroie ouverte tenue par des colliers | Butée (pin 3) + frein électromécanique (pin 7) | 1555 pas pleine course ; 175 pas d'agitation |
| **PAPER** | Avance du papier depuis le rouleau (boîte papier), synchronisée par courroie avec le feed down | NEMA17 65 Ncm (StepperOnline) | Opto papier (pin 18) | Train 20T/60T (×3/2) ; 1797/3651/5361 pas (bande 20,0 cm) |
| **SCISSOR** | Lame de cutter actionnée par stepper : coupe la bande avant le développement | **NEMA17 65 Ncm / 2,1 A** (StepperOnline, 60 mm) | Butée (pin 15) | Courroie 40T→20T (×2) ; 220 pas complets = course ; MRES=8 |
| **SHUTTER** | Obturateur (temps d'exposition) | NEMA17 65 Ncm (StepperOnline) | Microswitch (pin 14) | 215 pas/tour |
| **EXIT** | Sortie papier en fin de développement — **Arduino UNO** | NEMA17 (UNO, STEP 8 / DIR 9) | — | Firmware DeliveryUnit, départ par la pin 2 de la Mega |
| **SERVO** | Ouverture / fermeture des bras (pin 11) | Servo (MG996R) | Positions EEPROM | idle/open/close ≈ 10…140 |

## Carrousel de chimie

- **7 bras / 14 bacs de 2,25 L** (machine actuelle ; le manuel V1.0 décrit
  encore 6/12). À chaque position, la bande descend dans le bac, est agitée
  (allers-retours de 175 pas), remonte et s'égoutte, puis le carrousel tourne
  d'une position.
- **Bacs** achetés chez **Autofoto Barcelona** ; les 3 bacs chauffés à 35 °C le sont par une **ceinture chauffante** (la meilleure solution, achetée chez Autofoto Barcelona) ou par des résistances d'aquarium. Le chauffage n'est pas piloté
  par le firmware. Pas de séchoir.
- **Bras** (×7, un seul modélisé dans Fusion) : chaque bras a 2 **tubes inox
  Ø 6 mm** enchâssés dans le moyeu unique **rotArm (`sptArms_7`)**, après
  découpe au profil avec l'outil `tools/cutToolForRod` (lame de cutter
  standard trapézoïdale). Un **cart** glisse sur ces barres grâce à
  2 **LM6UU** pris en sandwich (`sptLM6U_Upper/Lower`), et il porte le
  **carrier** qui tient la bande.
- **Ouverture / fermeture** : le servo MG996R entraîne un engrenage qui
  actionne un bras d'ouverture (`armOpener`), lequel ouvre et ferme chaque
  bras du carrousel.
- **Toute la visserie est en inox** : la chimie RA-4 est très corrosive,
  même pour l'aluminium. Le profilé alu de l'axe X/Y (500 mm) est recouvert
  d'un vernis, et il vaut mieux passer aussi une couche de **vernis en bombe
  sur les moteurs pas à pas** : sinon ils rouillent vite avec le RA-4.
- Affectation des bains : voir [Chimie](../chimie/).
- Durée de bain : 25 s (bacs 1/3/…/13) / 20 s (bacs 2/4/…/14), égouttage 5 s —
  valeurs dans l'EEPROM.
- Roulements : **LM6UU** (2 par cart, 14 pour les bras) et roulements à billes
  McMaster **5972K91 ×3** — détail dans la [BOM](../bom/).

## Pièces imprimées (arborescence actuelle `3D/stl/`)

Les fichiers racine de `3D/stl/` sont **obsolètes** ; la référence sont les
sous-dossiers :

| Dossier | Rôle |
|---|---|
| `spider/` | Carrousel : bras, support roulement, support servo, openCloseMechanism/ (engrenage, tige, cartWithGear) |
| `camera/` (+`housing/`) | Boîtier caméra, obturateur, support objectif, endstop |
| `feedDown/` | Mécanisme de coupe : cadres, porte-lame, slider, supports roulements |
| `deliveryUnit/` | Sortie papier : structure, rails |
| `common/` | Tiges d'engrenage, rouleaux renforcés, support résistance |
| `tests/`, `tools/` | Pièces de test et outillage |

## Bill of materials

- [BOM extraite du design Fusion (91 composants uniques)](bom/) — pièces
  McMaster déjà référencées dans le design.
- Pièces **imprimées** : voir la table des dossiers ci-dessus ; les poulies
  « PulleyGT2NoTeeth » (×5) sont imprimées, les poulies GT2 **achetées**
  (3764N107/N114/N118).

<div class="note">À compléter : longueurs des courroies GT2, références
exactes des moteurs. Nomenclature complète : <a href="../bom/">BOM</a>.</div>
