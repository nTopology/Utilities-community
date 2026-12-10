# Generator Turbine Blade

**Built with AI assistance (Claude Opus 5.5).**

A cooled turbine rotor blade with its platform, shank and fir-tree root.

![Generator Turbine Blade](cover.gif)

## About

A cooled turbine rotor blade with its platform, shank and fir-tree root.

The airfoil is a stack of NACA 4-digit sections. Chord, stagger, thickness and leading-edge position blend linearly from root to tip, so the difference between root and tip stagger sets the blade twist.

Inside, a cooling cavity sits one wall thickness in from the airfoil surface. Three ribs divide it into passages, angled turbulator strips line the passage walls, and a row of pins bridges the trailing edge. Feed passages carry the cavity down through the shank and root to bring in cooling air.

The blade sits on a rectangular platform above a shank and a fir-tree root, with a set number of lobes on each side. An input range check flags any input outside the range given in its description.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Blade Tip Height | real | Radial height of the blade tip above the base origin. Min: 120 mm / Default: 230 mm / Max: 400 mm |
| Root Chord | real | Airfoil chord length at the root. Min: 130 mm / Default: 200 mm / Max: 300 mm |
| Tip Chord | real | Airfoil chord length at the tip. Min: 130 mm / Default: 210 mm / Max: 300 mm |
| Root Stagger | real | Stagger angle of the root section, measured from the axial direction. Min: -30 deg / Default: -11.3 deg / Max: 0 deg |
| Tip Stagger | real | Stagger angle of the tip section. The difference from Root Stagger sets the blade twist. Min: -35 deg / Default: -15 deg / Max: 0 deg |
| Max Camber | real | Maximum camber of the airfoil as a fraction of chord. Min: 0.05 / Default: 0.17 / Max: 0.25 |
| Root Thickness Ratio | real | Maximum airfoil thickness at the root as a fraction of chord. The tip ratio is in Additional Parameters. Min: 0.12 / Default: 0.21 / Max: 0.3 |
| Wall Thickness | real | Thickness of the airfoil wall around the internal cooling cavity. Min: 1 mm / Default: 2 mm / Max: 5 mm |
| Pin Spacing | real | Distance between the trailing-edge cooling pins. Min: 5 mm / Default: 10 mm / Max: 25 mm |
| Turb Spacing | real | Distance between the turbulator strips on the cavity walls. Min: 4 mm / Default: 10 mm / Max: 25 mm |
| Turbulator Angle | real | Angle of the turbulator strips on the cavity walls. Min: 20 deg / Default: 45 deg / Max: 70 deg |
| Lobe Count | real | Number of lobes on each side of the fir-tree root. Whole numbers only. Min: 2 / Default: 3 / Max: 5 |

## Use

1. Download `generator-turbine-blade.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
