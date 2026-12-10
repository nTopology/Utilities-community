# PCB Heat Sink (Additive)

**Built with AI assistance (Claude Opus 5.5).**

A printed AlSi10Mg pin-fin heat sink for a fan-cooled circuit board, with the fan duct printed as part of the same piece.

![PCB Heat Sink (Additive)](cover.png)

## About

A printed AlSi10Mg pin-fin heat sink for a fan-cooled circuit board, with the fan duct printed as part of the same piece.

The board comes from a CSV. The first row sets the board size, and each row after it is a chip with its location, size, power and max case temperature. A pedestal drops from the base to every chip, and each chip's limit sets how hot the base may run.

Several design candidates with different pin spacing parameters are considered, and the best option is selected

Checks confirm that the pins print, the gaps clear powder and the duct needs no supports.

An error is shown if the design is unable to keep chips under their temperature limits.

A thermal FEA is performed to validate  the result.

The final printed part is meshed for output to additive manufacturing.

## Use

1. Download `pcb-heat-sink-additive.ntop` and the other files in this package, and keep them together.
2. Open it in nTop 6.5 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## Reloading meshes and results

**Unloaded to keep the download small.** The blocks **Validation Surface Mesh** (section *Validation Mesh*), **Mesh to Manuf** (section *Mesh Export*) are in Manual Run Mode, so the file opens without cached meshes or results. To compute them, click the play icon on each block (or right-click it and choose Run); downstream blocks then rebuild. To go back to automatic updates, right-click the block and clear Manual Run Mode.

## External files

The notebook reads the board from a CSV: the first row is the board, each following row a chip with its location, size, power and maximum case temperature. The included `pcb-components.csv` is the example board. The file opens with that board already loaded. To use a different board, set the board file input to the full path of your CSV (nTop does not resolve paths relative to the notebook).

## Files

- [pcb-heat-sink-additive.ntop](pcb-heat-sink-additive.ntop): the notebook
- [pcb-components.csv](pcb-components.csv)

## nTop version

Saved in nTop 6.5.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
