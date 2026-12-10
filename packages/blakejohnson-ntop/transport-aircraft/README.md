# Transport Aircraft

**Built with AI assistance (Claude Opus 5.5).**

A wide-body transport aircraft modeled on the NASA Common Research Model, built from fuselage and wing parameters.

![Transport Aircraft](cover.gif)

## About

A wide-body transport aircraft modeled on the NASA Common Research Model, built from fuselage and wing parameters.

The fuselage is lofted from top, bottom and side curves about a straight centerline. Spline nose and tail cones join a constant-diameter tube.

The wing is a cranked planform set by span, root chord, sweep and taper. The CRM airfoil is mapped onto it, then twisted along the span and bent to a dihedral curve.

The horizontal and vertical tails use the same construction with fixed planforms, placed at fractions of the fuselage size. The CRM has no vertical tail; this one completes the airliner.

Each engine is a revolved nacelle on a pylon with a NACA 4-digit section sized from the inlet, placed at a fraction of the wing semi-span. A Validate block stops the nacelles from reaching the fuselage.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Fuselage Length | real | Nose tip to tail cone tip. The nose and tail cone lengths, and the wing, horizontal tail and vertical tail stations, are fixed fractions of it. Min: 50 m / Default: 63.1 m / Max: 75 m |
| Fuselage Diameter | real | Diameter of the constant-section tube. The wing root and horizontal tail heights are fixed fractions of it. Min: 5 m / Default: 6.2 m / Max: 7.5 m |
| Wing Span | real | Tip-to-tip wing span. The engines sit at Engine Spanwise Station of the semi-span. Min: 40 m / Default: 58.75 m / Max: 75 m |
| Wing Root Chord | real | Wing chord at the centerline. The CRM airfoil is scaled to it. Min: 9 m / Default: 13.4 m / Max: 18 m |
| Wing Sweep | real | Quarter-chord sweep of the outboard wing panel. The inboard panel is swept Inboard Sweep Reduction less. Min: 20 deg / Default: 35 deg / Max: 45 deg |
| Wing Taper Ratio | real | Tip chord over crank chord on the outboard wing panel. Min: 0.2 / Default: 0.375 / Max: 0.6 |
| Wing Dihedral | real | Angle from the wing root to the top of the dihedral curve at the tip. The curve bends gently inboard and more steeply outboard. Min: 0 deg / Default: 5.5 deg / Max: 10 deg |
| Wing Tip Twist | real | Twist angle at the wing tip. Twist varies linearly from Wing Root Twist to zero at the crank, then to this value at the tip. Min: -4 deg / Default: 4 deg / Max: 10 deg |

## Use

1. Download `transport-aircraft.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
