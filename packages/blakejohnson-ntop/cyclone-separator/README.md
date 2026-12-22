# Cyclone Separator

**Built with AI assistance (Claude Opus 5.5).**

A tangential-inlet cyclone using Stairmand-style high-efficiency proportions.

![Cyclone Separator](cover.gif)

## About

A tangential-inlet cyclone using Stairmand-style high-efficiency proportions.

Body diameter sets the barrel, cone, rectangular inlet, dust outlet, and inserted vortex finder. Wall Thickness controls the casing and ducts.

Lapple cut diameter estimates the particle size collected with 50 percent efficiency. Effective turns follow barrel plus half-cone residence length divided by inlet height. Shepherd-Lapple pressure drop uses 16 a b / De squared inlet velocity heads. These screening correlations assume steady dilute flow and do not replace testing or CFD.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Body Diameter | real | Inside barrel diameter; all principal proportions follow this dimension. Min: 100 mm / Default: 300 mm / Max: 800 mm |
| Inlet Velocity | real | Mean gas speed through the rectangular inlet. Min: 8 m/s / Default: 18 m/s / Max: 25 m/s |
| Particle Density | real | Density of the collected solid particles. Min: 800 kg/m^3 / Default: 2500 kg/m^3 / Max: 5000 kg/m^3 |
| Gas Density | real | Operating gas density. Min: 0.6 kg/m^3 / Default: 1.2 kg/m^3 / Max: 2 kg/m^3 |
| Gas Viscosity | real | Operating dynamic gas viscosity. Min: 1.2e-05 Pa*s / Default: 1.8e-05 Pa*s / Max: 3e-05 Pa*s |
| Wall Thickness | real | Radial wall thickness and endplate thickness. Min: 1 mm / Default: 3 mm / Max: 8 mm |

## Use

1. Download `cyclone-separator.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
