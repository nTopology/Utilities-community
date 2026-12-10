# Blisk

**Built with AI assistance (Claude Opus 5.5).**

A bladed disk (blisk): a hub with pipes, a flange and seals, and a ring of double circular arc blades.

![Blisk](cover.gif)

## About

A bladed disk (blisk): a hub with pipes, a flange and seals, and a ring of double circular arc blades

The hub is a thin rim the height of the blade root, joined to a central web disk. A forward pipe, a solid inner pipe with an asymmetric fillet, a through-bore and an aft main pipe are added in turn, and each fillet acts only on its own side of the mid-plane. A flange plate near the end of the main pipe carries scallops and bolt holes whose count follows the pipe circumference, and two seal teeth ring the main pipe.

Each blade is a double circular arc (DCA) airfoil whose chord, camber, twist and sweep vary from hub to tip. One blade is built along its span, turned radial, patterned by Blade Count and trimmed between the hub and tip diameters.

The blade ring joins the hub with a root fillet that acts only outside the hub rim, so the hub does not bulge.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Blade Tip Diameter | real | Diameter across the blade tips. Sets the outer edge of the blade ring. Min: 457.2 mm / Default: 543 mm / Max: 609.6 mm |
| Bore Diameter | real | Diameter of the central through-bore. Also the base of the main and inner pipe diameters. Min: 96.5 mm / Default: 114 mm / Max: 127 mm |
| Main Pipe Height | real | Length of the main (aft) pipe below the hub mid-plane. The flange and seals are placed from its end. Min: 40.6 mm / Default: 50 mm / Max: 61 mm |
| Main Pipe Blend Radius | real | Fillet radius where the main pipe meets the hub. Applied only below the mid-plane (z < 0). Min: 3.8 mm / Default: 6.4 mm / Max: 8.9 mm |
| Main Pipe Diameter Offset | real | Main pipe outer diameter minus the bore diameter. Min: 73.6 mm / Default: 85 mm / Max: 96.6 mm |
| Second Pipe Diameter Offset | real | Second (forward) pipe outer diameter minus the main pipe outer diameter. Min: 10.1 mm / Default: 15 mm / Max: 20.4 mm |
| Hub Diameter | real | Outer diameter of the hub rim. The blade roots start here. Min: 266.7 mm / Default: 288 mm / Max: 317.5 mm |
| Blade Count | real | Number of blades. Rounded to the nearest whole number before patterning. Min: 16 / Default: 22 / Max: 28 |
| Blade Root Blend Radius | real | Fillet radius between the blades and the hub. Applied only outside the hub rim so the hub is not bulged. Min: 5 mm / Default: 7.4 mm / Max: 10.2 mm |
| Airfoil Chord Height | real | Height of the circular-arc chord in the double circular arc (DCA) airfoil section. Min: 0.76 mm / Default: 1 mm / Max: 1.27 mm |
| Airfoil Edge Radius | real | Leading- and trailing-edge radius of the DCA airfoil section. Min: 2.2 mm / Default: 3.1 mm / Max: 4.1 mm |
| Blade Root Chord | real | Airfoil chord length at the hub. Also sets the hub rim height (chord + 15 mm). Min: 50.8 mm / Default: 61.5 mm / Max: 73.7 mm |
| Blade Root Twist | real | Blade section twist angle at the hub radius. Min: -40 deg / Default: -33 deg / Max: -25 deg |
| Blade Tip Twist | real | Blade section twist angle at the tip radius. Twist varies smoothly from root to tip. Min: -85 deg / Default: -79 deg / Max: -70 deg |
| Blade Root Camber | real | Airfoil camber at the hub. Camber falls smoothly to zero at the tip. Min: 7.6 mm / Default: 10.4 mm / Max: 12.7 mm |
| Blade Tip Sweep | real | Tangential sweep of the blade tip. Sweep grows exponentially from zero at the hub radius. Min: -25.4 mm / Default: -19.5 mm / Max: -12.7 mm |

## Use

1. Download `blisk.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
