---
name: ntop-notebook-annotation
description: Organize and annotate an nTop model for a reader who needs to find the inputs, follow the geometry and verify the output.
---

# Make a notebook readable

Start with a copy. Record input names, default values and units, output type, visible blocks and at least one default geometry check. Use the model index as a reference for the shipped notebooks.

1. Group blocks by the question a reader is trying to answer. In the aircraft, group by subsystem. In the rib, use Section, Openings and Result. Keep the calculation order valid within and between sections.
2. Label variables with physical terms. Name the two wing edges before computing Local chord. Include the side for a mirrored part. Nest one-use arithmetic and leave meaningful shared values visible.
3. Give each input one change the reader can try and a way back to the default. Record whether the value is a length or a travel fraction. Explain which quantities stay fixed when a parameter moves.
4. Add a short comment to the result explaining how to inspect it. For the system examples, show only Inspection volume. Leave Reference geometry and Clearance envelope hidden so three overlapping bodies do not obscure the section.
5. Keep the result list hidden when the individual meshes are visible. Set the intended output explicitly. Check that section names, tree order, visibility and output agree with the index.
6. Save a new copy in nTop, reopen it away from the working folder and repeat the geometry check. Record any changed inputs or output types. If changing a published example, update its index entry, checks and preview deliberately.

When the task is annotation alone, preserve the block connections, units, default input values and geometry. Compare the same section or sample points before and after.
