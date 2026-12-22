# Rock — distributed cohesive regulator (v0.1)

## Status

Status: experimental\
Authority: non-canonical

A bounded IER Machines investigation. **Model evidence, not a UEF attribution.** A 20-region, 43-bond triangular mechanical lattice compares cohesive coupling, relaxation, irreversible fracture, interventions, and directional signatures.

## Quick start

From `apps/machines/rock`:

```sh
make test
python3 src/rock_model.py --scenario pulse_brittle --csv /tmp/rock.csv
```

Open [explorers/index.html](explorers/index.html) directly in a browser. The three explorers are offline, generated from the Python results, and need no local server. The default prebuilt figures and data are included.

- [Explanation](explanation.md) — model, IER interpretation, results and limits
- [Investigation protocol](tests/protocol.md) — controlled contrasts and next steps
- [Trajectory explorer](explorers/index.html) — geometry, energy, fracture history
- [Intervention explorer](explorers/interventions.html) — left/right kick, intact/cut
- [Signature explorer](explorers/signatures.html) — occurrences, adjacencies, compression collisions
- [Results](figures/results.json) — numerical summaries and timestep sweep

Python 3.10+; the simulation and Python tests use the standard library. The full `make test` additionally requires Node.js for offline JavaScript checks. Regenerating the figures and browser data requires matplotlib (`python3 -m pip install -r requirements.txt` then `make build`). Optional browser test requires Node.js, Playwright, and Chromium.

```sh
make build
make test
# Optional (requires playwright and browser installed)
make test-browser
```

The [Machines check](../README.md#reproduce-the-calculations) also runs the rock model and explorer-data tests.
