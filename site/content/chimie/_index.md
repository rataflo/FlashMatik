---
title: "Chimie — papier N&B et RA4"
weight: 40
ref: "04"
---

## Principe : du papier, pas de pellicule

Le FlashMatik n'utilise **pas de pellicule** : la caméra (35 mm) expose le
**papier photo** directement, en contact, sur un rouleau continu. Le papier
exposé est ensuite développé sur place dans le circuit chimique — c'est le
principe des anciens photomatons argentiques et des **tireuses
automatiques** (print washers) : le papier passe d'un bain à l'autre par une
suite de bras S, émerge développé, fixé et séché.

## Le circuit : 7 bras S, 14 bacs

- **7 stations**, chacune traversée en « S » : le papier **descend** dans le
  bac bas (immersion), est **agitée** par la course Y (175 pas), **remonte**
  vers le bac haut, puis passe à la station suivante.
- **14 bacs** au total (2 par station) sur le carrousel ROT.
- Cuves révélateur **chauffées à 35 °C** (résistances type aquarium, pin 12,
  impulsion 10 s) — la température est le paramètre n°1 de la vitesse de
  développement.
- Séjours : 25 s (position paire) / 20 s (impaire), goutte à goutte 5 s
  (EEPROM).

## Deux recettes possibles

| | **Noir et blanc (papier)** | **Couleur (RA4)** |
|---|---|---|
| Principe | Développement argentique du papier | Développement coloré 3 couches |
| Bains | Révélateur → arrêt → fixateur → eau | Dév. → (blanding) → stop/fix → eau |
| Recette | **Recette slavich** (révélateur papier N&B, en possession du concepteur) | Chimie RA4 standard (type Cofro/Ilford) |
| Température | ~20–25 °C (selon recette) | **38 °C** impératif (dérive = teintes) |
| Contraintes | Tolérant ; agitation par passage Y | Très sensible : température, temps, contamination |

> **N&B (recette slavich)** : révélateur papier concentré à diluer, bain
> d'arrêt acide, fixateur — la recette exacte (diluutions, temps) est celle du
> site *slavich*, fournie avec le projet.
>
> **RA4** : si la machine tourne en couleur, chaque bain doit rester propre
> (les contaminations croisées tuent les teintes) et les temps de séjour
> sont courts et critiques.

<div class="note">La machine est documentée ici en **mode N&B papier**
(recette slavich) ; le mode couleur RA4 utilise les mêmes bacs, avec la
chimie RA4 et la consigne de température 38 °C.</div>
