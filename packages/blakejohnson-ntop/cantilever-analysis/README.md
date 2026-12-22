# Cantilever Analysis

**Built with AI assistance (Claude Opus 5.5).**

A steel cantilever beam under two tip loads, solved with linear static FEA and checked against beam theory.

![Cantilever Analysis](cover.gif)

## About

A steel cantilever beam under two tip loads, solved with linear static FEA and checked against beam theory.

The beam is a solid rectangular section of Width by Thickness, clamped at one end, with a vertical and a horizontal load at the free end. It is meshed with quadratic tetrahedra sized from the smaller section dimension, and solved in one load case.

The FEA's root bending stress and tip displacement are compared with the closed-form Euler-Bernoulli values for biaxial bending. The root stress is read just outside the clamped end, where the corners of the fixed face no longer affect it, and scaled back to the root. The setup follows the DAKOTA cantilever benchmark.

Validate blocks keep the inputs in range, the root stress below yield and the tip displacement below its limit.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Width | real | Beam cross-section width along X (DAKOTA design variable w). Min: 1.0 in / Default: 2.5 in / Max: 4.0 in |
| Thickness | real | Beam cross-section thickness along Y, the bending direction of the vertical load (DAKOTA design variable t). Min: 1.0 in / Default: 3.0 in / Max: 4.0 in |
| Beam Length | real | Cantilever length along Z, fixed by the DAKOTA benchmark. Keep it at least 10 times the larger cross-section dimension so beam theory holds. Min: 50 in / Default: 100 in / Max: 200 in |
| Young's Modulus | real | Elastic modulus of steel. DAKOTA uncertain variable E, normal with mean 2.9e7 psi and std dev 1.45e6 psi; the range is mean +/- 3 std dev. Min: 2.465e7 psi / Default: 2.9e7 psi / Max: 3.335e7 psi |
| Poisson's Ratio | real | Poisson ratio of steel. Must stay below 0.5 for a stable isotropic material. Min: 0.0 / Default: 0.3 / Max: 0.49 |
| Material Density | real | Mass density of steel. No gravity load is applied, so it does not change the static result. Min: 0.05 lbm/in3 / Default: 0.284 lbm/in3 / Max: 0.5 lbm/in3 |
| Horizontal Tip Load | real | Total tip load magnitude, applied in -X. DAKOTA uncertain variable X, normal with mean 500 lbf and std dev 100 lbf; the range is mean +/- 3 std dev. Min: 200 lbf / Default: 500 lbf / Max: 800 lbf |
| Vertical Tip Load | real | Total tip load magnitude, applied in -Y. DAKOTA uncertain variable Y, normal with mean 1000 lbf and std dev 100 lbf; the range is mean +/- 3 std dev. Min: 700 lbf / Default: 1000 lbf / Max: 1300 lbf |
| Yield Strength | real | Yield strength of the steel, R in the DAKOTA benchmark. Root Bending Stress must stay below it. Min: 30000 psi / Default: 50000 psi / Max: 60000 psi |

## Use

1. Download `cantilever-analysis.ntop`.
2. Open it in nTop 6.5 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## Reloading meshes and results

**Unloaded to keep the download small.** The mesh block **Dual Contouring Surface Mesh** (section *FE Mesh*) is in Manual Run Mode, so the file opens without cached meshes or results. To compute them, click the play icon on each block (or right-click it and choose Run); downstream blocks then rebuild. To go back to automatic updates, right-click the block and clear Manual Run Mode.

## nTop version

Saved in nTop 6.5.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
