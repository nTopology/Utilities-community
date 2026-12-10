# PCB Heat Sink (Machined)

**Built with AI assistance (Claude Opus 5.5).**

An automatically-designed 6061 plate-fin heat sink for a fan-cooled circuit board, with a bent-sheet bracket that holds the fans.

![PCB Heat Sink (Machined)](cover.png)

## About

An automatically-designed 6061 plate-fin heat sink for a fan-cooled circuit board, with a bent-sheet bracket that holds the fans.

The board comes from a CSV. The first row sets the board size, and each row after it is a chip with its location, size, power and max case temperature. A pedestal drops from the base to every chip, and each chip's limit sets how hot the base may run.

Several design candidates with different fin spacing parameters are considered, and the best option is selected.

Fin spacing is based on a table of available end mills.

An error is raised when no design can achieve temperatures lower than the chip limits.

A thermal conduction FEA checks the result; connect Validation Body to Validation Surface Mesh to run it.

The heat sink exports to STEP for manufacturing.

## Use

1. Download `pcb-heat-sink-machined.ntop` and the other files in this package, and keep them together.
2. Open it in nTop 6.5 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## Reloading meshes and results

**Unloaded to keep the download small.** The blocks **Validation Surface Mesh** (section *Validation Mesh*), **Run CAD Export** (section *CAD Export*), **CAD Part** (section *CAD Export*) are in Manual Run Mode, so the file opens without cached meshes or results. To compute them, click the play icon on each block (or right-click it and choose Run); downstream blocks then rebuild. To go back to automatic updates, right-click the block and clear Manual Run Mode.

## External files

The notebook reads the board from a CSV: the first row is the board, each following row a chip with its location, size, power and maximum case temperature. The included `pcb-components.csv` is the example board. The file opens with that board already loaded. To use a different board, set the board file input to the full path of your CSV (nTop does not resolve paths relative to the notebook).

`shop-end-mills.csv` lists the end mills available for the fin slots; set the end mill file input to its full path to change it.

### Optional STEP export

The CAD export section writes a STEP file with the Python script in `cad/` (CadQuery) and imports it back for comparison. It is off by default: both blocks are in Manual Run Mode, and nothing runs until you press Run. To use it:

1. Install Python 3.10 to 3.12 and CadQuery (`pip install cadquery`), and edit the `PY=` line in `cad/run_cad.bat` if Python is not on PATH.
2. Set the **CAD Folder** input to the full path of the `cad` folder.
3. Run **Run CAD Export**, then **CAD Part**. nTop asks you to trust the Run Command block the first time.

## Files

- [pcb-heat-sink-machined.ntop](pcb-heat-sink-machined.ntop): the notebook
- [pcb-components.csv](pcb-components.csv)
- [shop-end-mills.csv](shop-end-mills.csv)
- [cad/make_cad.py](cad/make_cad.py)
- [cad/run_cad.bat](cad/run_cad.bat)
- [cad/README.md](cad/README.md)

## nTop version

Saved in nTop 6.5.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
