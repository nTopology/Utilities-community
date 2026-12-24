# CanSat 2027 Starter: container and PocketQube

A starter model made from the CanSat 2027 Mission Guide (rev 1): a container that releases a 2P PocketQube,
which then opens its solar panels and magnetometer boom. Built with Claude Sonnet 5.6 and the nTop Notebook API.

**This is a starting point for learning, not a finished or PDR-ready design. Nothing has been built, weighed or tested.**
Your team still has to make and justify its own design choices, check the competition rules on reusing public material, and verify every limit against the current Mission Guide.
Not affiliated with or endorsed by the CanSat competition.

![Flight configuration](cover.png)

## Use

1. Download the folder.
2. Open `cansat-2027-starter.ntop` in nTop 6.6 (built on 6.6.2). Save a working copy.
3. Edit the named dimensions in section "01 Dimensions". The two "deploy" variables (0 to 1 mm) open the panels and boom.

Only some bodies are shown. On a GPU with 8 GB or less, do not show them all at once.

## What is inside

| File | Content |
|---|---|
| `cansat-2027-starter.ntop` | Geometry: one body per material and assembly |
| `cansat-2027-starter-static.ntop` | Static checks of the lid and chute disc, saved in manual run mode |
| `fe/` | The three meshes (`.bdf`) the static notebook reads |
| `scripts/` | Python scripts, see below |
| `media/` | 47 s flight animation (MP4 and web page), renders and a lid stress plot |

For the static notebook, point its three "mesh path" variables at the files in `fe/` (full path), then run it.
The stress results are from a simple linear check. They are an illustration, not a verification: run your own analysis.

The web page loads three.js from a CDN, so it needs a connection. Its motion is illustrative, not a simulation, and
the parachutes are not to scale.

## Scripts

Plain Python (needs NumPy; run from `scripts/`):

- `model.py`: named dimensions and parts, used by the others
- `check.py`: clashes and envelope; `bom.py`: parts list and mass estimate (`bom.csv`)
- `fe/lid_swing.py`: lid opening sweep (`python fe/lid_swing.py .`)
- `post.py`, `regions.py`: summarise result files you export from the static analysis

These need the **nTop Notebook API, a private beta**, and will not run without it: `build_cansat.py`, `dens.py`,
`fe_mesh.py`, `fe.py`. Set `HERE` at the top of each to your `scripts/` folder. The `.ntop` files open without the API.

## For your team to do

- Mass budget and centre of mass, weighed against the competition limits.
- Structural analysis of your own design, and drop, thermal and vibration tests.
- Confirm how the container chute attaches and that the exit works with it.
- A video that stays pointed north under a spinning chute: the hardest requirement, not solved here.

## License

MIT, see [LICENSE](LICENSE). The nTop name and logo shown in the media belong to nTop and are not covered by it.
The CanSat Mission Guide is not included.
