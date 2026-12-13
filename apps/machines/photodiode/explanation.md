# The photodiode: physical device, idealized model and IER assessment

Public reader edition. Model definitions, predictions and inference limits
are unchanged; development-only links point to the
[research context](../research-context.md) that summarizes their source and method records.

Updated: 13 December 2026; original assessment 8 December 2026\
Status: experimental\
Authority: non-canonical working application\
Method: targeted source reconstruction and exact finite-model comparisons

This explanation combines the former device note, assessment and research
checklist. There is one unchanged [checker](src/check_photodiode.py); its
results are generated outputs rather than maintained source. A separate
historical backgrounder is unnecessary because no superseded model is being
retained as a second implementation.

## Physical device and two-unit abstraction

A physical photodiode is a light-sensitive semiconductor device. Tononi's
two-unit example instead specifies the functional roles of a binary sensor
and a downstream detector. Those roles are not a complete circuit diagram,
the P/N regions, the anode/cathode, or two particular particles.

In a silicon junction, absorbed photons with sufficient energy can create
mobile electrons and holes, and the junction field helps separate and collect
them. A hole is an unoccupied electron state behaving as a positive carrier.
The response is generally analog: photocurrent varies with optical input over
the useful operating range. Binary classification is supplied by the readout
and threshold, not by the semiconductor having only two physical states.
The historical device note used Hamamatsu's
[silicon photodiode guide](https://www.hamamatsu.com/content/dam/hamamatsu-photonics/sites/documents/99_SALES_LIBRARY/ssd/si_pd_kspd9001e.pdf#page=2)
for this physical account.

An illustrative detector can be organized as:

```mermaid
flowchart LR
    L[Incident light] --> P[Photodiode junction]
    P --> R[Analog readout]
    R --> C[Threshold comparison]
    C --> D[Electrical output: 0 or 1]
```

A resistor or transimpedance amplifier can turn current into a readout
voltage, and a comparator can produce an on/off report. For an invented example,
voltages 0.2 and 1.2 can be distinguished by a threshold of 0.7; those numbers
are not a circuit specification or values from Tononi. Many distinct currents,
carrier distributions and voltages can fall on the same side of a threshold.
The [Hamamatsu readout guide](https://hub.hamamatsu.com/us/en/technical-notes/detector-selection/the-wits-guide-to-selecting-a-photodetector.html)
and [Analog Devices tutorial](https://wiki.analog.com/university/courses/electronics/text/light-sensors-photodiodes)
are retained engineering sources.

Photovoltaic operation need not apply external reverse bias; photoconductive
operation does. Absence of reverse bias does not imply that the amplifier,
reference or other electronics need no power. The source model does not choose
a commercial device, bias circuit, amplifier or physical layout.

| Model role | What it denotes | What it omits |
| --- | --- | --- |
| Sensor $S$ | Low/high sensor condition | Analog current, carrier dynamics and an inventory of junction parts |
| Detector $D$ | Thresholded result | A human observer, output voltage levels or a particular comparator |
| Directed arrow | Earlier sensor activity affects a later result | Complete wiring, loads, supplies and energy exchanges |
| One update | A modeled response interval | A clock, latch or calibrated number of seconds |

In engineering language the photodiode itself may be called a photodetector;
here detector means Tononi's downstream functional unit. An illustrative
beam-break detector can report light without controlling the beam or the
object that interrupts it.

### Three different kinds of loop

An electrical current path is different from a signal-flow arrow. Readout
feedback is also different from changing incident light. A transimpedance
amplifier may use a resistor/capacitor feedback path, account for diode
capacitance and have bandwidth or saturation limits; the retained
[Texas Instruments example](https://www.ti.com/document-viewer/lit/html/SNOAA75A/GUID-C4F02C23-1D87-4779-84E8-355903009CD4)
illustrates that engineering context. A detector controlling a shutter or
light source adds a further optical return mechanism.

The absence of an optical return arrow does not prove that a real circuit
lacks all electrical backaction. Conversely, amplifier feedback does not
establish a shutter-controlled optical loop. Those mechanisms require separate
modeling and an independently justified candidate boundary.

### Binary states and omitted dynamics

The pair has four current combinations: `00`, `01`, `10`, `11`, with sensor
first. Their next detector values are respectively `0`, `0`, `1`, `1`.
Mismatched states can represent response lag, an imposed preparation or a
mathematical intervention; they are not necessarily stable physical operating
modes. An ideal settled zero-delay copy would retain matching pairs. Including
all four in a repertoire does not claim equal empirical occupancy.

The abstraction omits noise, errors, readout hysteresis, charge storage,
temperature effects, aging and detailed support dynamics. These omissions
do not all matter for every question, but a physical transfer needs a specified
circuit, operating mode, load, illumination, threshold and timescale. The next
sections declare the exact binary model used for the bounded comparison.

## Determination at the declared scope

**The exact idealized sensor–detector pair in Tononi's 2008 Figure 1 does not
qualify as a UEF spanning both processes under IER, when its directed mechanism
is taken as complete at the declared grain.** Sensor activity produces a
detector response, but detector activity does not participate in producing
the sensor's continuation. The tested candidate lacks the mutually dependent
dynamics required by the Specification and cannot justify both processes as
members of the same owned operation.

This is a negative for the stated model and candidate boundary. It is not
a finding that every physical photodiode is non-experiential. The source's
logical abstraction leaves physical realization open; if it omits relevant
return dynamics or another qualifying operation, that realization needs a
different, independently justified assessment.

Tononi's 2008 framework makes a positive minimal-experience attribution to
the individual photodiode. The contrast is substantive: reproducing that
version's one-bit calculation does not establish IER's intrinsic constraint.
The investigation applies IER rather than treating either framework as a
detector of the other's truth.

## Source and inspection scope

Tononi, G. (2008), *Consciousness as integrated information: A provisional
manifesto*, *The Biological Bulletin*, 215(3), 216–242.
[DOI](https://doi.org/10.2307/25470707) ·
[Source note](../research-context.md#tononi-2008-source-and-reading-record).

The 27-page PDF maps printed page to PDF page + 215. Targeted reading covers
the Figure 1 mechanism and derivation, Figure 2's independent-pair comparison,
the p. 234 minimal-element discussion, and p. 236's minimal-experience claim.
Figures 1–2 and p. 236 were visually inspected. This is not a complete reading
of the paper or an audit of later IIT formulations.

The source distinguishes three scopes:

| Scope | 2008 source claim | This investigation's use |
| --- | --- | --- |
| Single sensor–detector pair | Fig. 1 gives one bit of effective information; pp. 234 and 236 identify individual photodiodes with one bit of integrated information and consciousness | Main IER candidate |
| Two independent pairs or a camera array | Total effective information can grow while cross-pair integrated information remains zero | Control against confusing the pair with an array |
| Differently interconnected network | Fig. 2 right changes the interactions and integrated-information result | A distinct source comparison, not the same photodiode |

In particular, the array's zero is not the source's verdict on one pair.
Modern assertions about purely feedforward networks must not silently replace
this paper's mechanism or its explicit attribution.

## Same mechanism and explicit boundary completion

Figure 1 describes binary sensor `S` and detector `D`. The detector responds
to sensor current above a threshold. At the source's temporal grain:

$$ D_{t+1}=S_t. $$

The caption states that the previous detector state makes no difference to
the current sensor state. The drawing contains no return arrow. The source
does not provide complete continuous sensor dynamics or semiconductor physics.
To execute repeated comparisons without inventing a return mechanism, use:

$$ S_{t+1}=u_t,\qquad D_{t+1}=S_t, $$

where `u` is a declared binary boundary input. It is not an endogenous random
choice, experiential selection, or empirical distribution. This boundary
completion allows either later sensor value and preserves the specified
detector relation and absence of detector-to-sensor influence. Other autonomous
sensor laws preserving that absence would retain the decisive asymmetry.

Candidate boundary is exactly `{S,D}`; grain is one source-like update,
without a calibrated duration. Interventions vary initial `S`, initial `D`,
and boundary inputs while preserving the mechanism. No detector-controlled
light source, hidden controller, return loading, memory device, or repair
module is added to the native system. Ordinary external supply is not itself
an exclusion from IER qualification.

Readiness is `READY` for the stated dependency and repertoire comparisons;
physical transfer is conditional on whether this idealization adequately
captures the candidate. Evidence is `MODEL` and `STIP` under the
[controlled-investigation method](../research-context.md#controlled-comparisons).
This is an exploratory reconstruction, not a blind cross-framework test or
a physical experiment.

## Reproducing the source's small information examples

The source's potential prior on `(S_0,D_0)` is uniform over
`00,01,10,11`. Observing `D_1=1` with the Figure 1 mechanism permits previous
states `10` and `11`, giving:

$$ p=(0,0,1/2,1/2),\qquad q=(1/4,1/4,1/4,1/4), $$

$$ D_{\mathrm{KL}}(p\Vert q) =2\left(\frac12\log_2\frac{1/2}{1/4}\right)=1\ \mathrm{bit}. $$

The `S|D` cut removes the only internal link; neither singleton has an
internal mechanism specifying its past in this idealization. Comparing the
whole's actual repertoire with the product of these uniform singleton
repertoires again gives one bit. This bounded cut reconstruction is consistent
with the individual-pair assignment on p. 234; it is not a general IIT engine.

For two independent copies, their actual repertoire is the product of their
individual repertoires. Relative to the uniform 16-state potential repertoire,
total effective information is two bits. Comparing that actual repertoire
with the cross-pair product gives zero, reproducing the distinction in
Figure 2 left. Nonnegativity makes that zero sufficient for the minimum
cross-pair comparison.

These probabilities belong to the source's repertoire convention. No
probability, information magnitude, entropy threshold, or support-factorization
test is used as an IER qualification condition.

## Production and independence witnesses

[check_photodiode.py](src/check_photodiode.py) enumerates all four initial states
and both one-step boundary values, then all 64 combinations of initial state
and four-step boundary history. Run `make -C apps/machines/photodiode check` to
regenerate `data/results.json`. This directory is ignored by Git; the Make
target creates it when needed.

| Comparison | Witness | Inference |
| --- | --- | --- |
| Sensor contribution | Changing `S_t` changes `D_{t+1}` for both old detector states and either input | Genuine productive input, not merely correlated output |
| Detector return | Changing only `D_t` never changes either next coordinate | No detector-to-sensor or detector-to-detector productive path in this model |
| Independent sensor interface | A supplier updates sensor state using only `u` and delivers its completed signal to a separate detector; all 64 four-step histories match | Independence preserves the full declared input/state family, not just a selected waveform |
| Fixed replay | Replaying the detector response from an initially zero sensor fails when initial sensor becomes one | Output replay is weaker than the independent responsive supplier |
| Two-step continuation | For every initial pair, state after two steps is `(u_1,u_0)` | Initial pair distinctions have no continuing internal return in this completion |
| Changed reciprocal architecture | Replacing the sensor law by `S'=D` breaks supplier independence | The apparatus detects an introduced return path; the changed system is not Tononi's photodiode |
| Added detector memory | `D'=S xor D` adds effective local history while `S'=u` stays independent | Local history alone does not supply bilateral bearing across the pair |

The independent supplier is not a concealed full simulation of a jointly
responsive sensor–detector operation: it needs no detector state, detector
history, or detector model. Algebraically, `S'=u` and `D'=S` prove the
preservation for any input history by induction. Finite enumeration verifies
the implementation against this hand-checkable relation.

This is narrower than claiming that matching all receiver inputs always
establishes external resolution. Here independent production is supplied by
the explicit upstream law and absence of return dependence, as well as the
matched receiver responses. A replacement that reproduced hidden joint
physics would not supply this witness.

The local memory and reciprocal variants are adverse controls. Neither is
declared a UEF. The forgetfulness result is also not a general exclusion
criterion: IER does not require an enduring record of every previous state.

## Applying the IER conditions

The [Specification](../../../IER/IER-specification.md#unified-experiential-field-uef)
requires globally integrated dynamics to be mutually dependent and defines
present organization through constituent activities jointly transforming
their own continuation conditions. The
[membership account](../../../IER/IER-processes.md#the-full-membership-relation)
requires contribution, global bearing, joint resolution, uptake, and common
typing together.

At this two-process grain, one supplied sensor signal determines the detector
response, while the supplier's own continuation is independent of the
detector. There is no omitted indirect return route within the declared
pair. The detector does not help produce the supplier's continuation or
its enabling conditions. The source's explicit directed mechanism therefore
fails mutual dependence across this candidate; the required full membership
conjunction is not satisfied for both processes together.

This is not a new rule that every constituent needs a direct reciprocal
arrow to every other constituent. Larger organizations may have indirect
dependencies and differentiated roles. The current candidate has only two
modeled processes, and no return role at all. Nor is the argument that small
systems cannot qualify: size and binary state count are irrelevant to the
failure identified here.

| IER obligation | Application at `{S,D}` scope |
| --- | --- |
| Global integration | Fails for the complete directed model: response is one-way, not mutually productive |
| Non-zero duration | Several actual modeled updates can occur; this alone does not repair integration |
| Self-sustaining constraint | The source specifies a maintained response rule, but gives no account establishing the full constraint-generating regime; absence of repair is not the negative criterion |
| Coherent intrinsic constraint and ownership | A completed sensor input and downstream response do not establish an inseparable burden borne by both processes |
| Constitutive membership | Sensor contribution is present; global bearing and joint resolution across both are not supplied by the one-way operation |
| Full subject continuity | Not established; a failed necessary UEF condition at the declared scope already defeats a subject spanning the pair |

The [continuity relation](../../../IER/IER-continuity.md#physical-stage-continuity)
does not convert causal succession into subjecthood. `S_t` genuinely produces
`D_{t+1}`, but that is one production relation, not continuous owned closure,
typed irreversible consequence inheritance, membership-mediated change, and
unique qualifying predecessor/successor together. No particular material
inheritance is represented by this binary model. Logical loss of distinctions
alone does not locate an irreversible physical consequence in an owned
continuing operation.

## Relation to the thermostat and to slack

The [extended thermostat](../thermostat/background.md#the-v2-extension)
contains an endogenous return through heater, room, sensor, and contact.
Replacing its environment with fixed replay loses responses; preserving its
responsive environment retains that return dynamics. The photodiode's sensor
supplier needs no detector-dependent return law. Thus the cases agree in
actual successor production but differ in a relevant organizational relation.

Both cases can be externally supplied with energy. That is not the deciding
difference. Neither absence of cognition nor a particular number of
discriminated states decides subjecthood. If some physical realization
qualified without cognition, [feeler](../research-context.md#terminology-and-further-work)
would be the appropriate explanatory term; the current pair has not thereby
been shown to be one.

The source's one-way separation provides a concrete independence witness for
the specified signal-generation and response task. It must not be expanded
into the claim that every unresolved photodiode-internal restriction has
canonical slack. The negative above needs only the failed mutual-dependence
condition for this full candidate. If a narrower operation is proposed, its
restriction, membership, and slack must be assessed anew.

## Physical transfer and next discriminating question

The model-scoped IER negative and the actual device's status are different
propositions. A source-like output table does not establish absence of all
other physically relevant relations. Photocarrier generation, charge storage,
threshold circuitry, heat flow, power supply, and load dependence need a
specified circuit and physical timescale before they can support a further
qualification claim. Mere electrical backaction would not itself establish
a UEF either.

The next bounded physical question is whether changing detector loading or
state changes the sensor's subsequent operation in a constitutively relevant
way, under fixed optical and supply conditions. Such a result would challenge
the completeness of this directed idealization for that device. It would
require a refined model and a new full assessment; it would not retroactively
turn the present source model into a recurrent one.

For the system actually specified by Tononi at this grain, the determination
is therefore **no UEF spanning the idealized sensor–detector pair under IER**.
Whether a real implementation contains a qualifying operation elsewhere or
at another grain is not settled by this comparison.

## Reproduction and review record

The exact source hash and coverage are recorded in the shared source note.
The original 8 December assessment read Specification 10.12.5,
Processes 10.12.2, Ownership 10.12.2, Continuity 10.12.1, and Intrinsic Closure
10.12.4. These version numbers record that historical assessment, rather than
claiming that all are the current versions. The linked canonical owners retain
authority; consolidation changes no definition, threshold or registry.

The local `make check` target regenerates the JSON evidence and checks the
repertoire calculations, eight transition cases, 64 histories, supplier
comparison, replay intervention, and changed-architecture controls. It does
not compute experience. This report's negative is a source-constrained
application of a necessary condition to the declared complete model.
Author acceptance, a physical experiment, and general validation of either
theory are not recorded.

The checker is byte-preserved at SHA-256
`9748f74f15f67365c86aec6bb52d20f304059b2440480c34131504e5df255571`.
The original generated results have SHA-256
`f9e37607560a8f0fa7034f7587e7d78ed5f169b630770453733d36df2239e548`;
regeneration should reproduce those bytes. This is model reproduction, not a
new inspection of the external literature. The manufacturer references above
retain their original 8 December device-note reading scope.

Cleanup verification reproduced those result bytes both in the working tree
and in a clean temporary copy with no generated data directory. The combined
Machines checks and repository `check-all` passed. The thermostat suite's
photodiode control was updated to the new path; all six relation findings,
decisive witnesses and trace hashes match the pre-move capture.

## Remaining work

The directed-pair dependency and repertoire comparisons are already implemented.
Their completion does not require resolving every possible physical realization.
The remaining work below concerns stronger comparisons and new candidate scopes.

### Source-specific comparison

Review the [machine research inputs](../research-context.md#terminology-and-further-work)
and the [IIT 3.0 acquisition](../research-context.md#terminology-and-further-work)
before making a later-framework comparison. Any such comparison needs its own
framework version and mapping; this checker remains specific to the stated
2008 repertoire examples.

### Fair variants and physical transfer

Assess boundary-fair photodiode variants for Paper 11, preserving the directed
pair's original negative. A detector with local memory still lacks sensor
return in the existing control; a reciprocal circuit or optical loop is a
changed candidate needing its own assessment. Choosing an actual device
additionally requires the circuit and timescale specified above.

The existing detector-local-memory control is delivered. A fuller feedforward
sensor/readout model with its own retained state would be a new variant, not
completion of a missing old test. Preserve the decisive question: can the
sensor's relevant continuation be independently produced without detector return?
Do not equate a small state count or lack of memory with nonqualification.

For each selected variant, record which return effects are represented,
excluded by design or unresolved at the chosen timescale. Compare the same
membership questions used for the thermostat, including the physical scope
of junction, charge storage, load, supply and thermal effects. Matching the
thermostat's number of coordinates is not required for fairness. Electrical
backaction alone establishes neither constitutive membership nor a UEF.

A detector-controlled shutter or light source creates a separately named
closed-loop candidate. State its law and boundary before comparing it; do not
retroactively attribute that return to the original directed pair. A narrower
operation within real hardware likewise requires its own restriction and
membership assessment.

### Completion record

The deliverable for each chosen extension is an explicit boundary/grain
comparison, reproducible witnesses for its law, and a bounded positive,
negative or unresolved disposition. Keep actual device validation, source
repertoire arithmetic and IER qualification distinct. A model-scoped negative
does not need an independent unity classifier, and a responsive circuit does
not qualify merely because feedback was added.

`todo-311` and the [Machines follow-up plan](../research-context.md#research-status-and-provenance)
retain ownership of these extensions. Consolidating the explanation and
regenerating the calculations does not mark those research questions complete
or renew historical acceptance.
