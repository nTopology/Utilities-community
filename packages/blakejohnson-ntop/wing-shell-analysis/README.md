# Wing Shell Analysis

**Built with AI assistance (Claude Opus 5.5).**

A static shell analysis of a cranked half wing carrying its cruise lift and drag.

![Wing Shell Analysis](cover.gif)

## About

A static shell analysis of a cranked half wing carrying its cruise lift and drag.

Three spars and the ribs between them are flat panels placed by chord fraction and rib-bay count. Each panel is meshed on its own and the meshes are welded together. The skin is remeshed onto the structure's edge nodes so that skin and structure share nodes.

Lift and drag come from finite-wing estimates: CL from the lift-curve slope at the angle of attack, and CD from CD0 plus induced drag. Both are applied as a traction on the skin, with the root clamped. Skin, spar and rib thicknesses are set separately, and the material is 7075-T6 aluminum.

The wing shape is fixed (Wing Shape section); the inputs set the structure inside it, the shell thicknesses and the flight condition.

Four checks: an Input Range Check (Error) and three Warnings, a Stress Check against the 73 ksi yield of 7075-T6, a Deflection Check at 10% of the semi-span, and a Load Balance Check that compares the root reaction with the computed lift. The defaults pass all four; thin skins and webs, high angles of attack and high speeds push the design past yield.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Front Spar Chord Fraction | real | Front spar position as a fraction of the local chord. Min: 0.10 / Default: 0.15 / Max: 0.25 |
| Mid Spar Chord Fraction | real | Mid spar position as a fraction of the local chord. Runs from the root to the crank. Min: 0.35 / Default: 0.5 / Max: 0.55 |
| Aft Spar Chord Fraction | real | Aft spar position as a fraction of the local chord. Min: 0.65 / Default: 0.85 / Max: 0.90 |
| Inboard Rib Bays | integer | Rib bays from the root to the crank. Min: 1 / Default: 4 / Max: 6 |
| Outboard Rib Bays | integer | Rib bays from the crank to the tip rib. Min: 3 / Default: 6 / Max: 12 |
| Tip Rib Offset from the Tip | real | Distance from the tip to the last rib. Min: 6 in / Default: 12 in / Max: 24 in |
| Skin Thickness | real | Shell thickness of the skin. Min: 0.05 in / Default: 0.1 in / Max: 0.25 in |
| Rib Web Thickness | real | Shell thickness of the rib webs. Min: 0.05 in / Default: 0.15 in / Max: 0.25 in |
| Spar Web Thickness | real | Shell thickness of the spar webs. Min: 0.1 in / Default: 0.25 in / Max: 0.5 in |
| True Airspeed | real | Cruise true airspeed, in in/s (9840 in/s is about 820 ft/s, Mach 0.79 at 20,000 ft). Min: 3600 in/s / Default: 9840 in/s / Max: 10600 in/s |
| Angle of Attack | real | Wing angle of attack. Min: 0 deg / Default: 6 deg / Max: 10 deg |

## Use

1. Download `wing-shell-analysis.ntop`.
2. Open it in nTop 6.5 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## Reloading meshes and results

**Unloaded to keep the download small.** The mesh block **Skin Tessellation** (section *Skin and FE Mesh*) is in Manual Run Mode, so the file opens without cached meshes or results. To compute them, click the play icon on each block (or right-click it and choose Run); downstream blocks then rebuild. To go back to automatic updates, right-click the block and clear Manual Run Mode.

## nTop version

Saved in nTop 6.5.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
