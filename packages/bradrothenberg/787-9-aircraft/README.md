# 787-9 aircraft in nTop

[Open the aircraft](787-9-aircraft.ntop) · [Build it from fields](examples/aircraft-fields.ntop) · [Explore the structure](airframe-structure.ntop) · [Agent guide](AGENTS.md)

![Three-quarter view of the 787-9 exterior rendered from the saved notebook meshes](cover.png)

**Start with [787-9-aircraft.ntop](787-9-aircraft.ntop).** Set **High lift** to **1** and watch the slats move forward while the flaps move aft. Expand **High lift devices** to inspect the inboard flap on the port side. Set **Gear travel** to **1** to lower the wheels. Return both values to **0** for the original pose.

The 37 notebooks work independently in nTop. Each contains its own geometry. Download just the notebook you want or get the whole package for the recipes, data, skills and checks. No external CAD, custom blocks or Python setup are needed to open the models. The tested version is **nTop 6.5.3**.

## Choose a starting point

| Notebook | Inputs and defaults | Output |
| --- | --- | --- |
| [Aircraft](787-9-aircraft.ntop) | High lift, Spoilers, Tail travel and Gear travel each start at 0. Use fractions from 0 to 1. | 76 mesh groups containing 267 exterior meshes |
| [Aircraft fields](examples/aircraft-fields.ntop) | Body radius 2.884 m, Tip rise 2.64 m, Thickness ratio 0.12, Pod spacing 9.905 m | Implicit union of seven simplified components |
| [Airframe structure](airframe-structure.ntop) | Separation 0 m. Try 2 m. | 30 mesh groups, including covers, ribs and spars |
| [Wing rib](examples/wing-rib.ntop) | Web thickness 11 mm. Forward, Centre and Aft radii of 190, 250 and 200 mm. | One perforated implicit web |
| [Implicit bodies](bodies) and [systems](systems) | Clearance 0 mm, Aft limit 65 m | One offset implicit body clipped at the selected X station |

For a smaller exterior model, open the [fuselage](exterior/fuselage.ntop), [engines](exterior/engines.ntop), [wing and controls](exterior/wing-and-controls.ntop), [tail](exterior/tail.ntop) or [landing gear](exterior/landing-gear.ntop). Each uses the relevant subset of the aircraft controls. The fuselage and engines are static. Individual colors come from the visible groups. Keep **Complete mesh list** hidden when inspecting those groups.

## Build the shape yourself

Open [Aircraft fields](examples/aircraft-fields.ntop). Follow **Leading edge** and **Trailing edge** into **Local chord**, then **Wing chord fraction** and **Wing field**. Change **Tip rise** to 3 m. Only the outer 3.06 m of each wing changes. Next, set **Pod spacing** to 10.1 m. The nacelles, cores and pylons move together.

The field model uses elliptical body sections, a symmetric wing section and simple engine envelopes. It teaches how dimensions drive a shape. The detailed exterior preserves the original triangulated surfaces and uses native nTop rotations and translations to change their pose.

For a shorter exercise, open [Wing rib](examples/wing-rib.ntop). The outline projects a port rib onto a plane at Y = 3.54 m. Hide **Perforated rib** and show **Solid web**. Inspect the extrusion, then restore the perforated result and reduce **Centre radius** to 180 mm. The other two holes stay fixed. The planar web and circular openings simplify the installed part.

Both exercises include readable nTop recipes for the [aircraft](examples/aircraft-fields.json) and [rib](examples/wing-rib.json). To regenerate the calculation graphs with nTop Automate, run these commands from the package directory. Use fresh output names. The distributed notebooks also include the organized tree, display settings and selected output.

```powershell
ntopcl convert --ext examples/wing-rib.json rebuilt-rib.ntop
ntopcl convert --ext examples/aircraft-fields.json rebuilt-fields.ntop
```

## Look inside

![Frame hoops, floor members, spars and wing covers rendered from the structural notebook](structure.png)

In [Airframe structure](airframe-structure.ntop), set **Separation** to **2 m** to lift the upper cover and lower the bottom cover. The ribs and spars stay at their installed positions. Restore **0 m** before measuring.

For sections through solid geometry, open the [primary structure](bodies/primary-structure.ntop), [cruise envelope](bodies/cruise-envelope.ntop), [alternate envelope](bodies/alternate-envelope.ntop), [engine pods](bodies/engine-pods.ntop) or [cockpit glazing](bodies/cockpit-glazing.ntop). The two aircraft envelopes are smooth study shapes. Compare them at the same station.

### Inspect an installation

Try [Electric brakes](systems/electric-brakes.ntop) with **Aft limit** at **31.23 m**. The result keeps material forward of that station. Set **Clearance** to **2 mm** to expand the reference surfaces. Nearby parts can merge as this value grows. If the result disappears, move the limit aft or reset it to **65 m**.

Each notebook embeds one static group. The item count describes the constituent geometry. For individual names, positions and parent assemblies, use [parts.csv.gz](parts.csv.gz). The [route register](routes.csv.gz) contains 19,700 of those same items. Join the two tables by `part`. The counts include repeated hardware and wires.

| System | Items | Suggested aft limit |
| --- | ---: | ---: |
| [Actuation](systems/actuation.ntop) | 1,563 | 33.61 m |
| [Air conditioning](systems/air-conditioning.ntop) | 290 | 28.09 m |
| [Avionics](systems/avionics.ntop) | 3,174 | 31.28 m |
| [Cabin services](systems/cabin-services.ntop) | 1,482 | 27.93 m |
| [Cockpit](systems/cockpit.ntop) | 125 | 2.33 m |
| [Door drives](systems/door-drives.ntop) | 256 | 30.27 m |
| [Doors](systems/doors.ntop) | 110 | 35.91 m |
| [Electric brakes](systems/electric-brakes.ntop) | 184 | 31.67 m |
| [Fasteners](systems/fasteners.ntop) | 40,964 | 31.45 m |
| [Floor](systems/floor.ntop) | 532 | 28.68 m |
| [Frame joints](systems/frame-joints.ntop) | 6,704 | 32.19 m |
| [Fuel](systems/fuel.ntop) | 242 | 31.86 m |
| [Hydraulics](systems/hydraulics.ntop) | 453 | 32.64 m |
| [Insulation](systems/insulation.ntop) | 2,909 | 32.52 m |
| [Power](systems/power.ntop) | 344 | 30.45 m |
| [Propulsion](systems/propulsion.ntop) | 134 | 24.29 m |
| [Rack wiring](systems/rack-wiring.ntop) | 19,200 | 33.43 m |
| [Tail joints](systems/tail-joints.ntop) | 252 | 58.00 m |
| [Transmission](systems/transmission.ntop) | 709 | 30.10 m |
| [Undercarriage](systems/undercarriage.ntop) | 237 | 31.05 m |
| [Water](systems/water.ntop) | 348 | 28.09 m |
| [Windows](systems/windows.ntop) | 1,482 | 27.78 m |
| [Wing joints](systems/wing-joints.ntop) | 10,604 | 31.05 m |
| **Total** | **92,298** | |

## Reproduce the checks

The [agent guide](AGENTS.md) links three package-specific skills for [modeling](skills/ntop-aircraft-modeling/SKILL.md), [annotation](skills/ntop-notebook-annotation/SKILL.md) and [nTop Automate](skills/ntop-automate/SKILL.md). Read the [model index](model-index.json) for exact block names, units, defaults and checksums. The [exterior map](exterior-groups.json) records mesh membership and control-surface axes.

From the complete package folder, use Python 3.10 or later for the file checks. The build option also needs a licensed nTop Automate installation with `ntopcl` on PATH.

```powershell
python verify.py
python verify.py --build
```

To run just one of the three alternate cases, use the corresponding example below. These commands evaluate the model without overwriting it. To see the pose in nTop, set the same values in Inputs.

```powershell
ntopcl -v 2 -j examples/deployed.json 787-9-aircraft.ntop
ntopcl -v 2 -j examples/separated.json airframe-structure.ntop
ntopcl -v 2 -j examples/brake-section.json systems/electric-brakes.ntop
```

All 37 saved notebooks were reopened and built with nTop Automate 6.5.3, along with these three cases. The same 40 runs were repeated with nTop Automate 6.6.2 and gave no errors or warnings. The embedded meshes and implicit bodies were compared with the source geometry. The two calculation recipes were converted and built separately. The [modeling skill](skills/ntop-aircraft-modeling/SKILL.md) includes field sample points for checking the two exercises. Mesh-list output templates can report null values because nTop Automate does not serialize the meshes into those JSON templates.

## Update this model

Work on a copy of the package folder. Each notebook is independent, so change only the files you need.

**The two field exercises are generated from recipes.** [Aircraft fields](examples/aircraft-fields.json) and [Wing rib](examples/wing-rib.json) are readable JSON. The `inputs` array at the top of each recipe holds the named inputs and their defaults in SI units. In the aircraft recipe, the width, height, edge and radius tables are the number pairs inside **Local half width**, **Body centre height**, **Leading edge**, **Trailing edge**, **Wing centre height** and **Cowl radius**. Edit a value, then rebuild with one command per notebook:

```powershell
ntopcl convert --ext examples/aircraft-fields.json rebuilt-fields.ntop
ntopcl convert --ext examples/wing-rib.json rebuilt-rib.ntop
```

A converted notebook has the same calculation with a plain tree. Copy it over the notebook in `examples` if that is enough. To keep the sections and colors, open the distributed notebook in nTop instead, make the same edit in the block and save.

**The other 35 notebooks hold fixed geometry.** The exterior and structure notebooks embed meshes. The body and system notebooks embed implicit bodies. You can change the inputs (pose fractions, Separation, Clearance, Aft limit) and their defaults in nTop and save. To change a shape, replace the embedded block with your own geometry in nTop, or rebuild that part with native blocks as the two exercises show. Keep the block names, because [model-index.json](model-index.json) and [exterior-groups.json](exterior-groups.json) refer to them.

**After any change**

1. Open the changed notebook in nTop and confirm that it builds with no errors.
2. Record the new checksum in the notebook's `sha256` entry in `model-index.json`. If you changed an input default, update `defaultSI` in the same entry.

   ```powershell
   (Get-FileHash examples/aircraft-fields.ntop -Algorithm SHA256).Hash.ToLower()
   ```
3. Run `python verify.py`, then `python verify.py --build`. The second command needs nTop Automate.
4. If item counts, group membership or tables changed, update `parts.csv.gz`, `routes.csv.gz`, `exterior-groups.json` and the tables in this file so that `verify.py` still passes.
5. Raise `version` in `manifest.json` (`1.0` to `1.1` for changed values, `2.0` for changed geometry). Set `ntopVersion` to the version you saved with. Then run `node scripts/validate-manifests.js` from the repository root.

## Scope and license

This independent reconstruction uses metres, with X aft, Y port and Z up. The exterior and structure use a common datum. Edits in one notebook do not update any other file. Gear travel keeps the doors open at full extension for inspection. Motion is illustrative and the static system models remain in their reference pose.

The geometry includes inferred internal layouts and simplified joints. It has no manufacturer approval. Use it for teaching and exploration. It cannot establish manufacturing dimensions, clearances, structural capability, performance or airworthiness.

[MIT license](LICENSE) · © 2026 Brad Rothenberg
