# NACA4 Wing

**Built with AI assistance (Claude Opus 5.5).**

A straight wing with a NACA 4-digit section, extruded from a single profile.

![NACA4 Wing](cover.gif)

## About

A straight wing with a NACA 4-digit section, extruded from a single profile.

The section is built from the NACA thickness distribution and camber line, with thickness applied normal to the camber line. Both surfaces are sampled at cosine-spaced stations and leave the nose along the normal to the camber line. The trailing edge either closes to a point or keeps its standard finite thickness, closed by a straight edge.

The profile is extruded symmetrically about its own plane and rotated nose-up about the quarter chord by the angle of attack.

Validate blocks reject NACA codes that are out of range, have no thickness, or give camber without a camber location. A further check compares the splined section with the exact NACA surface and fails beyond 0.05 mm.

## Inputs

| Name | Type | Notes |
|---|---|---|
| NACA Code | integer | NACA 4-digit code: maximum camber in percent of chord, its location in tenths of chord, then maximum thickness in percent of chord. Enter 0012 as 12. Min: 0001 / Default: 0012 / Max: 9940 |
| Chord | real | Chord length of the section. Min: 25.4 mm / Default: 127 mm / Max: 2540 mm |
| Span | real | Length of the wing, centered on the section plane. Min: 25.4 mm / Default: 1270 mm / Max: 12700 mm |
| Angle of Attack | real | Nose-up rotation about the quarter chord. Min: -20 deg / Default: 0 deg / Max: 20 deg |
| Closed Trailing Edge | bool | On closes the trailing edge to a point. Off keeps the standard finite trailing-edge thickness. Off or On / Default: On |
| Point Count | integer | Number of cosine-spaced stations on each surface. Min: 100 / Default: 200 / Max: 1000 |

## Use

1. Download `naca4-wing.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
