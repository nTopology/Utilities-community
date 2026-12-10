# Passenger Car

**Built with AI assistance (Claude Opus 5.5).**

A simplified passenger car for wind-tunnel testing, sized and shaped from a few overall dimensions.

![Passenger Car](cover.gif)

## About

A simplified passenger car for wind-tunnel testing, sized and shaped from a few overall dimensions

The body is the intersection of three extruded views: a side profile, a plan outline and a cross-section whose sides lean inward above the shoulder. A rounded blend on that intersection forms the edge radii. Windshield, rear window and diffuser angles set the roofline and the underbody.

Wheel arches are cut on both sides of the body, and the wheels are rounded cylinders sized by Wheel Diameter. Every dimension is full-size, and Model Scale shrinks the finished car to wind-tunnel size.

Validate blocks keep a minimum roof length and stop the wheel arches from breaking through the bumpers or fenders.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Overall Length | real | Bumper-to-bumper length of the full-size car. The length not taken by Wheelbase is split 44:56 between the front and rear overhangs. Min: 4300 mm / Default: 4610 mm / Max: 5200 mm |
| Wheelbase | real | Distance between the front and rear axles. Min: 2400 mm / Default: 2790 mm / Max: 3100 mm |
| Overall Width | real | Body width at its widest point, excluding the wheels. The tires sit just inside it. Min: 1600 mm / Default: 1790 mm / Max: 2000 mm |
| Overall Height | real | Ground to roof crown. Hood, shoulder, window line and deck heights are fixed fractions of it. Min: 1250 mm / Default: 1415 mm / Max: 1700 mm |
| Ground Clearance | real | Height of the flat underbody above the ground. Min: 100 mm / Default: 160 mm / Max: 250 mm |
| Wheel Diameter | real | Outside diameter of the tires. Arch radius and tire width follow from it. Min: 550 mm / Default: 635 mm / Max: 800 mm |
| Windshield Angle | real | Windshield slope, measured from horizontal. A lower angle lays the glass back and shortens the roof. Min: 20 deg / Default: 28 deg / Max: 40 deg |
| Rear Window Angle | real | Rear window slope, measured from horizontal. Low angles give a fastback, high angles a notchback. Min: 12 deg / Default: 17 deg / Max: 35 deg |
| Diffuser Angle | real | Upsweep of the underbody behind the rear wheels, measured from horizontal. Min: 0 deg / Default: 6 deg / Max: 12 deg |

## Use

1. Download `passenger-car.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
