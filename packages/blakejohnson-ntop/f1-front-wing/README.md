# F1 Front Wing

**Built with AI assistance (Claude Opus 5.5).**

A three-element Formula 1 front wing with endplates, curled footplates, a conic nose and mounting pylons, built to the 2026 front-wing reference frame.

![F1 Front Wing](cover.gif)

## About

A three-element Formula 1 front wing with endplates, curled footplates, a conic nose and mounting pylons, built to the 2026 front-wing reference frame

The main, middle and rear elements are closed sections swept on two rails each. One spanwise law makes every section scale, rise, bow and twist from root to tip. The endplates have a convex shoulder and a wheel-clearance arc, and the footplates curl up at the outer edge.

The nose is a rational conic body with a closing cap, carried on two streamlined pylons that are trimmed to sit on the main element. The right side is built and mirrored.

Validate blocks hold the inputs to the studied ranges and keep the rear element covering the profile region after trailing-edge rounding. This is a geometry study, not a certified regulation design.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Root Leading-Edge Height | real | Height of the main element leading edge at the root. Raises all three elements and the pylon roots. Min: 92 mm / Default: 95 mm / Max: 100 mm |
| Outboard Rise | real | Rise of the wing tip above the root. Spanwise Shoulder Height shapes the span between them. Min: 38 mm / Default: 40 mm / Max: 43 mm |
| Slot Lift | real | Height of the middle element above the main element at the root. The rear element sits 1.75 times this above the main. Min: 39 mm / Default: 40 mm / Max: 41 mm |
| Rear Element Root Chord | real | Root chord of the rear element. Min: 118 mm / Default: 120 mm / Max: 125 mm |
| Leading-Edge Sweep | real | How far the tip leading edge sits behind the root leading edge. Min: 223 mm / Default: 225 mm / Max: 227 mm |
| Endplate Thickness | real | Total endplate thickness, including the rounded edge on both faces. Min: 14 mm / Default: 14 mm / Max: 18 mm |
| Pylon Lateral Station | real | Distance of each nose pylon from the centerline. Min: 90 mm / Default: 95 mm / Max: 105 mm |
| Pylon Chord | real | Chord of the streamlined nose pylons. Min: 90 mm / Default: 100 mm / Max: 110 mm |
| Spanwise Shoulder Height | real | Height of the smooth shoulder added along the span of all three elements. Zero at the center and the tip. Min: 25 mm / Default: 35 mm / Max: 45 mm |
| Tip Section Twist | real | Twist of the tip sections relative to the root, shared by all three elements. Min: -4 deg / Default: -3 deg / Max: 0 deg |

## Use

1. Download `f1-front-wing.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
