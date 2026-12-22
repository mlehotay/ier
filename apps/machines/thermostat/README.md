# Thermostat

## Status

Status: experimental\
Authority: non-canonical\
Updated: 13 December 2026

Read the [explanation](explanation.md) for the apparatus, mathematics, process
semaphore, wear, explorers, relation tests, results and remaining questions.
The [backgrounder](background.md) explains why v1 and v2 are archived and
preserves the useful conclusions and limits of the superseded investigations.
The [UEF correspondence section](explanation.md#uef-correspondence-and-remaining-qualification)
states what the model establishes and what remains open about experience.

```sh
make -C apps/machines check-relations
make -C apps/machines thermostat-research
make -C apps/machines/thermostat archives-data
```

The unchanged current model is [src/thermostat_regulator_v3.py](src/thermostat_regulator_v3.py).
The archived models are [v1](archives/v1.py) and [v2](archives/v2.py).
Explorers remain ready to open locally; each is linked from its corresponding
explanation section. Regenerated tables live in ignored data directories.
The [test protocol](tests/protocol.md) is the executable investigation contract.

This is non-canonical application research within [Machines](../README.md).
