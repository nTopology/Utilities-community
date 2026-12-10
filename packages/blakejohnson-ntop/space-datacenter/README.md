# Space Datacenter

**Built with AI assistance (Claude Opus 5.5).**

## PARAMETRIC SPACE DATA CENTER CONCEPT SIZING MODEL.

![Space Datacenter](cover.png)

## About

## PARAMETRIC SPACE DATA CENTER CONCEPT SIZING MODEL

### PURPOSE

Concept-level sizing and visualization of an orbital AI data center. Server count and heat load drive solar array area, radiator area, a coolant loop estimate and the spacecraft layout. This is a first-order sizing tool, not a thermal, structural or orbital analysis.

### SECTIONS

 1  Mission/thermal inputs – dimensionless SI (W, m2, K, kg/s, J/kgK).

 2  Geometry inputs – real lengths.

 3  Power & radiative balance:

      P_IT   = N_servers x q_server

      P_bus  = P_IT / eta_pwr          (all bus power becomes heat)

      A_sol  = P_bus / (S0 x eta_cell x f_pack)

      A_rad  = P_bus / (n_sides x eps x sigma x (T_rad^4 - T_bg^4) - q_abs)

 4  Layout – areas converted to lengths via "Unit Meter" (1 m); wing length = A_sol / (2 x wing height), radiator length = A_rad / (2 x radiator width).

 5  Server farm – box servers arrayed with a custom implicit unit cell in a rectangular volume lattice.

 6/7 Solar and radiator panels – graph lattice frame + flat face sheet.

 8  Booms – solar boom (X) and radiator mast (Z).

 9  Lumped temperature field (see caveats).

 10 Isotherm bands – field-intersection bodies (slow; hidden by default).

 11 Visualization – "... vis" variables for colour/display, temperature surface plots.

Axes: X = wingspan, Y = sun direction, Z = radiator mast.

Default case: 12 x 10 kW servers -> 120 kW IT, 133 kW bus, ~384 m2 solar, ~126 m2 radiator (double-sided at 330 K), servers ~357 K.

### KEY ASSUMPTIONS

- Steady state. Implied dawn-dusk sun-synchronous orbit with no eclipse; orbit altitude, inclination and beta angle are NOT modelled.

- Solar arrays face the sun; radiators are edge-on to the sun.

- Solar array: BOL efficiency, no pointing loss, no degradation, no cell temperature coefficient. Array temperature = radiative equilibrium with no Earth IR/albedo on the back face.

- Radiator: fin efficiency = 1 (sheet at fluid temperature everywhere), no through-thickness gradient, view factor to space = 1 on both faces. Environment (Earth IR + albedo) is a single lumped absorbed flux, q_abs.

- Radiator area uses T_rad^4 with a linear inlet-to-outlet temperature profile; mean T^4 > (mean T)^4, so this is slightly conservative.

- Coolant loop: single pumped loop, constant cp, insulated lines, no pump heat. dT = P_bus / (m_dot x cp).

- Servers: isothermal boxes; all heat leaves through the coolant via one lumped resistance (R_loop per module). Referenced to the hot leg (T_server = T_inlet + q x R) – a conservative upper bound.

- No heat conduction between components (servers, structure, booms, wings).

- Bus loads (avionics, ADCS, comms, pumps) are not included.

 

### CAVEATS – READ BEFORE QUOTING NUMBERS

- The temperature field is PAINTED BY REGION (|x|, |z| tests), not solved. Surface plots look like FEA/CFD output but are a lumped estimate. Boom and mast temperatures are artifacts of the region assignment.

- Lattice beam (80 mm) and face-sheet (60 mm) sizes are set for rendering, not structure. Lattices are untrimmed and may overhang panel edges by up to one cell. Geometry does not feed back into the thermal math.

- No mass budget. Launch counts and kg/kW figures discussed with this model come from external references (e.g. ~70 kW/t), not from this notebook.

- Liquid ammonia at ~325-340 K implies ~2-3 MPa loop pressure; fluid and loop architecture have not been checked.

- Server junction temperature (~84 C) is near typical GPU limits and is not checked against a limit.

- q_abs = 150 W/m2 is an estimate. With radiator normals along +/-X, one face can look almost directly at Earth for part of each orbit; aligning the normal with the velocity vector would reduce this.

- No stowed configuration, deployment, structural loads, radiation shielding, MMOD protection, propulsion or attitude control.

- Thermal inputs are dimensionless SI because absolute-temperature units are not accepted; the "Unit Meter" multiplier is intentional.

### NOT YET MODELLED + NEXT STEPS

- Mass budget (arrays, radiators, compute, structure, bus) -> kW/kg.

- Radiating-fin efficiency (sheet conductivity, thickness, tube pitch).

- Coolant selection and pressure check (two-phase loop / heat pipes).

- Defined orbit and attitude with Earth view factors for radiators.

- Array temperature with Earth loads and efficiency temperature

  coefficient; EOL degradation.

- Radiator segmentation for MMOD fault tolerance.

- Thermal FEA of panels/lattice once the concept is frozen.

## Use

1. Download `space-datacenter.ntop`.
2. Open it in nTop 6.5 or later.
3. Change the inputs and watch the model update. Section names and block comments explain each step.

## nTop version

Saved in nTop 6.5.3. Not tested in earlier releases.

## License

MIT. See [LICENSE](LICENSE).
