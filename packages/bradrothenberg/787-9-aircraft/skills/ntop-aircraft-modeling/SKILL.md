---
name: ntop-aircraft-modeling
description: Construct and check a simplified civil aircraft or a projected wing rib in nTop. Use for field definitions, control axes, section changes and geometry checks.
---

# Build from sections in nTop

Read `model-index.json` in the package root and identify the representation the task needs. For an editable reference without a mesh, open `examples/aircraft-fields.ntop` and read its matching JSON recipe. For a local part, start with `examples/wing-rib.ntop`. For an installed component use the exterior or structure notebooks.

## Build the fields

1. Keep X aft, Y port and Z up. Divide the position fields by one metre for the numerical formulas. Restore length units before turning the result into a body. In a field recipe, a reused expression belongs in a named variable. Reference its ID from each consumer.
2. Define half width and centre height at the same X stations. Interpolate each between stations. Subtract half width from the elliptical radius and cap both ends with a maximum. The simple model has slope changes at the stations.
3. For a wing, evaluate the leading and trailing edges at the same absolute Y. Divide distance aft of the leading edge by the local chord. Clamp this fraction before taking its square root. A second trim at both chord ends keeps the field finite. Limit the span before joining the wing to the body.
4. Reuse the section logic for the tail. Swap span and height for the vertical fin. Use the same centreline offset for the nacelles, cores and pylons. Form each duct by intersecting the outer volume and the complement of the inner cylinder before adding its core.
5. Give each implicit a bounding box with margin for the intended input range. Changing Set Bounding Box alone does not make an end face. Keep the seven components separately visible and hide the final union when the colors matter.

## Check a change

At default inputs evaluate the aircraft field at these positions in metres. Negative values indicate material. Use signs for comparison because the combined field need not measure physical distance everywhere.

| Point | Expected | Interpretation |
| --- | --- | --- |
| (15, 0, 0) | negative | Fuselage centre |
| (15, 4, 0) | positive | Outside the barrel |
| (29, 10, -0.26) | negative | Wing section |
| (29, 10, 1.5) | positive | Above the wing |
| (21, 9.905, -2.31) | positive | Open inlet |
| (21, 9.905, -0.65) | negative | Inlet wall |
| (58, 0, 9) | negative | Fin |
| (58, 6, 1.26) | negative | Stabilizer |

For the rib, inspect Web outline, then Solid web, then Perforated rib. Change only Centre radius. Verify that the forward and aft cutouts stay put. At defaults the point (25.5, 3.54, -1.2) lies in material and (26.367, 3.54, -1.34) lies in the centre opening.

For moving surfaces, read `exterior-groups.json`. Where a motion is recorded, rotate about the line between the two axis points first, then translate. Scale both operations by the relevant travel fraction. The two sides can have different signs because their axes point in different directions. Compare the neutral pose and an endpoint. Treat the motion as an inspection aid.

For a new variant record which dimensions are inferred, which geometry was carried over, the coordinate system and the chosen pose. Keep the reconstructed geometry separate from claims about an actual aircraft.
