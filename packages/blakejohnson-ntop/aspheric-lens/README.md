# Aspheric Lens

**Built with AI assistance (Claude Opus 5.5).**

A plano-aspheric lens with a conic front surface and a quartic sag correction.

![Aspheric Lens](cover.gif)

## About

A plano-aspheric lens with a conic front surface and a quartic sag correction.

The aperture, vertex radius, conic constant, and quartic edge sag define the optical surface. A plane closes the rear face. The quartic coefficient is derived from the requested edge correction.

Effective focal length uses the paraxial lensmaker relation in air, f = R/(n - 1). It describes small-angle focusing at the supplied refractive index; the notebook does not predict aberrations or optical manufacturing tolerances.

Conic-domain and minimum-edge-thickness checks flag combinations that cannot form the intended lens.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Aperture Diameter | real | Clear circular aperture diameter. Min: 20 mm / Default: 40 mm / Max: 60 mm |
| Vertex Radius | real | Positive vertex radius of the convex aspheric face. Min: 40 mm / Default: 60 mm / Max: 150 mm |
| Center Thickness | real | Axial glass thickness at the optical axis. Min: 4 mm / Default: 8 mm / Max: 15 mm |
| Conic Constant | real | Zero is spherical; minus one is parabolic. Min: -2 / Default: -1 / Max: 0 |
| Quartic Edge Sag | real | Positive fourth-order sag contribution at the aperture rim. Min: 0 mm / Default: 0.2 mm / Max: 1 mm |
| Refractive Index | real | Material refractive index at the wavelength of interest. Min: 1.4 / Default: 1.52 / Max: 1.8 |
| Minimum Edge Thickness | real | Required minimum glass thickness at the rim. Min: 0.5 mm / Default: 1 mm / Max: 2 mm |

## Use

1. Download `aspheric-lens.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
