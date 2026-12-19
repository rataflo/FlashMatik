---
title: "Animations"
weight: 11
---

Animations made from the Fusion 360 model and the travel values of the firmware.
Speeds are not real. Some parts are transparent or hidden to show the mechanism.
For part names, see [Views of the machine](../eclates/).

## Full cycle

![Full cycle of the machine](../../../images/mouvements-en.gif)

To keep it readable, only one arm (green) is working here; the other six (grey)
are empty and closed. The order is the one used by the firmware:

1. Four shots, with a paper feed after each one.
2. The servo opens the arm waiting under the feed down.
3. The blade cuts the strip.
4. The strip goes down into the carrier.
5. The arm dips into tank 1, comes up, turns by one tank, and so on up to
   tank 14 (tanks 2 to 13 are sped up).
6. On the way up from tank 14, the delivery unit takes the strip.
7. The empty arm comes back under the feed down.
8. The servo closes it.

## Taking photos, feeding and cutting the paper

![Taking photos, feeding and cutting the paper](../../../images/anim-prise-de-vue-en.gif)

1. **Exposure**: the shutter is a half disc. One turn uncovers the opening once:
   the mirror reflects the light through the lens and onto the paper.
2. **Feed**: after each exposure the paper moves down 50 mm. The belt keeps the
   upper and lower rollers turning together.
3. **Cut**: after the 4th photo the strip moves down to the cutting position and
   the blade separates it from the roll (20 cm).
4. **Delivery to the arm**: the lower rollers push the strip into the carrier,
   then the roll rewinds to the position of the first exposure.

The colours on the paper mark the 4 photos; in reality the image stays invisible
until development.

## Cutter

![How the cutter works](../../../images/anim-cutter-en.gif)

The motor makes 220 steps, or 396°. The 40-tooth pulley drives a 20-tooth one:
the shaft turns twice as far (792°) and pulls the cart over 88 mm.

## Opening and closing the arms

![Opening and closing an arm with the servo](../../../images/anim-ouvreur-en.gif)

- **Two positions, held by magnets.** The arm slides ≈ 34 mm on its two tubes.
  Rectangular magnets, 1 mm thick, are embedded in the hub (`sptArms_7`), on both
  faces of the arm cart and in the arm tip (`stopper_new`). The arm therefore
  stays closed against the hub or open against the tip, with no load on the
  servo.
- **The sensor.** The arm tip carries a small pin (`posPen_vertical`) that passes
  in front of the sensor placed above the feed down. The carousel stops a few
  steps later (`Stp center`), with the arm centred. The sensor is not in the
  model: it is drawn here schematically.
- **Opening.** The servo turns the gear, which moves the `cartWithGear` cart. Its
  finger pushes the arm's screw outwards. The carrier is then under the paper
  feed down, ready to receive the strip.
- **Closing.** When the arm comes back empty after development, the finger moves
  to the other side of the screw and brings the arm back against the hub.

## Development

![Arms going down, agitation and rotation](../../../images/anim-developpement-en.gif)

All arms go down together. The open arm (green), which carries the strip, dips
into the tank. Empty arms (grey) stay closed: according to the model, they go down in the centre of the carousel
without touching the baths.
