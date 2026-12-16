---
title: "Chimie — RA-4 et N&B"
weight: 40
ref: "04"
---

## Principe : du papier, pas de pellicule

Le FlashMatik n'utilise **pas de pellicule** : la caméra (objectif + miroir)
expose directement le **papier photo**. Le papier vient d'un **rouleau**,
reçoit 4 poses, puis est **coupé en bande de 20 × 4,x cm avant le
développement**. La bande est prise par le carrier d'un bras et passe de bac
en bac dans le carrousel.

## Le circuit : 7 bras, 14 bacs de 2,25 L

- **14 bacs de 2,25 L** (≈ 31,5 L de chimie au total), disposés sur le
  carrousel ROT.
- **7 bras** : chaque bras avance d'une position à chaque rotation. Une
  bande entre au bac 1 et sort au bac 14.
- À chaque position, le chariot Y **descend** la bande dans le bac, l'**agite**
  par allers-retours de 175 pas pendant toute la durée du bain, la
  **remonte**, puis la laisse **s'égoutter** 5 s.
- Durée de bain par défaut : **25 s** (bacs 1/3/5/…/13) et **20 s**
  (bacs 2/4/…/14). Ces valeurs sont stockées en EEPROM et se règlent dans le
  menu LCD.
- Les bacs viennent de chez **Autofoto Barcelona**.
- Les 3 bacs chauffés à 35 °C le sont par une **ceinture chauffante** (la meilleure solution, achetée chez Autofoto Barcelona) ou par des résistances d'aquarium. Ce chauffage n'est pas piloté par le
  firmware.

## Couleur : RA-4 par inversion

C'est l'affectation des bacs codée dans le firmware (`dev.cpp`) :

| Bacs | Bain |
|---|---|
| 1–2 | Révélateur **noir et blanc** (type Ilford PQ ou Multigrade) |
| 3–5 | Eau |
| 6 | Eau + **2e exposition** (lumière, pin 8 de la Mega) |
| 7–8 | Révélateur couleur RA-4 |
| 9 | Eau |
| 10–11 | Blix |
| 12–14 | Eau, puis sortie au bac 14 |

## Noir et blanc : recette Slavich

La cabine peut aussi tourner en **noir et blanc** avec la recette de
**Slavich**, sur les mêmes 14 bacs. Le révélateur N&B reste du type Ilford
PQ ou Multigrade.

<div class="note">À compléter : l'affectation des bacs, les dilutions et les
températures de la recette Slavich, ainsi que la liste des 3 bacs
chauffés.</div>
