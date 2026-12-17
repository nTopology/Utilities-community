---
name: ntop-automate
description: Use nTop Automate to run a saved notebook, try a parameter change and verify a batch of aircraft examples without changing the originals.
---

# Run a notebook with nTop Automate

Use a licensed installation with `ntopcl` on PATH. The examples were tested in 6.5.3. Work from a fresh directory when generating templates. The command reuses the template filenames.

1. Read the Inputs and Output in `model-index.json`. Resolve the notebook to an absolute path. To discover a changed schema use `ntopcl -t model.ntop`. Inspect `input_template.json` before supplying values.
2. Copy the input file. Retain exact field names, types and units. For the brake cutaway, 31.23 m is 31230 when the template specifies mm. For Gear travel, 1 is dimensionless.
3. Run `ntopcl -v 2 -j case.json model.ntop` and capture the exit code and log. Leave off the save flag to preserve the published notebook. For implicit output metadata, add `-o result.json`. Mesh lists may appear as null in output templates. Inspect the actual mesh in nTop.
4. Check the exit status, error lines and completion of the expected result. A success banner can accompany a failed import. If any block fails, locate the first error and fix the input or dependency before running a batch.
5. Check geometry at the default and changed settings. Build success verifies evaluation only. Record the nTop version, exact inputs and the measured result or observed state.

From the bundle root, `python verify.py` checks the original distribution. Use `python verify.py --build` for the 37 default cases and three supplied parameter examples. A hash mismatch is expected on an edited copy. Test that copy separately.
