# Impeller

**Built with AI assistance (Claude Opus 5.5).**

A centrifugal impeller with twisted primary and secondary vanes on a bottom plate.

![Impeller](cover.gif)

## About

A centrifugal impeller with twisted primary and secondary vanes on a bottom plate.

The vanes are generated as fields about the axis and twisted along z. The twist rate is constant near the plate and ramps up exponentially toward the vane tops, so the blade angle opens out where the flow leaves. The vane tops are cut back to a tapered surface, and the thickness carries a radial draft so the part draws from a mold.

The secondary vanes are the same vanes at a shorter height, set half a pitch from the primaries. The vanes blend into a central column that is built overlong and then trimmed, which keeps the blend off the top face. The shaft hole is cut with a cylinder that runs past both ends.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Maximum Radius | real | Outer radius of the impeller, at the rim. Min: 41 mm / Default: 50 mm / Max: 200 mm |
| Minimum Radius | real | Radius the vane tops are cut back to. Min: 16 mm / Default: 40 mm / Max: 49 mm |
| Primary Vane Height | real | Height of the primary vanes above the plate. Min: 11 mm / Default: 36 mm / Max: 150 mm |
| Primary Vane Count | real | Number of primary vanes around the impeller. The secondary vanes match this count, set half a pitch away. Min: 1 / Default: 13 / Max: 37 |
| Vane Thickness | real | Vane thickness at the vane top. The draft angle thickens it toward the plate. Min: 0.3 mm / Default: 2.5 mm / Max: 7 mm |
| Secondary Vane Height Fraction | real | Height of the secondary vanes, as a fraction of the primary vane height. Min: 0 / Default: 0.6 / Max: 0.95 |
| Plate Thickness | real | Thickness of the bottom plate. Min: 0.5 mm / Default: 5 mm / Max: 20 mm |
| Column Radius | real | Radius of the central column the vanes blend into. Min: 8 mm / Default: 15 mm / Max: 39 mm |
| Draft Angle | real | Radial draft on the vanes, so they draw from a mold. Min: 0 deg / Default: 2 deg / Max: 20 deg |
| Hole Radius | real | Radius of the shaft hole through the column. Min: 0 mm / Default: 7 mm / Max: 14 mm |
| Linear Twist Rate | real | Twist of the vanes per unit of height, held from the plate upward before the top ramp is added. Min: 0 deg/mm / Default: 1.1 deg/mm / Max: 3 deg/mm |

## Use

1. Download `impeller.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
