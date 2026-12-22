# Controlled investigation protocol

## Freeze these before interpreting results

- Candidate: finite connected mass-spring lattice; node/bond scale; model time 0–20; boundary is the declared graph plus specified traction and damping terms. The candidate material is not assumed to be an ownership scope.
- Default grid: 5 columns × 4 rows; mass/stiffness/reference bond distance 1; dt 0.02.
- Recorded variables: all positions and velocities are in Python states; the explorer exports positions, strains, bond survival and summary values. CSV exports scalar metrics and list-valued strains/events, not full phase state.
- No hidden controller or stochastic choice. The threshold intervention suppresses removal, not changes elastic stiffness.
- Affected far edge: opposite column from kick. RMS lab-frame velocity. Cut is initialized before the perturbation and removes every bond crossing the central column split.
- Null assertions: stationary unstrained lattice remains unchanged; summed internal spring forces vanish; a deleted bond stays deleted and stores no later energy; cutoff far-edge speed remains zero.
- Positive comparisons: matched runs identical until first removal; history is monotone in this brittle model; intact lattice transmits the intervention both ways; energy ledger improves under timestep refinement.

## Reproduce

```sh
make test
make build
python3 src/rock_model.py --scenario pulse_brittle --dt 0.01 --csv /tmp/rock-refined.csv
```

Check `figures/results.json` and the SVGs. Integration residuals must be reported beside physical loss estimates. Do not interpret a fixed model's unique trajectory as sufficient diachronic uniqueness. A changed graph is not an ownership or subject boundary determination.

## Next protocol: externalization, rather than disconnection

Choose a specific load or deformation restriction and a justified grain. Separate candidate regions A and B by a physical interface. Compare intact A↔B, removed coupling, fixed replay at the interface, and an independently evolving responsive substitute. Perturb both sides and compare local and joint successors across the same forcing class and interval. Document whether the substitute actually carries a removed joint process or merely supplies independently resolvable support. Neither failure of replay nor success of reciprocal propagation is by itself evidence for ownership. This extension is **not implemented** in v0.1.

## Verification

Python regression suite checks explicit invariants and observed contrasts. An optional browser integration test checks real page loading, interaction and responsive overflow with Playwright. Browser data is generated offline; the JS does not duplicate the physical transition law.

Delivery verification: all six Python tests passed; JS syntax checks and offline data checks passed. A live-browser test was attempted, but the environment's Chromium launcher had no underlying executable. Browser rendering and interaction remain unverified in a real browser here.
