# Watering Can

**Built with AI assistance (Claude Opus 5.5).**

A compact indoor watering can built from primitives, with a perforated sprinkler head.

![Watering Can](cover.gif)

## About

A compact indoor watering can built from primitives, with a perforated sprinkler head

The reservoir is a hollowed cylinder. A cylindrical spout leaves it at Spout Angle and widens into a conical sprinkler housing, and a torus forms the handle. Size Scale multiplies every length together, so capacity grows with its cube; at the defaults the reservoir holds about 1.25 L below the fill line.

The sprinkler face is perforated by a Column graph lattice, mapped onto the face and bounded to leave a solid rim. Hole Pitch and Hole Diameter set the pattern.

Validate blocks catch a reservoir with no cavity or floor, a closed spout, sprinkler holes that close or merge, a handle that closes into a solid, and a lowest hole below the fill line.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Size Scale | real | Multiplies every length together. Capacity grows with its cube. Min: 0.8 / Default: 1 / Max: 1.6 |
| Body Diameter | real | Outside diameter of the reservoir, before Size Scale. Min: 80 mm / Default: 110 mm / Max: 140 mm |
| Body Height | real | Outside height of the reservoir, before Size Scale. Min: 110 mm / Default: 152 mm / Max: 152 mm |
| Wall Thickness | real | Wall and floor thickness, before Size Scale. The spout and sprinkler walls follow it. Min: 2 mm / Default: 2 mm / Max: 4 mm |
| Spout Length | real | Length of the spout centerline from its root inside the reservoir, before Size Scale. Min: 138 mm / Default: 138 mm / Max: 170 mm |
| Spout Angle | real | Angle of the spout above horizontal. Lower angles bring the sprinkler holes down toward the fill line. Min: 50 deg / Default: 50 deg / Max: 75 deg |
| Handle Radius | real | Centerline radius of the handle loop, before Size Scale. Min: 30 mm / Default: 42 mm / Max: 55 mm |
| Grip Radius | real | Radius of the round handle section, before Size Scale. Min: 4 mm / Default: 7 mm / Max: 10 mm |
| Head Radius | real | Outside radius of the sprinkler face, before Size Scale. Min: 16 mm / Default: 21 mm / Max: 21 mm |
| Hole Pitch | real | Spacing of the Column pattern on the sprinkler face, before Size Scale. The nearest holes sit Hole Pitch / sqrt(2) apart. Min: 4 mm / Default: 6 mm / Max: 9 mm |
| Hole Diameter | real | Diameter of each sprinkler hole, before Size Scale. Min: 1.2 mm / Default: 2.2 mm / Max: 4 mm |
| Blend Radius | real | Fillet where the reservoir, spout, handle and sprinkler meet. Min: 0 mm / Default: 3.5 mm / Max: 6 mm |

## Use

1. Download `watering-can.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
