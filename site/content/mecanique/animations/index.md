---
title: "Animations"
weight: 11
---

Animations tirées du modèle Fusion 360 et des courses du firmware. Les vitesses
ne sont pas réelles. Certaines pièces sont transparentes ou masquées pour laisser
voir le mécanisme. Pour les noms des pièces : [Vues de la machine](../eclates/).

## Cycle complet

![Cycle complet de la machine](../../images/mouvements-fr.gif)

Pour bien suivre, un seul bras (vert) travaille ici ; les six autres (gris) sont
vides et fermés. L'enchaînement est celui du firmware :

1. Quatre poses, avec l'avance du papier entre chaque.
2. Le servo ouvre le bras qui attend sous le feed down.
3. La lame coupe la bande.
4. La bande descend dans le carrier.
5. Le bras plonge dans le bac 1, remonte, tourne d'un bac, et ainsi de suite
   jusqu'au bac 14 (passages 2 à 13 accélérés).
6. En remontant du bac 14, la bande est prise par l'unité de sortie.
7. Le bras vide revient sous le feed down.
8. Le servo le referme.

## Prise de vue, avance du papier et découpe

![Prise de vue, avance du papier et découpe](../../images/anim-prise-de-vue-fr.gif)

1. **Pose** : l'obturateur est un demi-disque. Un tour découvre l'ouverture une
   fois : la lumière est renvoyée par le miroir, traverse l'objectif et expose
   le papier.
2. **Avance** : après chaque pose, le papier descend de 50 mm. Les rouleaux du
   haut et du bas tournent ensemble grâce à la courroie.
3. **Coupe** : après la 4e photo, la bande descend en position de coupe et la
   lame la sépare du rouleau (20 cm).
4. **Sortie** : les rouleaux du bas poussent la bande dans le carrier du bras,
   puis le rouleau se rembobine jusqu'à la position de la première pose.

Les couleurs sur le papier repèrent les 4 photos ; en vrai, l'image reste
invisible jusqu'au développement.

## Cutter

![Fonctionnement du cutter](../../images/anim-cutter-fr.gif)

Le moteur fait 220 pas, soit 396°. La poulie de 40 dents entraîne celle de
20 dents : l'arbre tourne deux fois plus (792°) et tire le chariot sur 88 mm.

## Ouverture et fermeture des bras

![Ouverture et fermeture d'un bras par le servo](../../images/anim-ouvreur-fr.gif)

- **Deux positions, tenues par des aimants.** Le bras coulisse de ≈ 34 mm sur ses
  deux tubes. Des aimants rectangulaires de 1 mm d'épaisseur sont enchâssés dans
  le moyeu (`sptArms_7`), sur les deux faces du chariot du bras et dans le bout
  du bras (`stopper_new`). Le bras reste donc rentré contre le moyeu ou sorti
  contre le bout, sans que le servo force.
- **Le capteur.** Le bout du bras porte un petit doigt (`posPen_vertical`) qui
  passe devant le capteur placé au-dessus du feed down. Le carrousel s'arrête
  quelques pas plus loin (`Stp center`), bras centré. Le capteur n'est pas dans
  le modèle : il est dessiné ici de façon schématique.
- **Ouverture.** Le servo fait tourner l'engrenage, qui déplace le chariot
  `cartWithGear`. Son doigt pousse la vis du bras vers l'extérieur. Le carrier
  est alors sous la descente du papier, prêt à recevoir la bande.
- **Fermeture.** Quand le bras revient vide après le développement, le doigt se
  place de l'autre côté de la vis et ramène le bras contre le moyeu.

## Développement

![Descente des bras, agitation et rotation](../../images/anim-developpement-fr.gif)

Tous les bras descendent ensemble. Le bras sorti (vert), qui porte la bande,
plonge dans le bac. Les bras vides (gris) restent fermés : d'après le modèle, ils
descendent au centre du carrousel, sans toucher les bains.
