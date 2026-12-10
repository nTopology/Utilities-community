# Joukowski Airfoil

**Built with AI assistance (Claude Opus 5.5).**

A Joukowski airfoil built from closed-form complex math, with lift, its gradient, and ideal-flow fields.

![Joukowski Airfoil](cover.gif)

## About

A Joukowski airfoil built from closed-form complex math, with lift, its gradient, and ideal-flow fields.

The airfoil is the image of a circle under z = ζ + b²/ζ. The circle center sets thickness (x) and camber (y), and the circle passes through ζ = b, which becomes the sharp trailing edge. Each point is mapped back to the circle plane by solving the quadratic, so the airfoil is an exact level set, extruded to the span.

Lift per unit span comes from the Kutta-Joukowski theorem with the Kutta condition. Its gradient with respect to the circle center is built by forward-mode differentiation, one tangent block per lift block. One projected gradient-ascent step gives the next circle center, clamped to a bounding box.

The velocity and pressure-coefficient fields come from ideal flow past the circle, carried to the airfoil plane through the map derivative. View them with the Field Viewer.

Lengths are in multiples of Unit Length (25 mm), so the default chord is about 100 mm. Lift and the fields are nondimensional.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Circle Center x | real | μx, the circle center x in units of Unit Length. Sets thickness: more negative is thicker. Min: -0.3 / Default: -0.1 / Max: -0.05 |
| Circle Center y | real | μy, the circle center y in units of Unit Length. Sets camber. Min: -0.15 / Default: 0.1 / Max: 0.15 |
| Joukowski Constant | real | b, the map constant in units of Unit Length. The chord is about 4b. Min: 0.5 / Default: 1 / Max: 2 |
| Angle of Attack | real | α, the free-stream angle. Min: -10 deg / Default: 4 deg / Max: 12 deg |
| Fluid Density | real | ρ, nondimensional. Scales lift only. Min: 0.5 / Default: 1 / Max: 2 |
| Free-Stream Speed | real | U, nondimensional. Lift scales with U². Min: 0.5 / Default: 1 / Max: 2 |
| Span | real | Extrusion length in z, in units of Unit Length. Min: 1 / Default: 2 / Max: 6 |

## Use

1. Download `joukowski-airfoil.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
