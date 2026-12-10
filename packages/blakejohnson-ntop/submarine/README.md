# Submarine

**Built with AI assistance (Claude Opus 5.5).**

Submarine outer mold line: hull, sail and four stern fins.

![Submarine](cover.gif)

## About

Submarine outer mold line: hull, sail and four stern fins.

The hull is a conic section sweep between conic profile rails, so its bow, afterbody and cross-section each have a conic rho that runs from round to square. The sail and fins use the sections published by Groves, Huang and Chang (1989), DTRC/SHD-1298-01.

Coordinates are x aft from the nose tip, y to starboard and z up.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Hull Length | real | Overall hull length, nose tip to tail tip. Min: 3.9 m / Default: 4.3561 m / Max: 4.9 m |
| Hull Diameter | real | Maximum hull height and width (parallel midbody). Min: 0.44 m / Default: 0.508 m / Max: 0.58 m |
| Nose Length | real | Length of the bow, nose tip to the start of the parallel midbody. Min: 0.85 m / Default: 1.016 m / Max: 1.2 m |
| Tail Length | real | Length of the tapering afterbody, midbody shoulder to the start of the tail cap. Min: 0.95 m / Default: 1.016 m / Max: 1.2 m |
| Nose Conic Rho | real | Conic rho of the bow profile. 0.414 is an elliptical (round) bow; values toward 1 push the profile into the corner for a blunt, square bow. Min: 0.35 / Default: 0.534 / Max: 0.85 |
| Tail Conic Rho | real | Conic rho of the afterbody shoulder, the convex conic that leaves the midbody. Lower is a rounder, softer shoulder; values toward 1 square it off. Min: 0.45 / Default: 0.641 / Max: 0.8 |
| Hull Section Conic Rho | real | Conic rho of the hull cross-section. 0.414214 is circular; values toward 1 square the section off. Min: 0.38 / Default: 0.414214 / Max: 0.85 |
| Sail Leading Edge Position | real | Distance from the nose tip to the sail leading edge. Min: 0.85 m / Default: 0.924454 m / Max: 1.25 m |
| Sail Chord | real | Sail length, leading edge to trailing edge. Min: 0.34 m / Default: 0.3683 m / Max: 0.45 m |
| Sail Height | real | Height of the straight-sided sail above the hull crown. The rounded cap sits on top of this. Min: 0.14 m / Default: 0.205581 m / Max: 0.28 m |
| Sail Thickness | real | Maximum sail thickness (full width). Min: 0.05 m / Default: 0.066675 m / Max: 0.085 m |
| Fin NACA Thickness Digits | real | Last two digits XX of the symmetric NACA 00XX fin section: thickness as a percentage of chord. Min: 12 / Default: 20 / Max: 28 |
| Fin Tip Radius | real | Fin height: distance from the hull axis to the flat fin tip. The ranges of this, Tail Length and Fin Trailing Edge Setback keep the tip at least 20 mm outside the hull for every combination of the other parameters. Min: 0.25 m / Default: 0.254 m / Max: 0.31 m |
| Fin Trailing Edge Setback | real | Distance from the tail tip forward to the fin trailing edge. Min: 0.3 m / Default: 0.349113 m / Max: 0.38 m |
| Blend Radius | real | Blend radius of the union that joins the sail and fins to the hull. Min: 0.003 m / Default: 0.012 m / Max: 0.02 m |

## Use

1. Download `submarine.ntop`.
2. Open it in nTop 6.5 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.5.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
