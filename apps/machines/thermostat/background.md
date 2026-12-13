# Thermostat background and superseded investigations

Public reader edition. Model definitions, predictions and inference limits
are unchanged; development-only links point to the
[research context](../research-context.md) that summarizes their source and method records.

Updated: 13 December 2026\
Authority: non-canonical historical background

The [explanation](explanation.md) owns the maintained account. This backgrounder
records why the earlier models and analyses remain useful and what does not
transfer automatically. Complete pre-consolidation documents remain in the development repository
at `eb15d866`; v1/v2 executables remain directly available in this export.

## Model history

| Version | Executable | Reason for retention |
| --- | --- | --- |
| v1 | [archives/v1.py](archives/v1.py) | Original six-update normalized episode, thresholds and replay counterexample |
| v2 | [archives/v2.py](archives/v2.py) | Thermal accounting, repeated regulation, optional wear, parameter/grain controls and production-history comparisons |
| v3 | [src/thermostat_regulator_v3.py](src/thermostat_regulator_v3.py) | Current exact process/regulator formulation, retaining v2's default recurrence |

V1/v2 bytes are preserved under versioned filenames. V3 replaces three identical
source copies with one. Version changes were not a clean redescription
experiment: v2 changed physical scope; the later signature experiment held one
model fixed to compare descriptions.

## The initial v1 episode

V1 uses $(B,q,H,T)$: normalized sensor temperature, contact, heater output and
room temperature, rather than the current thermal coordinates:

```text
B' = (B+T)/2
H' = (H+4q)/2
T' = (T+H)/2
q' = 0 if B' >= 1; 1 if B' <= -1; otherwise q
```

From `(0,1,0,0)`, update four is `(5/4,0,15/4,11/4)`. An initial room offset
of `1/2` changes sensor evolution while retaining the same early contact/heater
sequence. Fixed replay matches the original path but ignores a changed contact,
giving next heater output 2 instead of native zero.

The initial subjecthood assessment was **indeterminate**, not a categorical
negative, for both device and whole-loop candidates. The short episode omitted
explicit ambient loss, thermal accounting and material history. Neither that
incompleteness nor subsequent model enrichment determines qualification.

## The v2 extension

V2 introduced three thermal nodes, capacities, conductances, ambient loss and
optional effective recession. Its defaults give the current v3 recurrence and
first energy increment `3/8`. Archived checks cover 512 energy-balanced cuts,
passive cooling, replay failure under intervention, responsive relocation
retaining sensor loading, effective versus inert history, a common-state wear
edit, half-step and nearby-power comparisons, and native/forced/installed
endpoints with different provenance. The current suite reconstructs and
extends these relations using v3.

The affirmative argument proposed electrothermal compatibility as a globally
borne restriction. Its unresolved step was intrinsic, non-externalizable
ownership, not absence of a brain, artificial construction, external energy
or a required repair module. Wear improved the history witness without
establishing full continuity.

Comparisons with [maintained biological transport](../../neuroscience/biological-transport.md)
and [ENSO](../research-context.md#related-physical-comparisons) concern activity changing regulatory
conditions. Neither example supplies an established UEF premise; renewal,
ownership, continuity and attribution do not transfer through analogy.

## Earlier configuration and choice descriptions

The [v2 live configuration explorer](archives/explorers/index.html) starts at
`(2,1.5,1.5,1,0)` and resets to `(1,1,1,1,0)`, with wear enabled initially.
It uses floating point; edits begin a new exploratory trajectory. Its source
switching surfaces are `3b+r+4w=4` and `=8`. Slider rounding and exact threshold
arithmetic differ.

The choice-space investigation distinguished a short native configuration
path, observed sign adjacency and a stipulated one-update supply comparison
at powers `7/4,2,9/4`. A projected sign graph is not a space of freely
selectable moves. Tables regenerate with
`make -C apps/machines/thermostat/archives choice-space`.

## Directional domain

The nominal vocabulary has $3^4\times2=162$ signs. Exact strict/non-strict
affine inequalities encode thermal signs, contact guards and nonnegative
states. Fourier–Motzkin elimination removes thermal variables; remaining bounds
constrain integer wear $k=64w$. Rational witnesses are checked against v2.
Contradiction summaries are not full parent-row proof traces.

| Old enumeration | Wear off, $w=0$ | Wear on, all nonnegative lattice wear |
| --- | ---: | ---: |
| Feasible signatures | 73 | 74 |
| Excluded signatures | 89 | 88 |
| Feasible two-update edges | 339 | 340 |
| Excluded pairs among feasible signatures | 4990 | 5136 |
| Native signatures / adjacency types | 9 / 14 | 9 / 14 |

The columns have different source domains. Their one-count difference does
not isolate wear at equal initial state or establish a subset relation.
Nominal witnesses need not be reached from the default source. Positive edges
have compatible `x,F(x),F²(x)` witnesses, but pooled edges do not establish a
longer compatible path. Conditional mobility gives marginals, not freely
recombinable directions.

The [frozen](archives/figures/directional/wear-off-adjacency.svg) and
[active](archives/figures/directional/wear-on-adjacency.svg) adjacency views
remain available. Their CSVs and DOT files regenerate with
`make -C apps/machines/thermostat/archives directional-domain`.

## Inherited geometry

The later analysis compares frozen and active wear at the **same** initial
lattice level, keeping wear symbolic through elimination. Both modes give
86 contact-conditioned node pieces and 361 edge pieces. Displayed source
layers `k=0..7` have 73 signatures and 339 adjacency pairs. These are projection
counts, not constitutive organization or complete native reachability.

The retained [history explorer](archives/explorers/choice-history.html) embeds
its data and opens without CSV generation. It shows layers, source signatures,
compatible next labels and bounded native paths. The
[compression counterexample](archives/figures/inherited/compression-counterexample.svg)
has two feasible projected edges requiring incompatible middle contacts:
sharing a sign label does not supply a shared complete state.

A sweep over initial `k=0..7` compared 512-update histories. Some active runs
had seven openings and six closings; this was horizon censoring, not proof of
failure. The current exact long-run test supplies the distinct 6296 result.
Directional return measures recurrence of a realized sign, not recovery of
the earlier material state or a physical alternative.

The builder also compares conditional supply histories, matched material states
and four-coordinate projections. Tables and the viewer regenerate with
`make -C apps/machines/thermostat/archives inherited-geometry`, which first
rebuilds the directional baseline. Outputs live in `archives/data/inherited/`.
An earlier browser audit used content injection after local navigation was
blocked; that historical result does not claim fresh visual testing here.

## Superseded explanations and their limits

Physical, wear, regulator, signature, network, qualification, plan and checklist
documents now have one maintained narrative in the explanation. The precise
investigation contract is separate in [tests/protocol.md](tests/protocol.md).
The [original design text](archives/protocols/relation-testing-design-1.txt)
is retained verbatim. Earlier anticipator/cutoff mechanisms were designs, not
executed mechanisms of the current model; full originals remain in Git.

The old regulator statement that default active wear had not been shown to
reach `w>=1` is superseded by the long-run calculation. An independent
organization-classifier demand was
[withdrawn by author direction](../research-context.md#research-status-and-provenance),
not passed by a new score. Neither correction expands historical acceptance.

## Sources and earlier evidence

The [Chalmers source note](../research-context.md#chalmers-reading-record)
and [Paper 11 passage check](../research-context.md#chalmers-reading-record)
distinguish redescription, changed physical realization and explanation of
experience. The 1994 commentary, 1996 book discussion and 1997 exchange are
contextual leads, not premises of the arithmetic. The older engineering guides
provided background on thermal approximation and contact wear, not calibration:
[DSPE's lumped-capacitance guide](https://www.dspe.nl/knowledge/thermomechanics/chapter-4-thermo-mechanical-modeling/4-2-lumped-capacitance-modeling/)
and [OMRON's relay guide](https://www.ia.omron.com/support/guide/36/further_information.html).

Other preserved reading leads include Visintin's *Differential Models of
Hysteresis* ([DOI](https://doi.org/10.1007/978-3-662-11557-2)), Arregi and
colleagues on thermal parameter estimation
([DOI](https://doi.org/10.1016/j.enbuild.2023.113393)), and McCarthy's
[thermostat-ascription example](https://www-formal.stanford.edu/jmc/ascribing/node4.html).
Rab comparison sources are retained in the
[Rink source note](../research-context.md#related-physical-comparisons)
and [Ott source note](../research-context.md#related-physical-comparisons).
The broader philosophical reading list and its per-source inspection limits
remain in the old Git revision. These links preserve leads and attribution;
this consolidation records no new literature reading or verification.

Preserved model byte identities:

```text
v1  10f81e73da75ac55aa19135788471fd308b6633c57e4d9f8d71bf258bad0cdc2
v2  041460f73d567a8edcdae79135b238619a5bb51041f90dec1a7acd33eb258944
v3  243787217382b262811cac848fb8cb9c1b9949bcdcd45b71294333b924a84bb4
```

Earlier generated captures remain under repository-root
`build/thermostat-relations-2026-12-13-v1/` and `...-v1.1/`, where present.
Their summaries bind original paths and bytes. The v1.1 summary SHA-256 is
`b21d8acb63db7ce2de0eafa04a0a8cfc4b0a7cf9d412de6b9f0e333c55f839ef`.
Use the old Git revision for exact reproduction; never refresh old evidence
fingerprints to make it appear current.
