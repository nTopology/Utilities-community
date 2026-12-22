# Part Scan and Rebuild

**Built with AI assistance (Claude Opus 5.5).**

A legacy bracket assembly, rebuilt from a 3D scan as one printed part.

![Part Scan and Rebuild](cover.png)

## About

A legacy bracket assembly, rebuilt from a 3D scan as one printed part.

The scan is imported as a mesh and turned into an implicit body. An LLM is leveraged, through the nTop Notebook API, to rebuild the geometry into a parametric model. Parameters can be checked and edited through more precise physical measurements.

The rebuild is compared with the scan within a deviation tolerance.  Mass and volume are compared.

The CAD Export section writes a STEP file of the part from the same inputs with an external script, then imports it back for comparison.

## Use

1. Download `part-scan-and-rebuild.ntop` and the other files in this package, and keep them together.
2. Open it in nTop 6.5 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## Reloading meshes and results

**Unloaded to keep the download small.** The blocks **Run CAD Export** (section *Rebuild Exported to STEP*), **CAD Part** (section *Rebuild Exported to STEP*) are in Manual Run Mode, so the file opens without cached meshes or results. To compute them, click the play icon on each block (or right-click it and choose Run); downstream blocks then rebuild. To go back to automatic updates, right-click the block and clear Manual Run Mode.

## External files

`legacy-bracket-scan.stl` is a synthetic scan, generated from a nominal bracket with added noise, pits, holes and stray fragments. The notebook opens with the scan already imported. To re-import it or use your own scan, set the scan file input to the full path of the STL.

### Optional STEP export

The CAD export section writes a STEP file with the Python script in `cad/` (CadQuery) and imports it back for comparison. It is off by default: both blocks are in Manual Run Mode, and nothing runs until you press Run. To use it:

1. Install Python 3.10 to 3.12 and CadQuery (`pip install cadquery`), and edit the `PY=` line in `cad/run_cad.bat` if Python is not on PATH.
2. Set the **CAD Folder** input to the full path of the `cad` folder.
3. Run **Run CAD Export**, then **CAD Part**. nTop asks you to trust the Run Command block the first time.

## Files

- [part-scan-and-rebuild.ntop](part-scan-and-rebuild.ntop): the notebook
- [legacy-bracket-scan.stl](legacy-bracket-scan.stl)
- [cad/make_cad.py](cad/make_cad.py)
- [cad/run_cad.bat](cad/run_cad.bat)
- [cad/README.md](cad/README.md)

## nTop version

Saved in nTop 6.5.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
