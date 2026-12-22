# Hypersonic Scramjet

**Built with AI assistance (Claude Opus 5.5).**

An air-launched scramjet flight test vehicle with its booster and preliminary structure.

![Hypersonic Scramjet](cover.gif)

## About

An air-launched scramjet flight test vehicle with its booster and preliminary structure

The lifting body is swept from upper and lower conic sections against a planform rail, mirrored about the centerline and cut by a flat underside that forms the inlet ramps. Under it, a two-ramp inlet feeds a cowl lip, a constant-area isolator and a diverging combustor, and the aft underside forms a single-expansion-ramp nozzle.

Two fin sets of four X fins and two side fins are built from one template rolled to each angle; the aft X fins pivot on hinge lines. Two suspension lugs sit on an internal hardback. A tandem booster is lofted from the vehicle base into a motor case with an aft skirt, a bell nozzle and six fins.

The structure is a skin, four flanged main frames, ring frames, engine keel beams and the hardback, with conformal space claims for the bays between the main frames.

Validate blocks check the input ranges, the inlet ramp order, the lug and booster nozzle proportions, the frame and hardback sizes, the lower fin clearance from the exhaust and the forward fin position.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Vehicle Length | real | Nose tip to base. Every "Fraction" station is a fraction of this length. Min: 108 in / Default: 144 in / Max: 192 in |
| Body Max Width | real | Full planform width of the constant section. Min: 14 in / Default: 20 in / Max: 28 in |
| Crown Height | real | Upper-surface centerline height above the body axis. Min: 4 in / Default: 6.5 in / Max: 10 in |
| Ramp 1 Angle | real | First forebody compression ramp angle from the body axis. Ramp 2 angle is derived (see Readouts). Min: 2 deg / Default: 4 deg / Max: 8 deg |
| Cowl Lip Fraction | real | Cowl lip (inlet entrance) station, x/L. Min: 0.32 / Default: 0.4 / Max: 0.55 |
| Inlet Throat Height | real | Gap between the ceiling and the cowl inner surface at the lip and through the isolator. Min: 0.8 in / Default: 1.6 in / Max: 3 in |
| Isolator Length | real | Constant-area isolator length. Min: 8 in / Default: 14 in / Max: 24 in |
| Combustor Length | real | Combustor length (ceiling diverges at the combustor divergence angle). Min: 12 in / Default: 24 in / Max: 36 in |
| Flowpath Width | real | Internal flowpath width. Keep Flowpath Width + 2 x Sidewall Thickness inside the flat underside. Min: 6 in / Default: 11 in / Max: 16 in |
| Fin Span | real | Pivot-to-tip length along the fin; about 3 in of it is buried at the defaults (see Fin Root Inset). Min: 9 in / Default: 13 in / Max: 18 in |
| Fin LE Sweep | real | Leading-edge sweep. Min: 30 deg / Default: 45 deg / Max: 65 deg |
| Booster Length | real | Motor case + aft skirt length (interstage and nozzle extension not included). Min: 36 in / Default: 72 in / Max: 120 in |

## Use

1. Download `hypersonic-scramjet.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
