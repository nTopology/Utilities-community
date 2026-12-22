# Helical Spring

**Built with AI assistance (Claude Opus 5.5).**

A helical compression spring with closed-and-ground ends, built as one closed-form field, with its rate and stress.

![Helical Spring](cover.gif)

## About

A helical compression spring with closed-and-ground ends, built as one closed-form field, with its rate and stress.

The wire centerline rises one wire diameter over a dead turn at each end, and the active turns share the rest of the free length. Height is piecewise linear in turns, so each point is mapped back to its nearest wire pass in closed form, and the ends are cut flat.

Spring rate, solid height and the Wahl-corrected shear stress at solid follow the standard spring-design formulas. Validate blocks keep the spring index coilable, the stress at solid under the allowable, the free length short enough not to buckle, and the coils open.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Wire Diameter | real | Wire diameter, d. Min: 1.7 mm / Default: 2 mm / Max: 2.6 mm |
| Mean Coil Diameter | real | Spring diameter, D, measured to the wire center. Min: 17 mm / Default: 20 mm / Max: 24 mm |
| Active Coils | real | n, the coils that deflect. Min: 7 / Default: 8 / Max: 14 |
| Free Length | real | L0, unloaded, from ground end to ground end. Min: 35 mm / Default: 50 mm / Max: 60 mm |
| Allowable Shear Stress | real | Allowable shear stress at solid height, about 0.45 of the ultimate for music wire. Min: 600 MPa / Default: 800 MPa / Max: 1000 MPa |

## Use

1. Download `helical-spring.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
