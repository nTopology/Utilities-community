# Acoustic Liner

**Built with AI assistance (Claude Opus 5.5).**

A perforated acoustic liner panel for an aircraft engine nacelle, built as one printable solid.

![Acoustic Liner](cover.gif)

## About

A perforated acoustic liner panel for an aircraft engine nacelle, built as one printable solid.

A backplate, perimeter walls and divider walls split the panel into cavities. A Schwarz P sheet lattice fills them, and a perforated facesheet closes the top. The lattice is the surface cos x + cos y + cos z = levelset, thickened to TPMS Wall Thickness, with the levelset varying linearly from the backplate to the facesheet.

The facesheet holes are placed separately over the two channels of the lattice, endo and exo, so each set opens into its own channel.

Checks flag walls and holes too thin to print, holes that do not fit their channel, and a liner deeper than the space allowed.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Panel Length | real | Overall size along the flow direction (X). 508 mm is the ASCENT 079 grazing flow panel; raise it toward a full nacelle segment. Longer panels add cavities and treated area, which raises attenuation. Min: 63.5 mm / Default: 508 mm / Max: 2000 mm |
| Panel Depth | real | Total thickness including facesheet and backplate (Z). Deeper liners tune to lower frequencies; shallow liners favour high frequencies. Capped at Maximum Liner Depth to fit a thin nacelle wall. Min: 12.7 mm / Default: 25.4 mm / Max: 38.1 mm |
| Divider Spacing | real | Pitch of the divider walls, giving square cavities of this size (25.4 mm in the tested panel). It should stay well below the acoustic wavelength so sound cannot travel sideways inside the liner. Min: 25.4 mm / Default: 25.4 mm / Max: 50.8 mm |
| Unit Cell Size xy | real | Target Schwarz P period in X and Y. It is snapped to a whole number of cells per cavity (Snapped Cell Size XY). Larger cells give larger bulbs and necks, lower resonances and more room for perforations. Min: 8.4 mm / Default: 8.5 mm / Max: 15.5 mm |
| Unit Cell Size z | real | Target Schwarz P period through the depth. It is snapped to a whole number of cells in the core depth (Snapped Cell Size Z). Fewer, taller cells give longer channels and lower tuning; more cells add resonances. Min: 4.5 mm / Default: 8.5 mm / Max: 19.0 mm |
| TPMS Wall Thickness | real | Thickness of the lattice sheet. Thicker walls displace air and shift the resonances upward, and add stiffness and weight. 0.3 mm is the printable minimum; 0.4 and 0.6 mm were printed. Min: 0.3 mm / Default: 0.6 mm / Max: 0.7 mm |
| Levelset at Facesheet | real | Iso-value of cos x + cos y + cos z at the facesheet. Positive values enlarge the endo bulbs and necks and shrink the exo channels; zero splits the air volume equally. It also sets the endo neck size available to the endo perforations. Min: -0.15 / Default: 0.2 / Max: 0.3 |
| Levelset at Backplate | real | Iso-value at the backplate. Set it different from the facesheet value to grade the endo to exo volume split through the depth, giving each cell layer its own response. Min: -0.3 / Default: 0.2 / Max: 0.3 |
| Endo Perforation Diameter | real | Diameter of the holes that open into the endo bulbs. Smaller holes raise acoustic resistance and widen the absorption band. Resin prints came out 10 to 14 percent undersize, so oversize the value to hit a target. Min: 0.6 mm / Default: 0.8 mm / Max: 0.8 mm |
| Exo Perforation Diameter | real | Diameter of the holes that open into the exo channels. With the exo hole count it is the strongest lever on Schwarz P absorption, because the endo opening is limited by the neck. Min: 0.6 mm / Default: 0.8 mm / Max: 1.0 mm |

## Use

1. Download `acoustic-liner.ntop`.
2. Open it in nTop 6.4 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.4.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
