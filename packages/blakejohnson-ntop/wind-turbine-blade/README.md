# Wind Turbine Blade

**Built with AI assistance (Claude Opus 5.5).**

A twisted wind-turbine blade following the Betz ideal-rotor chord distribution.

![Wind Turbine Blade](cover.gif)

## About

A twisted wind-turbine blade following the Betz ideal-rotor chord distribution.

Tip-speed ratio, blade count, and design lift coefficient set chord and relative-flow angle along the span. Section pitch is flow angle minus Design Angle of Attack. A symmetric NACA four-digit thickness profile supplies the section geometry; its aerodynamic coefficients are supplied assumptions, not a computed airfoil polar.

The power coefficient estimate integrates the ideal axial-induction model over the active annulus and subtracts profile-drag work using an assumed drag coefficient of 0.012. It excludes wake rotation, finite-blade tip losses, stall, and generator losses. Tip Speed Limit is a user-defined operating constraint, not a structural certification.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Rotor Radius | real | Radius from the rotor axis to the blade tip. Min: 700 mm / Default: 1500 mm / Max: 3000 mm |
| Hub Radius Fraction | real | Inactive hub radius divided by rotor radius. Min: 0.15 / Default: 0.18 / Max: 0.3 |
| Tip Speed Ratio | real | Tip speed divided by the undisturbed design wind speed. Min: 4 / Default: 6 / Max: 9 |
| Blade Count | integer | Number of blades sharing the optimum annular loading. Min: 2 / Default: 3 / Max: 5 |
| Design Lift Coefficient | real | Assumed section lift coefficient at the design operating point. Min: 0.6 / Default: 1 / Max: 1.2 |
| Design Angle of Attack | real | Angle subtracted from local relative-flow angle to obtain section pitch. Min: 3 deg / Default: 6 deg / Max: 9 deg |
| Thickness Ratio | real | Maximum section thickness divided by chord. Min: 0.12 / Default: 0.16 / Max: 0.22 |
| Design Wind Speed | real | Undisturbed wind speed used for rotor speed and power estimates. Min: 5 m/s / Default: 10 m/s / Max: 15 m/s |
| Tip Speed Limit | real | Maximum allowed tip speed for this design study. Min: 50 m/s / Default: 80 m/s / Max: 100 m/s |

## Use

1. Download `wind-turbine-blade.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
