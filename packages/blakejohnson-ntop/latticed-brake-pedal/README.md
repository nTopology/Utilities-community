# Latticed Brake Pedal

**Built with AI assistance (Claude Opus 5.5).**

A brake pedal whose web is a lattice sized by its own stress field.

![Latticed Brake Pedal](cover.gif)

## About

A brake pedal whose web is a lattice sized by its own stress field

The pedal is built as implicit geometry: an arm of tangent lines and arcs around a pivot hub and a link boss, sweeping up into a crowned foot pad. A window through the arm leaves a solid frame and a central web.

A linear static analysis of the solid pedal, with the foot load on the pad and both bores fixed, gives a von Mises stress field. The stress is mapped to a strut diameter between Strut Diameter Min and Strut Diameter Max, reaching the maximum at a set fraction of the material yield strength.

A body centered cubic lattice laid out along the pocket walls fills the web with those struts. It is trimmed to the web and blended into the frame.

Validate blocks check the input ranges, the web and strut sizes against the arm, and the walls left around both bores.

## Inputs

| Name | Type | Notes |
|---|---|---|
| Foot Load | real | Total foot load on the pad top surface, acting in -Z. Min: 500 N / Default: 1000 N / Max: 2000 N |
| Arm Thickness | real | Overall thickness of the pedal arm across its width. Min: 10 mm / Default: 12.5 mm / Max: 16 mm |
| Web Thickness | real | Thickness of the central web that the lattice fills. It must be less than Arm Thickness. Min: 5 mm / Default: 7.5 mm / Max: 10 mm |
| Pivot Bore Radius | real | Radius of the main pivot bore at the origin. The pocket wall around it follows at Hub Wall Thickness. Min: 7 mm / Default: 10 mm / Max: 12 mm |
| Link Bore Radius | real | Radius of the push-rod link bore. Min: 3 mm / Default: 5 mm / Max: 7 mm |
| Pad Thickness | real | Thickness of the foot pad shell. Min: 3 mm / Default: 5 mm / Max: 8 mm |
| Strut Diameter Min | real | Smallest lattice strut diameter, used where stress is lowest. Min: 0.5 mm / Default: 0.85 mm / Max: 1.5 mm |
| Strut Diameter Max | real | Largest lattice strut diameter, used where stress reaches Stress Ramp Max. Min: 3 mm / Default: 4.5 mm / Max: 6 mm |
| Lattice Cells Along Arm | integer | Number of lattice cells along the pocket. The pocket depth always carries 4 cells and the web thickness 1. Min: 15 / Default: 25 / Max: 35 |
| Lattice Blend Radius | real | Fillet radius where the lattice struts merge into the solid frame. Min: 0.5 mm / Default: 1 mm / Max: 2 mm |

## Use

1. Download `latticed-brake-pedal.ntop`.
2. Open it in nTop 6.5 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## Reloading meshes and results

**Unloaded to keep the download small.** The mesh block **Design Space Surface Mesh** (section *FE Model and Boundary Conditions*) is in Manual Run Mode, so the file opens without cached meshes or results. To compute them, click the play icon on each block (or right-click it and choose Run); downstream blocks then rebuild. To go back to automatic updates, right-click the block and clear Manual Run Mode. The lattice is sized from the stress result, so the final latticed pedal appears once that chain has run (several minutes, depending on your machine).

## nTop version

Saved in nTop 6.5.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
