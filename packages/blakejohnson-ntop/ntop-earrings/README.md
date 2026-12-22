# nTop Earrings

**Built with AI assistance (Claude Opus 5.5).**

A pair of stud earrings, each a pin, a spherecube charm and a spiral backing.

![nTop Earrings](cover.gif)

## About

A pair of stud earrings, each a pin, a spherecube charm and a spiral backing.

The pin is a cylinder capped by a flat head, sized by Pin Length and Pin Radius. The charm sits on the head and follows the pin when its length changes.

The charm is a sphere blended into a cube, sectioned at one third of its height, extruded to Charm Thickness and smoothed. The backing is a flat spiral mirrored about a plane and swept with a thin rectangular strip. Its pierced boss takes its hole radius from the pin.

The second earring is a copy at Pair Spacing. Validate blocks fail when the two charms come within the minimum gap, and when the pin stops short of the backing.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Charm Size | real | Edge length of the cube. The sphere radius is half of it. Min: 2 mm / Default: 6 mm / Max: 6.1 mm |
| Charm Thickness | real | Extrusion depth of the charm. Min: 0.3 mm / Default: 1 mm / Max: 5 mm |
| Pin Length | real | Length of the pin, base to tip. Min: 5 mm / Default: 10 mm / Max: 25 mm |
| Pin Radius | real | Radius of the pin, and of the hole in the backing. Min: 0.1 mm / Default: 0.25 mm / Max: 0.35 mm |
| Head Radius | real | Radius of the flat cap on the pin tip. Min: 0.5 mm / Default: 2 mm / Max: 6 mm |
| Pair Spacing | real | Distance along x between the two earrings. Min: 9.8 mm / Default: 10 mm / Max: 40 mm |
| Backing Width | real | Height of the spiral backing strip. Min: 0.5 mm / Default: 1 mm / Max: 2 mm |

## Use

1. Download `ntop-earrings.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
