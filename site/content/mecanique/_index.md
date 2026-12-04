---
title: "Mécanique"
weight: 10
---

## Axes et entraînements

| Axe | Rôle | Moteur | Recadrage (home) | Valeurs clés |
|---|---|---|---|---|
| **ROT** | Carrousel de cuves (**7 bras / 14 cuves** machine actuelle) | NEMA17 | Opto (pin 6) à chaque tour impair | 4940 pas/tour ; 353/360 pas/position (pair/impair) |
| **Y** | Carrier : descente sous bac, agitation, remontage | NEMA17 | Butée (pin 3) + frein électromécanique (pin 7) | 1555 pas pleine course ; 175 pas d'agitation |
| **PAPER** | Avance pellicule, synchronisée par courroie avec la caméra | NEMA17 | Opto papier (pin 18) | Train 20T/60T (×3/2) ; 1797/3651/5361 pas (bande 20,0 cm) |
| **SCISSOR** | Lame cutter actionnée par stepper | **NEMA34 2,1 A / 65 Ncm** | Butée (pin 15) | Courroie 40T→20T (×2) ; 220 pas complets = course ; MRES=8 |
| **SHUTTER** | Obturateur (temps d'exposition) | NEMA17 | Microswitch (pin 14) | 215 pas/tour |
| **EXIT** | Sortie papier fin de développement — **Arduino UNO** | NEMA17 (UNO D4) | — | Firmware DeliveryUnit |
| **SERVO** | Ouverture / fermeture des bras (pin 11) | Servo (MG996R) | Positions EEPROM | idle/open/close ≈ 10…140 |

## Carrousel de chimie

- 7 bras / 14 cuves (machine actuelle ; le manuel V1.0 décrit encore 6/12).
- **3 bacs chauffés à 35 °C** (résistances type aquarium, pilotées pin 12,
  impulsion 10 s) : développement, fixation, lavage.
- Séjours cuve : 25 s (position paire) / 20 s (impaire), goutte à goutte 5 s —
  valeurs dans l'EEPROM.
- Roulements **LM6UU ×8** et roulements à billes McMaster **5972K91 ×3**.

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

<div class="warn">⚠️ À compléter : longueurs de courroies GT2, références des
NEMA17/NEMA34, longueurs de visserie. Voir la page <a
href="../questions/">À compléter</a>.</div>
