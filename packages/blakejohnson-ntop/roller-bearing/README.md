# Roller Bearing

**Built with AI assistance (Claude Opus 5.5).**

A parametric single-row toroidal roller bearing with crowned rollers and a windowed cage.

![Roller Bearing](cover.gif)

## About

A parametric single-row toroidal roller bearing with crowned rollers and a windowed cage.

Circular-arc raceway profiles and roller crowns share the same curvature radius. Bearing envelope and roller pitch determine the available rolling-element size.

The cage follows roller length and diameter, with repeated pockets, bridge windows and lubrication holes. Geometric guards check ring walls, cage bridges and assembly clearances.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Bore Diameter | real | Shaft bore diameter; inner raceway and roller pitch follow the bearing envelope. Min: 90 mm / Default: 100 mm / Max: 110 mm |
| Outer Diameter | real | Housing outside diameter; ring walls and available radial space follow this envelope. Min: 170 mm / Default: 180 mm / Max: 195 mm |
| Width | real | Axial width of both rings; roller length, cage rails and end margins follow this dimension. Min: 40 mm / Default: 46 mm / Max: 52 mm |
| Roller Count | real | Whole number of equally spaced rollers; roller diameter adapts to the resulting pitch. Min: 14 / Default: 16 / Max: 20 |
| Roller Length Ratio | real | Roller length divided by bearing width; the default gives a 25.76 mm roller at 46 mm width. Min: 0.5 / Default: 0.56 / Max: 0.65 |
| Raceway Profile Radius | real | Circular-arc radius shared by the roller crown and both raceway profiles. Min: 220 mm / Default: 265 mm / Max: 320 mm |
| Roller Packing Factor | real | Roller diameter divided by its pitch chord, capped at 60 percent of the available radial space. Min: 0.68 / Default: 0.75 / Max: 0.8 |
| Radial Clearance | real | Nominal radial gap at each roller/raceway interface in the bearing midplane; this is a geometric gap, not a catalogue clearance class. Min: 0.05 mm / Default: 0.1 mm / Max: 0.2 mm |
| Cage Thickness Ratio | real | Cage radial thickness divided by roller diameter; the cage remains centered on the roller pitch. Min: 0.16 / Default: 0.2 / Max: 0.25 |

## Use

1. Download `roller-bearing.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
