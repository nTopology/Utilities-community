# Marine Propeller

**Built with AI assistance (Claude Opus 5.5).**

A toroidal marine propeller and its nose fairing, built entirely from parameters.

![Marine Propeller](cover.gif)

## About

A toroidal marine propeller and its nose fairing, built entirely from parameters

One blade loop is defined as a spine curve, swept along two rails with a NACA 4-digit section, then patterned about the axis by Blade count. The loop path is a cosine in radius against a raked, skewed angular sweep. The chord follows the constant-pitch screw law, atan(pitch / circumference), so pitch is set by a pitch-to-diameter ratio.

The hub barrel, drive keys, shaft bore and cap-screw sockets are patterns driven by their counts. The nose fairing is a tangent ogive built using field mathematics. The ogive is hollowed to a wall thickness and sized from the hub radius, so it follows the barrel when that changes.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Blade Count | real | Number of blades. The blade interference check limits how high this can go. Min: 3 / Default: 4 / Max: 6 |
| Loop Tip Radius | real | Radius at the outermost point of the loop. Half the propeller diameter. Min: 45 in / Default: 56 in / Max: 80 in |
| Loop Skew Half Angle | real | Half the angular sweep of the loop. The main skew control. Min: 25 deg / Default: 55 deg / Max: 60 deg |
| Pitch to Diameter Ratio | real | Axial advance per revolution, as a fraction of the propeller diameter. Min: 0.6 / Default: 1.0 / Max: 1.4 |
| Loop Rake Sine Factor | real | Sine correction on the axial rake. 0 gives a straight-line rake. Min: 0 / Default: 0.08 / Max: 0.12 |
| Blade Tip Chord | real | Chord at the outermost station. Chord varies linearly with radius. Min: 8 in / Default: 13 in / Max: 14 in |
| Forward Root Twist Trim | real | Twist applied at the forward root, blended to the aft root trim. Min: -10 deg / Default: 5 deg / Max: 15 deg |
| NACA Profile Code | text | Any 4-digit NACA code. The last two digits are thickness as a percent of chord. Min: 0008 / Default: 2414 / Max: 4420 |
| Hub Barrel Radius | real | Outer radius of the hub barrel. The nose fairing is sized from it. Min: 14 in / Default: 20 in / Max: 28 in |
| Barrel Blade Blend Radius | real | Fillet where the blades meet the hub barrel. Min: 0 / Default: 2 in / Max: 5 in |

## Use

1. Download `marine-propeller.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## Reloading meshes and results

**Unloaded to keep the download small.** The mesh block **Mesh** (section *Mesh*) is in Manual Run Mode, so the file opens without cached meshes or results. To compute them, click the play icon on each block (or right-click it and choose Run); downstream blocks then rebuild. To go back to automatic updates, right-click the block and clear Manual Run Mode.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
