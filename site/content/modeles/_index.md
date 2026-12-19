---
title: "Modèles 3D et fichiers"
weight: 50
ref: "05"
---

## Source de vérité

- **Fusion 360** (cloud) : design principal « **SelfimatikV2 v292** »
  (209 composants, 730 corps) + design « **camera v197** » (module photo).
- Illustrations : [animations](../mecanique/animations/), [vues complètes et éclatées](../mecanique/eclates/).
- Le dépôt git contient les **exports** : STEP, STL, DXF.

## Exports STEP (dans cette doc)

| Fichier | Contenu | Taille |
|---|---|---|
| [SelfimatikV2_v292.step.zip](../models/SelfimatikV2_v292.step.zip) | Assemblage complet de la machine : 7 bras, moteurs Y et rotation en place, courroies Y, cutter et papier | 14 Mo (79 Mo décompressé) |
| [camera_v197.step](../models/camera_v197.step) | Module photo « camera v197 » : caméra, obturateur, avance papier, cutter et sa transmission (72 composants) | 9 Mo |
| [camera.step](../models/camera.step) | ⚠️ Export antérieur (oct.), remplacé par camera_v197 | 10 Mo |
| [exit.step](../models/exit.step) | Sortie papier (exit board) | 3 Mo |
| [sptH2010.step](../models/sptH2010.step) | Support capteur optique H2010 | 42 Ko |

## Pièces imprimées — `3D/stl/`

⚠️ Les fichiers racine de `3D/stl/` sont **obsolètes** (avant le redécoupage).
Les dossiers de référence :

| Dossier | Contenu |
|---|---|
| `spider/` | Carrousel : bras (sptArms_7), supports roulements, support servo, `openCloseMechanism/` (engrenage, tige, cartWithGear) |
| `camera/`, `camera/housing/` | Boîtier, obturateur (plaque, bague, sptBearingShutter), support objectif, endstop, trappe |
| `feedDown/` | Mécanisme de coupe : cadres (capot1/3_Frame, frame1/2), porteLame, sliderLame, supports roulements |
| `deliveryUnit/` | Sortie papier : structureExit, rails 1-3, cale, basStructure |
| `common/` | gearRod8mm, rouleaux renforcés, support résistance |
| `tests/`, `tools/` | Pièces de test / outillage (cutToolForRod…) |

## DXF — `3D/dxf/` et `design/`

Découpes laser/vinyl : stickers, marquee, étagères à bacs, cache LED matrix,
cadre caméra, boîte papier, ringFlash… (`design/` contient les PDF/SVG finaux).

## Conventions

- Un composant Fusion ↔ un nom de fichier (sans les suffixes `(Symétrie
  miroir)`, `(n)`, `vN` qui sont des doublons d'instanciation).
- Les pièces McMaster sont modélisées dans le design avec leur référence
  (voir [BOM](../mecanique/bom/)) ; elles ne sont **pas** imprimées.
