# Testing the thermostat's regulatory and proposed constitutive relations

Public reader edition. Model definitions, predictions and inference limits
are unchanged; development-only links point to the
[research context](../../research-context.md) that summarizes their source and method records.

Date: 13 December 2026\
Version: implementation 2.1, consolidated Machines layout, preserving design 1 predictions\
Status: implemented; initial development execution passed; evidence capture and verification available\
Authority: non-canonical, app-local model investigation

The [original design](../archives/protocols/relation-testing-design-1.txt) is retained
unchanged. This revision adds implementation and evidence-storage details;
the six bounded predictions are unchanged. Initial execution is development
validation, not a retrospective claim of blind confirmation.
Revision 1.1 changes display-math layout to repository convention. All
equations, fixtures, intervention laws and decision rules are unchanged;
evidence is recaptured under the updated protocol fingerprint.
Revision 2 consolidates the model and tests under one source tree and moves
this contract to `tests/protocol.md`. The same six comparisons and exact
predictions are retained. Fresh evidence binds the new paths and source bytes;
earlier captures remain evidence for their original revisions.
Revision 2.1 follows the unchanged photodiode independence control into its
own consolidated `src/` directory. It changes source paths and fingerprints,
not the control law or any relation prediction.

## Purpose and decision boundary

Test the physical relations proposed in the
[UEF-congruence report](../explanation.md#uef-correspondence-and-remaining-qualification): switching compatibility,
productive return, maintenance of switching conditions, effective inheritance,
and the distinction between an independently supplied condition and a
return-dependent contribution. The objective is evidence about each relation,
including counterexamples, rather than a single UEF score.

The design follows the
[controlled-investigation SOP](../../research-context.md#controlled-comparisons)
and adapts the [Life response and interface tests](../../../game-of-life/research/relations.md)
and [upkeep/loss/restoration protocol](../../../game-of-life/research/investigations/response-aspect-feedback-017.md).
It does not require an independent organization classifier. It also does not
make intrinsic constraint follow automatically from successful feedback tests.

Three distinct questions determine the conclusions:

1. Does the model implement the stated relations? Exact calculations and
   interventions can answer bounded versions of this question.
2. Do these relations justify the full constitutive-membership and intrinsic
   constraint interpretation? The tests supply premises for an explicit
   same-restriction argument; they do not replace that argument.
3. Does a physical apparatus realize the modeled relations? That requires a
   separately specified empirical comparison.

## 1. Model, evidence and execution contract

Use the [supplied v3 recurrence](../src/thermostat_regulator_v3.py)
as the native engine, with SHA-256:

```text
243787217382b262811cac848fb8cb9c1b9949bcdcd45b71294333b924a84bb4
```

State is $(h,r,b,q,w)$, thermal coordinates and wear nonnegative, contact
$q\in\{0,1\}$. The candidate includes the modeled heater–room–sensor–contact
loop and active wear where declared. Supply and ambient remain external
conditions. Time step is $1/4$ in uncalibrated model units. No randomness or
floating-point tolerance is needed: use Python `Fraction` throughout.

The native mechanism is

$$ h'=h+(2q-h+r)/4,\quad r'=r+(4h+b-7r)/64,\quad b'=(3b+r)/4, $$

$$ z=b'+w,\quad O=\mathbf1[q=1\land z\geq2],\quad C=\mathbf1[q=0\land z\leq1],\quad q'=q-O+C,\quad w'=w+\epsilon O. $$

Use frozen wear $\epsilon=0$ for primary return/upkeep comparisons; use
$\epsilon=1/64$ for inheritance comparisons. Thermal updating uses source
values; switching uses updated sensor and source wear; wear changes last.
Do not change this ordering to improve a result.

For intervention branches only, allow an explicitly supplied heater input
$p_t\geq0$ in place of $2q_t$:

$$h'=h+(p_t-h+r)/4.$$

All other equations stay unchanged. Record this as an intervention mechanism,
not the native law. Its energy oracle is

$$ E'-E=(p_t-r/2)/4,\qquad E=h+4r+b/4.$$

Initial preparations may set coordinates independently within the model's
nominal domain. They need not be natively reachable. Every fixture must state
whether it is a nominal preparation, a sampled native state, or an altered
mechanism. A nominal example proves model sensitivity, not native recruitment
or physical feasibility of that intervention.

Primary observation horizon is 512 updates unless a shorter exact fixture is
specified. Record all switch times, complete states and mechanism events;
do not observe only the final temperature. A horizon with no observed switch
means **not observed within the horizon**, unless an independent proof excludes
it indefinitely. Do not silently extend horizons or change fixtures after
seeing a desired result.

The finite families below are designed controls, not exhaustive coverage of
the continuous state domain. General conclusions need the specified algebraic
arguments. No regular lattice is treated as the whole admissible state space.

## 2. Qualify the apparatus before interpreting results

Reproduce the existing model with `make -C apps/machines check`. The new
relation harness must import native `step`, rather than advance a second
unverified thermostat simulation. It may implement independently derived
one-step oracles and explicitly named intervention adapters.

Require exact agreement with hand-calculated first steps, both threshold
equalities, reversed thermal gradients, positivity, and the native/forced
energy budgets. Confirm that an intervention adapter with $p=2q$ agrees with
native `step` for both wear variants. Include a deliberately incorrect guard
ordering or stale-sensor comparator and verify that the apparatus detects it.
Failure here is `APPARATUS-FAIL`, not a counterexample to an IER relation.

Record source hashes for the engine, adapter, analyzer and protocol before
decisive execution. Keep reconstruction of previously known witnesses separate
from newly specified predictions. This document is a design, not a retroactive
preregistration. Freeze its executable revision before running new comparisons;
material changes afterward create a new protocol version and preserve the
earlier evidence. No approval checkpoint is introduced by this workflow.

## 3. R1 — Productive contribution and native return

**Question:** Does contact activity produce later thermal conditions, and do
thermal conditions determine contact continuation?

Use two native preparations with common $h=r=b=1,w=0$ and $q=0$ versus $q=1$.
The exact predicted closed-minus-open thermal differences are:

| Update | Required observation |
| --- | --- |
| 1 | Heater difference $1/2$; room and sensor differences zero |
| 2 | Room difference $1/32$; sensor difference zero |
| 3 | Sensor difference $1/128$ |

The initially open contact closes at update one; both contacts are closed
through update three. The later temperature difference therefore carries an
earlier contribution after the gates agree.

For return, compare closed preparations $h=r=b=3/2$ and $h=r=b=2$, both
with $w=0$. The first persists and the second opens. Record the guard values,
activity and successors, rather than only an influence Boolean.

**Decision:** `SUPPORT` for the specified bidirectional productive dependence
requires the exact differences and contact outcomes. A verified mismatch is
a counterexample to the stated prediction. Neither result alone classifies
constitutive membership.

## 4. R2 — Joint switching compatibility at a common source

**Question:** Can individually compatible changes jointly require a switch?

Start at $x=(3/2,3/2,3/2,1,0)$ with $z=3/2$. Prepare four branches:

| Preparation | Guard $z$ | Predicted next contact |
| --- | --- | --- |
| Root | $3/2$ | 1 |
| Increase only $r$ by 1 | $7/4$ | 1 |
| Increase only $b$ by $1/3$ | $7/4$ | 1 |
| Apply both changes at the same root | 2 | 0 |

The changes are initial preparations, not arbitrary selectable thermal fluxes.
All four branches then execute the unchanged law. Repeat as a material/thermal
comparison using only $w\mapsto w+1/4$, only $b\mapsto b+1/3$, and both.
The same four guard/contact predictions apply.

**Decision:** `SUPPORT` requires persistence in both individual branches and
opening in the combined branch at exact equality. This establishes a joint
compatibility condition for persistence. It does not establish a conserved
resource, successor-support non-factorization, or intrinsic tension. Calling
the active-mode margin $2-z$ (closed) or $z-1$ (open) tension remains a separate
interpretation; monotonic accumulation is not a test assumption.

## 5. R3 — Native upkeep, interruption and external restoration

**Question:** Does the native loop repeatedly regenerate conditions for opposite
switches, and what happens when its heating input is interrupted or restored?

Define the tested upkeep property narrowly: successive opposite contact events
continue to be generated through the thermal return. This is upkeep of a
regulatory activity pattern, not renewal of the material contact mechanism.

Use frozen $w=0$, initial $h=r=b=a,q=1$, for
$a\in\{1/2,1,3/2\}$. For each source execute:

| Branch | Declared mechanism/history | Prediction |
| --- | --- | --- |
| Native | $p_t=2q_t$ throughout | Repeated opening and closing |
| Interrupted | $p_t=0$ throughout, native switching retained | No opening from these sources; passive cooling |
| Resumed support | $p_t=0$ for updates 1–64, then $p_t=2q_t$ | Native opposite-switch generation resumes after supply restoration |
| Installed endpoint | Follow interruption for 64 updates; explicitly install the complete native branch state at cut 64; then native stepping | Exact agreement with native future states from that cut, with different provenance |

The interruption branch cannot open: its thermal maximum starts below two
and the nonnegative substochastic passive update cannot increase that maximum.
Energy decreases strictly from these positive sources. Native and resumed
branches eventually switch repeatedly: the held-open thermal limit is zero;
the held-closed limit is $(6,4,4)$, on opposite sides of the guards. Record
observed event counts at 512 separately from this eventuality proof. If no
post-resumption opening/closing pair appears by 512, record censoring and
inspect the comparison; do not invent a pass by extending it silently.

**Decision:** exact traces plus the stated limits support return-dependent
regulatory upkeep, loss under interruption, and its restoration. Full-state
installation must match the native future by determinism; an analyzer that
infers identical production history from that match fails the provenance control.

**Essential confound:** removing external heat can also disable a receiver
that is supplied independently. R3 alone cannot distinguish constitutive activity
from indispensable energy support. That discrimination requires R4. Resuming
energy is also different from installing an already completed successor.

## 6. R4 — Independent supplier, fixed replay and responsive relocation

**Question:** Which proposed separations preserve the response family, and
which retain a productive dependence on the receiver?

Use these three cuts explicitly: the fixed power amplitude as supplied support;
the heater/room versus sensor/contact dynamics; and wear versus the remaining
state. Do not combine findings from different cuts into a single ownership
claim without identifying the shared restriction.

### Replay comparison

Record the default frozen native history and its sequence $p_t=2q_t$. A replay
adapter supplies exactly that sequence independent of the treated contact.
Require exact native agreement for the original preparation. Then change only
the initial contact to zero and compare native versus the same replay.
Predictions: next heater values 1 versus $3/2$, and first sensor discrepancy
at update three. The common power sequence matches the baseline's total energy
input as well as its timing, yet fails the intervention response. This excludes
the particular fixed replay, not every possible supplier.

### Responsive relocation comparison

Move the complete heater/room update across the interface. Its inputs must
include contact $q$ and sensor $b$, with heater/room state retained. Return the
new heater/room values; retain native sensor, contact and wear updating locally.
Require one-step equivalence, then prove by induction for every allowed history
of these interface inputs. Check representative native traces in both wear
variants as implementation witnesses.

Log each dependency read by the relocated dynamics. Because its next heater
depends on $q$ and next room on $b$, response preservation here retains the
return mechanism. Correct relocation is a positive control: an analyzer must
not label it independent merely because the equations execute in another module.

### Independence comparison

State the proposed supplier law and allowed reads before testing it. For the
heater/room supplier, independence means it can settle the tested output family
from its own initial state and declared external conditions without reading
the receiver's contact/sensor state, its history, or a preloaded encoding of
the intervention choice. Hold those supplier/external conditions fixed while
varying receiver preparations.

The R1 heater pair already refutes a contact-independent supplier for that
thermal-output contract: the required next heater differs by $1/2$. An analogous
fixed-$h,r$ variation of $b$ changes $r'$ by $\Delta b/64$. These algebraic
witnesses apply beyond a finite enumeration. They do not rule out a differently
scoped organization or certify that the whole room belongs to one owner.

Use the existing [directed photodiode](../../photodiode/src/check_photodiode.py) as
an independence control: $S'=u,D'=S$ supplies the sensor without detector reads.
Use the fixed power amplitude 2 as a thermostat support control: it is externally
specified and does not evolve through receiver return. Dependence of delivered
power $2q$ on the gate must not convert that constant supply condition into a
constitutive member by itself.

**Decision:** compare response preservation and supplier dependence separately.
A response-preserving, return-independent supplier supports independence at
the declared cut. A counterexample rejects that supplier contract. A responsive
relocation supports equivalent implementation with retained coupling. These
three outcomes must remain distinguishable; none alone settles all ownership.

## 7. R5 — Effective inheritance versus an inert history record

**Question:** Does produced material history affect later switching beyond
thermal and contact memory?

Execute default frozen and active-wear histories for 512 updates. Separately
attach an observer counter to the frozen run that counts openings but is never
read by native updating. Predict seven openings in each baseline mode, final
active wear $7/64$, first frozen/active contact discrepancy at update 140, and
exact equality of the observer-instrumented and ordinary frozen trajectories.
These are reconstructions of known findings.

At a common nominal source use $h=2,r=b=255/128,q=1,w=1/64$ and compare
the same state with only $w$ externally set to zero. Active wear predicts
opening versus persistence. Log the wear edit as an installation/intervention,
not native repair. The earlier opening's new wear increment must not be used
to decide that same opening.

**Decision:** native production of $w$, retention, and the matched-state
response difference support effective model-level inheritance. An unused
counter preserves history descriptively but must fail this effect criterion.
Physical material loss, thermodynamic irreversibility and owned inheritance
are not established merely by a monotone scalar.

## 8. R6 — Event composition, descriptive sufficiency and failure boundary

**Question:** Do reduced descriptions preserve lawful continuation and do event
comparisons respect compatible source states?

First reject contact-only deterministic prediction: source contacts equal to
one can persist or open in the R1 thermal comparison. Reject guard/contact-only
closure with the common-$q,w,r,b$ pair differing only in $h$: use
$(h,r,b,q,w)=(1,1,1,1,0)$ and $(2,1,1,1,0)$. Their source guard values and
first contact outcomes agree, but their next guards differ by $1/64$.
Thus matching the current margin does not capture its subsequent evolution.

For multi-cycle tests, define the next event time as the first positive update
at which the contact changes. While contact/wear persist, use
$y_k=A^ky_0+\sum_{i=0}^{k-1}A^iUq$ from the existing regulator report.
For a first opening at $k$, require $b_j+w<2$ for every earlier positive
$j<k$ and $b_k+w\geq2$. Use $>1$ before a first closing and $\leq1$ at
that closing. Compare exact event-map endpoints with native stepping. Compose
events only through the actual complete endpoint, never pooled sign labels.

Reconstruct the known wear boundary as a separate long-horizon case: the
default active run reaches its 64th opening and $w=1$ at update 6296, with
63 prior closings. Positivity then proves that reclosing is excluded forever.
The count and tick are known predictions; the exclusion is analytic, not
inferred from waiting. This tests regulatory degradation, not experiential
cessation. Event search must return an explicit censored result when neither
an event nor a non-occurrence proof is available.

**Decision:** an adequate reduced model must preserve the observations and
allowed interventions it claims to support. A collision refutes that claimed
closure, not the original thermostat. Event-map disagreement is an apparatus
or model-formulation problem to resolve before using event summaries as evidence.

## 9. Interpreting the relation results together

| Canonical obligation | Evidence this design can contribute | What remains a distinct argument |
| --- | --- | --- |
| Contribution | R1 and R2 exact dependence and compatibility witnesses | Constitutive role within the proposed intrinsic restriction |
| Global bearing | R1, R3 and R4 return constraints on participating continuations | Whether the same restriction is intrinsically and globally borne |
| Joint resolution | R2 compatibility; R4 independent-supply versus retained-return comparisons | Non-externalizable resolution within the specified candidate operation |
| Diachronic uptake | R1 delayed effects, R5 effective wear, R6 event paths | Owned uptake and physically justified irreversible inheritance |
| Common typing | Same declared sources, cuts, grain, restriction and event history throughout | Justification for transferring any finding across a changed scope or mechanism |
| Self-sustenance | R3 continued regeneration of switching conditions and R6 degradation | Maintenance of constitutive constraint rather than only regulated activity |

Report `SUPPORT`, `COUNTEREXAMPLE`, `INDETERMINATE`, `OUT-OF-SCOPE`,
`APPARATUS-FAIL`, `UNDER-SPECIFIED` or `NOT-TESTABLE` for each bounded question
using the SOP meanings. Do not aggregate successes into a qualification score.
Readiness is `READY` for the stated formal comparisons, `PARTIAL` for the full
membership/intrinsic-constraint interpretation, and outside this suite for
empirical transfer or numerical subject identity.

If all ready comparisons succeed, the justified result is a stronger, tested
account of return-dependent self-updating regulation and effective inheritance.
The membership synthesis must then explain why those facts instantiate the
same switching-compatibility restriction and address the independent-support
rival. If the proposed observable cannot distinguish those readings, record
the unresolved clause explicitly; more runs of the same comparison do not
resolve it. No missing phenomenal ingredient or independent unity oracle is
introduced as a completion requirement.

## 10. Implementation and evidence deliverables

The [implemented harness](../src/check_relations.py)
imports the unchanged native source and separates intervention adapters from
native stepping. One-step equivalence and adverse evidence checks precede
interpretation. From the repository root:

```sh
make -C apps/machines check-relations
make -C apps/machines research-relations OUTPUT_DIR=build/my-relations-run
make -C apps/machines verify-relations RUN_DIR=build/my-relations-run
```

Relative evidence paths are resolved from `apps/machines`; creation requires
a fresh directory. The combined `make -C apps/machines check` includes the
relation suite. The full exact wear-boundary run is included, not sampled.

Preserve exact source/successor states, input values, guard values, activity,
event kinds, initial preparations, comparisons and first mismatch witnesses.
Use explicit `native-step`, `step-with-supply-intervention` and
`install-completed-state` records; a change to an input law differs from a
completed-state write. State which trace segment each subsequent step inherits.
Result summaries link to primary JSONL traces by name and SHA-256. Each trace
stores its exact preparation, erosion increment, ordered actions, supplied
power, installations with full states, and per-step source/successor hashes.
Every complete exact state, guard and activity is recoverable by native replay.
Hashes encode canonical rational numerators/denominators in binary, avoiding
huge decimal-state dumps on the 6296-update path. Short decisive witnesses are
also recorded as complete rational states in `results.json`. This storage
choice changes no prediction or intervention. No universal investigation
schema or new canonical object is proposed.

Research creation should refuse overwriting an earlier run. Read-only
verification should check source/protocol fingerprints, reconstruct traces and
recompute witnesses without rewriting saved evidence. Add meaningful adverse
checks for reordered guards, replay labeled as responsive, relocated feedback
labeled independent, and installed endpoints labeled native production.

Run the smallest apparatus controls first, R1–R2 next, R3–R5 after adapter
qualification, and R6 after native trace comparisons pass. Reproduce high-value
findings from fresh inputs. Record when the same assistant specifies,
implements and reviews the work; software checks are not independent personnel.

The implementation includes focused adverse tests for forged evidence,
rehashing, source/protocol changes, censoring versus proven exclusion, supplier
labels and installed-state provenance. Evidence verification regenerates all
relation findings and trace hashes without writing the saved bundle. It binds
the engine, harness, adverse tests, protocol and photodiode control by their
source hashes. This assistant specified, implemented and reviewed the work;
independent personnel review is not claimed. No theory, registry, task
completion state or historical acceptance is changed by implementing this design.
