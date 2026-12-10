# Sounding Rocket

**Built with AI assistance (Claude Opus 5.5).**

A sounding rocket with a tangent-ogive nose and a swept fin set, with its stability margin from the Barrowman equations.

![Sounding Rocket](cover.gif)

## About

A sounding rocket with a tangent-ogive nose and a swept fin set, with its stability margin from the Barrowman equations.

The nose and body are one closed-form field: the ogive radius profile, clamped to the body radius aft of the shoulder. The fins are one field too. The polar angle is folded into a single fin sector, so the fin count is just an input, and each fin is a thin trapezoidal plate with a swept leading edge.

The Barrowman method gives the center of pressure from the nose and fin normal-force slopes. With the loaded center of gravity as an input, the stability margin comes out in calibers, and red and blue marker spheres show where the CP and CG sit.

Validate blocks keep the margin between 1 and 2.5 calibers, the tip chord shorter than the root chord, and the fin span under 1.5 diameters.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Body Diameter | real | d, the body tube outer diameter. Min: 90 mm / Default: 100 mm / Max: 120 mm |
| Body Length | real | Length of the cylindrical body, nose shoulder to tail. Min: 0.9 m / Default: 1.2 m / Max: 1.5 m |
| Nose Length in Calibers | real | Tangent-ogive nose length over body diameter. Min: 2 / Default: 3 / Max: 4.5 |
| Fin Count | real | Number of fins, rounded to a whole number. Min: 3 / Default: 4 / Max: 5 |
| Fin Root Chord | real | Chord length at the fin root. Min: 150 mm / Default: 200 mm / Max: 260 mm |
| Fin Tip Chord | real | Chord length at the fin tip. Min: 40 mm / Default: 80 mm / Max: 140 mm |
| Fin Span | real | Root to tip, outward from the body. Min: 80 mm / Default: 100 mm / Max: 120 mm |
| Fin Sweep Length | real | How far aft the tip leading edge sits behind the root leading edge. Min: 40 mm / Default: 120 mm / Max: 160 mm |
| Fin Thickness | real | Thickness of the fin. Min: 3 mm / Default: 4 mm / Max: 6 mm |
| CG Fraction | real | Loaded center of gravity as a fraction of total length, aft from the nose tip. Min: 0.62 / Default: 0.647 / Max: 0.70 |

## Use

1. Download `sounding-rocket.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
