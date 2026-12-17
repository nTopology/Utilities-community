# Working with the 787-9 examples

Read [the model index](model-index.json) first. Select a notebook by path and purpose. Each entry lists the input dimensions and defaults, sections in reading order, block names, visibility, output and SHA-256. Lengths in the index use metres. The example job files use the units printed in each input.

| Goal | First file | Skill |
| --- | --- | --- |
| Change the aircraft shape | [Field recipe](examples/aircraft-fields.json) | [Aircraft modeling](skills/ntop-aircraft-modeling/SKILL.md) |
| Learn a complete part workflow | [Rib recipe](examples/wing-rib.json) | [Aircraft modeling](skills/ntop-aircraft-modeling/SKILL.md) |
| Explain a notebook or add a section | [Model index](model-index.json) | [Notebook annotation](skills/ntop-notebook-annotation/SKILL.md) |
| Run a parameter case | [Deployed inputs](examples/deployed.json) | [nTop Automate](skills/ntop-automate/SKILL.md) |

To trace a recipe, find the desired output by name in `body`. Follow `contents.ref.id` and nested input references to earlier variables. An integer `input` points into the zero-based `inputs` array. Check `props` for a property selection. For example, follow Wing back through Wing field, Wing chord fraction, Local chord and the two edges. Change Tip rise and verify that the inboard section at Y = 10 m stays fixed.

The other notebooks embed mesh or implicit references. Use [exterior groups](exterior-groups.json) to connect the 267 exterior source names to 76 visible groups. Join the two compressed CSVs on `part`. The register labels describe the static reference pose. Do not move those coordinates with the four exterior input values unless you apply the relevant transforms.

Work on copies. Keep unmodified downloads for comparison. A notebook edit does not propagate to other notebooks. If you publish a modified package, regenerate the relevant examples and update the matching documentation and checks. State what was measured and what is inferred.
