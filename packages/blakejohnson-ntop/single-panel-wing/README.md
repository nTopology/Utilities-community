# Single Panel Wing

**Built with AI assistance (Claude Opus 5.5).**

Outer mold line of a Group 3 fixed-wing UAS wing: one tapered, swept, twisted panel per side with a blended, round-tipped winglet.

![Single Panel Wing](cover.gif)

## About

Outer mold line of a Group 3 fixed-wing UAS wing: one tapered, swept, twisted panel per side with a blended, round-tipped winglet.

A NACA four-digit airfoil, built as a curve profile from its code, is swept along a leading-edge rail and a trailing-edge rail with Sweep along Two Rails. Each rail is two straight legs joined by a curvature-continuous (G2) bridge curve, so the wing runs into the winglet without a crease. A second sweep on the same rails cuts the flat trailing-edge base, and an outline field rounds the winglet tip.

Coordinates: origin at the root leading edge on the aircraft centerline. +X aft, +Y out the right wing (butt line), +Z up. Units: feet and degrees (FPS).

Planform Area and Mean Aerodynamic Chord are computed from the parameters for the main wing panel only, both semi-spans, winglets excluded.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Wing Span | real | Tip-to-tip span of the main wing panel, measured between the two wing-tip stations where the winglet legs begin. Both semi-spans. The winglet overhang is not included. Min: 8 ft / Default: 14 ft / Max: 20 ft |
| NACA Code | real | NACA four-digit airfoil code, entered as a number. First digit: maximum camber in percent of chord. Second digit: position of maximum camber in tenths of chord. Last two digits: thickness in percent of chord. Enter 12 for NACA 0012. A NACA 4-digit code: first digit 0 to 6, second 2 to 6 (0 when the first is 0), last two 08 to 18. Min: 8 / Default: 2412 / Max: 6618 |
| Root Chord | real | Chord at the aircraft centerline, butt line 0. Min: 1.2 ft / Default: 2 ft / Max: 3 ft |
| Tip Chord | real | Chord at the wing-tip station, where the winglet begins. Min: 0.42 ft / Default: 1.1 ft / Max: 3 ft. Also between 0.35 x and 1.0 x Root Chord (Taper Check). |
| Leading Edge Sweep | real | Sweep of the wing leading edge in plan view. Positive sweeps the tip aft. Min: -5 deg / Default: 8 deg / Max: 35 deg |
| Dihedral | real | Dihedral of the wing leading edge in front view. Positive raises the tip. Min: -5 deg / Default: 3 deg / Max: 10 deg |
| Butt Line Twist | real | Incidence of the root airfoil at butt line 0, measured in the butt line plane about the leading edge. Positive is leading edge up. Min: -2 deg / Default: 2 deg / Max: 6 deg |
| Wing Tip Twist | real | Incidence of the airfoil at the wing-tip station, measured in the butt line plane about the leading edge. Positive is leading edge up. A value below Butt Line Twist gives washout. Min: -5 deg / Default: -1 deg / Max: 3 deg |
| Winglet Height | real | Vertical height of the winglet tip above the wing-tip station. Min: 0.42 ft / Default: 1.25 ft / Max: 6 ft. Also between 1.0 x and 2.0 x Tip Chord (Winglet Height Check). |
| Winglet Cant Angle | real | Outboard lean of the winglet from vertical, in front view. 0 deg is a vertical winglet. Min: 0 deg / Default: 15 deg / Max: 45 deg |

## Use

1. Download `single-panel-wing.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
