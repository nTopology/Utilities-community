# Optimized Bracket

**Built with AI assistance (Claude Opus 5.5).**

A two-arm clevis bracket, topology optimized for stiffness under three load cases.

![Optimized Bracket](cover.gif)

## About

A two-arm clevis bracket, topology optimized for stiffness under three load cases.

The design space is built from parameters: a central boss with a main bore, a long left arm and a shorter right arm angled up, each ending in a clevis with a pin hole, and a pocketed web with a small hole boss. The plate is symmetric about its mid-plane.

Half of the design space is meshed and mirrored into an FE model. The pin holes are fixed, and each load case puts one force on the main bore and one on the small hole. The optimization minimizes the summed compliance of the three cases within Target Volume Percent of the design space volume, under a mid-plane symmetry constraint.

The density result is cut at Density Threshold, smoothed, and joined to the solid frame and small hole boss. A change to the geometry or to Target Volume Percent re-runs the mesh and the optimization, which takes about a minute.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Left Arm Length | real | Distance from the boss axis to the left clevis pin axis, along -X. Min: 160 mm / Default: 200 mm / Max: 240 mm |
| Right Arm Length | real | Distance from the boss axis to the right clevis pin axis. Right Arm Length - Clevis Slot Depth - Boss Outer Radius must leave room for the right pocket (Right Pocket Check). Min: 95 mm / Default: 100 mm / Max: 130 mm |
| Right Arm Angle | real | Angle of the right arm above the +X axis. Min: 20 deg / Default: 35 deg / Max: 50 deg |
| Boss Outer Radius | real | Outer radius of the central boss. Min: 28 mm / Default: 31 mm / Max: 35 mm |
| Plate Thickness | real | Total thickness of the bracket plate along Z. Min: 26 mm / Default: 32 mm / Max: 40 mm |
| Web Thickness | real | Thickness of the web left between the two pockets; the pockets are (Plate - Web) / 2 deep. Min: 14 mm / Default: 20 mm / Max: 24 mm |
| Pin Hole Radius | real | Radius of the clevis pin holes; these four hole surfaces are the fixed supports. Min: 7 mm / Default: 10 mm / Max: 13 mm |
| Clevis Slot Depth | real | Distance from each pin axis to the floor of its clevis slot. Min: 26 mm / Default: 30 mm / Max: 34 mm |
| Target Volume Percent | real | Volume constraint: the optimized part may use at most this percentage of the design space volume. Min: 25 / Default: 40 / Max: 60 |
| Density Threshold | real | Density iso-value (0 to 1) at which the optimized density field is cut into a body. Min: 0.3 / Default: 0.5 / Max: 0.7 |

## Use

1. Download `optimized-bracket.ntop`.
2. Open it in nTop 6.5 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## Reloading meshes and results

**Unloaded to keep the download small.** The mesh block **Half Surface Mesh** (section *FE Model and Boundary Conditions*) is in Manual Run Mode, so the file opens without cached meshes or results. To compute them, click the play icon on each block (or right-click it and choose Run); downstream blocks then rebuild. To go back to automatic updates, right-click the block and clear Manual Run Mode. The optimized bracket comes from the topology optimization, so the final part appears once that chain has run (several minutes, depending on your machine).

## nTop version

Saved in nTop 6.5.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
