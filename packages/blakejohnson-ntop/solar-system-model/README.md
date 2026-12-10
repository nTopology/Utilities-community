# Solar System Model

**Built with AI assistance (Claude Opus 5.5).**

The Sun and eight planets with a gravitational field and selectable Sun-planet Lagrange points.

![Solar System Model](cover.gif)

## About

The Sun and eight planets with a gravitational field and selectable Sun-planet Lagrange points.

Circular, coplanar orbits use JPL semi-major axes and gravitational parameters. Elapsed Years advances illustrative initial phases; this is not a dated ephemeris. Logarithmic display spacing and enlarged markers keep the system visible, while gravity is evaluated at physical coordinates.

Selected Planet chooses the partner for L1 through L5. These points use the circular two-body approximation: only the Sun and the selected planet determine their positions. The full gravitational field still includes all eight planets, so the markers are not equilibria of the full solar system.

The default viewer shows total log10 acceleration relative to 1 m/s^2. Planetary Gravity Viewer excludes the Sun to reveal weaker planetary structure. Softening regularizes the displayed field; the Lagrange equations use unsoftened point masses.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Elapsed Years | real | Elapsed Julian years from illustrative initial phases. Circular Kepler motion is computed natively. Min: 0 / Default: 0 / Max: 200 |
| Map Scale | real | Display radius = Map Scale times ln(1 + radius in AU). Min: 100 mm / Default: 180 mm / Max: 300 mm |
| View Radius AU | real | Physical radius of the field-viewing disk, in AU. Min: 2 / Default: 33 / Max: 40 |
| Softening AU | real | Plummer softening length in AU regularizes point-mass singularities. Min: 0.0001 / Default: 0.001 / Max: 0.01 |
| Orbit Stroke | real | Visual orbit-line radius. Min: 0.2 mm / Default: 0.45 mm / Max: 1 mm |
| Selected Planet | integer | Planet for the Sun-planet Lagrange points: 1 Mercury, 2 Venus, 3 Earth, 4 Mars, 5 Jupiter, 6 Saturn, 7 Uranus, 8 Neptune. The Lagrange points use a circular two-body approximation; the full gravity field keeps all planets. Min: 1 / Default: 5 / Max: 8 |
| Lagrange Marker Size | real | Visual size only: each Lagrange marker is a cone this tall and this wide at its base, with its tip on the Lagrange point. Inner-planet L1 and L2 may overlap their planet marker at full-system zoom; zoom in and reduce this size to inspect them. Min: 0.04 mm / Default: 8 mm / Max: 12 mm |

## Use

1. Download `solar-system-model.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
