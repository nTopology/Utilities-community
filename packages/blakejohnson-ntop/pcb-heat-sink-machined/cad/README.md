# CAD export scripts

Optional. These scripts build a STEP file of the part from the notebook's own inputs, using [CadQuery](https://github.com/CadQuery/cadquery) (OpenCascade kernel). The notebook's CAD export section calls them through a Run Command block and imports the result back for comparison.

## Setup

1. Install Python 3.10 to 3.12, then `pip install cadquery`.
2. If that Python is not on PATH, edit the `PY=` line in `run_cad.bat` to point at it.
3. In the notebook, set **CAD Folder** to the full path of this folder.
4. Press Run on **Run CAD Export**, then on **CAD Part**. nTop asks you to trust the Run Command block the first time.

The STEP file is written next to `make_cad.py`. You can also run the script by hand; see the docstring at the top of `make_cad.py` for the arguments.

## How close the CAD is to nTop

nTop's smooth blends become constant-radius fillets in the CAD. Where a fillet does not fit, the script leaves the edge sharp and says so in its log. Expect volume and mass to agree to about 1%.

## Files

- `make_cad.py`: the part builders (`heatsink`, `bracket`).
- `run_cad.bat`: the launcher the Run Command block calls.

## Third-party software

CadQuery and its OCP binding are Apache-2.0; OpenCascade is LGPL-2.1 with the OCCT exception. None of it is included here: install it yourself with pip. The scripts in this folder are MIT, like the rest of the package.
