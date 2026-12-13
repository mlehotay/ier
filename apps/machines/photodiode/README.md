# Photodiode

Public reader edition. Model definitions, predictions and inference limits
are unchanged; development-only links point to the
[research context](../research-context.md) that summarizes their source and method records.

## Status

Status: experimental\
Authority: non-canonical\
Updated: 13 December 2026

Read the [explanation](explanation.md) for the physical device, idealized
sensor–detector pair, source reconstruction, exact calculations, IER assessment
and remaining work. The [source note](../research-context.md#tononi-2008-source-and-reading-record)
retains the paper's identity and inspection coverage.

```sh
make -C apps/machines/photodiode check
```

The unchanged [checker](src/check_photodiode.py) regenerates ignored
`data/results.json`. It also serves as the thermostat suite's independent-supply
control. The model-scoped negative concerns a UEF spanning this complete
one-way pair, not every physical photodiode or an expanded feedback circuit.

This investigation is part of [Machines](../README.md).
