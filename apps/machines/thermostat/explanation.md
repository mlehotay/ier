# The thermostat as a self modifying regulator

Updated: 13 December 2026\
Status: experimental model and bounded relation evidence\
Authority: non-canonical application explanation

## What is being investigated

A temperature-sensitive contact gates a powered heater. Heating changes the
room and sensor temperatures that govern the contact's next switch. Optional
wear carries an effective material consequence into later switching. This is
a positive model witness of activity changing its own continuation conditions;
full UEF qualification remains an unresolved application argument.

This explanation consolidates the former physical-device, regulator, signature,
semaphore-network and relation-assessment packages. The [backgrounder](background.md)
owns the superseded analyses. There is one current [exact model](src/thermostat_regulator_v3.py),
unchanged at SHA-256
`243787217382b262811cac848fb8cb9c1b9949bcdcd45b71294333b924a84bb4`.

## Physical apparatus and state

A bonded bimetal sensor bends with temperature. A linkage or the strip itself
moves a contact: warming interrupts the heat call and cooling restores it.
The model represents contact mechanics through hysteretic thresholds rather
than separate stress, displacement or force equations. This is an illustrative
arrangement, not measured commercial hardware. The thermostat device and the
whole regulating loop are different candidate boundaries.

![Physical arrangement](figures/bimetal-thermostat-system.svg)

Electrical supply and fixed ambient temperature are external conditions.
Opening the contact removes heating input but leaves stored heat and thermal
exchange. Supply, support, productive return and constitutive membership are
different relations.

State is $x=(h,r,b,q,w)$:

| Coordinate | Physical interpretation | Scope limit |
| --- | --- | --- |
| $h$ | Heater temperature above ambient | Not electrical power or a binary command |
| $r$ | Room temperature above ambient | One lumped node, not a spatial distribution |
| $b$ | Bimetal sensor temperature above ambient | No separately resolved deformation |
| $q$ | Contact: 1 closed, 0 open | Persistent physical gate, not a digital decision |
| $w$ | Retained wear as equivalent threshold displacement | Not measured material loss or consumed lifetime |

The thermal coordinates and wear are nonnegative. The default state is
$(1,1,1,1,0)$. Capacities are $(1,4,1/4)$; heater–room, room–sensor and
room–ambient conductances are $(1,1/4,1/2)$; closed-contact power is 2; the
update interval is $1/4$. Temperature differences are in kelvin; energy and
time units are uncalibrated. Lower and upper sensor thresholds are 1 and 2.

Use the [configuration explorer](explorers/regulator/configuration.html) for
the source state, guard and next update. The [regulator overview](explorers/regulator/index.html)
connects its four views. Edited states are nominal preparations and need not
occur on the default trajectory. Browser arithmetic is floating point; exact
Python arithmetic owns equality and proof calculations.
The retained [v2 control panel](archives/explorers/index.html) supplies the
earlier default-parameter editing interface; its historical role is explained
in the backgrounder.

## Exact recurrence and update order

The signed activities are $P=2q$, $H=h-r$, $B=(r-b)/4$ and $D=r/2$.
Negative $H$ or $B$ reverses heat transfer. Simultaneous source-state thermal
updating gives:

$$ h'=h+(2q-h+r)/4,\qquad r'=r+(4h+b-7r)/64,\qquad b'=(3b+r)/4. $$

Switching reads the updated sensor and source wear:

$$ z=b'+w=(3b+r)/4+w. $$

$$ O=\mathbf1[q=1\land z\geq2],\qquad C=\mathbf1[q=0\land z\leq1],\qquad q'=q-O+C. $$

Wear changes only after the switching decision:

$$ w'=w+\epsilon O,\qquad \epsilon=0\text{ (frozen) or }1/64\text{ (active)}. $$

The successor contact gates the next thermal interval. Equality opens at the
upper threshold and closes at the lower; otherwise the contact persists. There
is one native successor at a complete state. Different update ordering creates
a different model, rather than another allowable firing sequence.

For $E=h+4r+b/4$, internal heat transfers cancel:

$$ E'-E=(2q-r/2)/4. $$

The budget excludes contact work, control-circuit energy and erosion physics.
The first successor is $(3/2,31/32,1,1,0)$, with energy increase $3/8$.
The room initially cools while the heater warms because their source
temperatures are equal and the room already loses heat to ambient.

## The switch as a process semaphore

The persistent contact is the semaphore; opening and closing transform it.
It directly enables heating, while exchange, sensing and dissipation remain
operative in both modes. No scheduler or symbolic decision is added.

![Elementary regulatory circuit](figures/semaphores/elementary-circuit.svg)

The candidate operative restriction is **switching compatibility**: thermal
and material conditions govern allowable contact persistence or change, while
the contact gates heating that helps produce those conditions. The return is
$q\to P\to h\to r\to b\to(O,C)\to q'$, with reverse thermal exchange
in the full equations and an opening-to-wear-to-guard path in active mode.

The active-mode persistence margin can be written:

$$ m(x)=\begin{cases}2-z,&q=1,\\z-1,&q=0.\end{cases} $$

Positive $m$ permits persistence for this update; $m\leq0$ requires switching.
The approach need not be monotonic. There is no calculated conserved store of
tension discharged by the toggle. Calling the margin intrinsic informational
tension depends on the intrinsic-restriction and membership argument below.
The proposed restriction extends across the regulatory cycle, rather than
being the observer's preferred temperature or just the switching instant.

## Process effects and indirect mobility

For activity $a=(P,H,B,D,O,C)$, the exact effect relation is $\Delta x=Ma$:

```text
M = [ 1/4 -1/4     0     0   0   0 ]
    [   0  1/16 -1/16 -1/16 0   0 ]
    [   0     0     1     0   0   0 ]
    [   0     0     0     0  -1   1 ]
    [   0     0     0     0   ε   0 ]
```

Its columns describe actual fluxes and obligatory events, not independently
selectable native moves. This is not a generic Petri-net firing engine.

![Process dependencies](figures/regulator/process-net.svg)

With $y=(h,r,b)$, thermal evolution is $y'=Ay+Uq$:

```text
A = [[3/4,1/4,0],[1/16,57/64,1/64],[0,1/4,3/4]]
U = (1/2,0,0)^T
[U AU A²U] = [[1/2,3/8,37/128],[0,1/32,105/2048],[0,0,1/128]]
det[U AU A²U] = 1/8192
```

A one-update supply difference propagates as $U,AU,A^2U,\ldots$ conditional
on equal later supplies. Rank three concerns the unrestricted real-input
comparison, not freely selectable binary histories or native controllability.

$$ y_N=A^Ny_0+\sum_{i=0}^{N-1}A^{N-1-i}Uq_i. $$

A native history must also satisfy each guard in order. Inspect the distinction
in the [mobility explorer](explorers/regulator/mobility.html).

![Pulse propagation](figures/regulator/impulse.svg)

## How activity changes later process conditions

Let $g(x)=(P,H,B,D,z-2,1-z)$. The last two entries are margins, not Boolean
eligibility. Contact mode still matters. Since $g$ is affine,
$\Delta g=L\Delta x=Ka$ with $K=LM$ exactly:

```text
        P      H       B       D       O       C
P       0      0       0       0      -2       2
H      1/4   -5/16    1/16    1/16     0       0
B       0     1/64  -17/64   -1/64     0       0
D       0     1/32   -1/32   -1/32     0       0
O       0     1/64   47/64   -1/64     ε       0
C       0    -1/64  -47/64    1/64    -ε       0
```

Columns are source activities and rows target conditions. Units differ, and
reversed flux changes its actual contribution. Magnitude is not a universal
causal-strength metric. $K$ stays fixed within each wear variant; its powers
are not native time evolution or an adjacency relation of admissible futures.

$$ \Delta z=(H+47B-D)/64+\epsilon O=(4h+41r-47b)/256+\epsilon O. $$

At the first opening, source tick 25, $z\approx2.0132764963$. Heater exchange,
sensor exchange and dissipation contribute about $+0.0282886089$,
$+0.0345200209$ and $-0.0168304254$. Active wear adds $1/64$, totaling
$\Delta z\approx0.0616032044$. This changes the next source guard; the
current opening was already decided. It also opens the contact, disabling
another opening until closure.

Use the [process-influence explorer](explorers/regulator/influence.html) to
inspect the concurrent contributions.

![Frozen influence](figures/regulator/influence-frozen.svg)
![Active influence](figures/regulator/influence-wear.svg)

## Wear and native trajectories

The complete law stays fixed while active wear shifts both thresholds to
$1-w$ and $2-w$. Their separation stays one unit. At common
$h=r=b=3/2,q=1$, wear zero gives persistence and wear $1/2$ gives opening.
The retained coordinate affects continuation; an unused counter would not.

| Physical distinction | Representation in v3 |
| --- | --- |
| Contact erosion/recession | Motivates effective threshold displacement, without material-loss physics |
| Bimetal/linkage drift | No separate mechanical state |
| Oxidation, contamination or resistance | No surface or resistance state |
| Fatigue, sticking, welding or wiring deterioration | No distinct fault law |
| Repair/renewal | Not modeled |

The sign, constant increment and equal threshold shifts are stipulated
geometric effects, not universal wear laws or calibrated service life. Self
modification means activity changing effective future regulation through
produced state, not altering the full law, conductances or program.

| Default 512-update observation | Frozen | Active |
| --- | ---: | ---: |
| First opening / closing | 26 / 70 | 26 / 70 |
| Second opening / closing | 97 / 140 | 97 / 142 |
| Seventh opening / closing | 449 / 493 | 458 / 505 |
| Opening / closing counts | 7 / 7 | 7 / 7 |
| Final wear | 0 | 7/64 |

The [trajectory explorer](explorers/regulator/trajectory.html) shows thermal
lag, retained contact state and event timing. Stored heat can continue warming
the sensor after heating input stops.

![Active history](figures/regulator/history.svg)

### Why the long-run test stops at update 6296

Held open, $A^ny_0\to0$; held closed, temperatures approach $(6,4,4)$.
$A$ is nonnegative and substochastic; the row sums of $A^3$ are
$(8023/8192,119999/131072,8023/8192)$, all below one. This proves the required
decay and affine closed-mode limit. For frozen $0\leq w<1$, any indefinitely
open or closed interval would eventually cross its opposite guard, so
switching continues. This is not proof of an exactly periodic orbit or a
desired temperature tolerance.

In the default active run every opening adds $1/64$. Before opening 64, every
open interval eventually closes because $w<1$. Opening 64 occurs at update
**6296**, produces $w=1$, and leaves the contact open. Positive thermal
coordinates remain strictly positive at every finite update, while closing now
requires $b'\leq0$. Reclosing is excluded. The test stops at this proved
boundary rather than timing out.

There are **64 openings and 63 closings**, because the run starts closed and
ends open. Counts agree when starting and ending contact states agree. This
is loss of modeled cycling, not a UEF-cessation finding. Later deterioration
does not exclude a hypothetical earlier qualifying interval, and lack of
repair is not an independent universal disqualifier.

## Event-to-event continuation

The [relation harness](src/check_relations.py) implements an independent
fixed-mode affine predictor of the next native contact event. For native
one-step law $F$, define:

$$ \tau(x)=\min\{k\geq1:q(F^kx)\ne q(x)\},\qquad G(x)=F^{\tau(x)}x. $$

When no next event exists, $\tau=\infty$ and $G$ is undefined. Until an event,
$q$ and $w$ stay fixed, so:

$$ y_j=A^jy_0+\sum_{i=0}^{j-1}A^iUq. $$

A first opening at update $k$ requires $b_j+w<2$ for each $1\leq j<k$ and
$b_k+w\geq2$. A first closing requires $b_j+w>1$ before $k$ and
$b_k+w\leq1$ at $k$. Here $b_j$ is the sensor coordinate of $y_j$.
For fixed event time and source mode these are affine inequalities in the
initial thermal/material coordinates. At the event:

$$ G(x)=(y_k,1-q,w+\epsilon q). $$

R6 compares these event endpoints with native stepping and composes them
through the complete produced endpoint. Apparatus probes include threshold
equality, reversed gradients, zero/positive thermal boundaries, pre-worn
states and large wear. The predictor distinguishes a censored finite search
from non-occurrence justified by a domain proof. It does not yet enumerate
the full continuous source domain into event-time regions; that remains a
possible extension, not an unimplemented basic predictor.

## Multiple descriptions of one occurrence

The same native edge $(x,F(x))$ has physical, process and regulatory
descriptions. Descriptions neither multiply the occurrence nor cause its
successor. Contact-only, displacement-only and sign-only views omit source
conditions; process activity omits the full state in general; guard margins
omit complete eligibility. Even joint physical/regulatory signs remain lossy.

Inspect the [one-occurrence explorer](explorers/signatures/occurrence.html).
The [signature overview](explorers/signatures/index.html) connects all three
descriptive experiments.

![One occurrence](figures/signatures/one-occurrence.svg)

Each 512-edge variant has 9 physical, 11 regulatory and 13 joint signatures,
with 14 physical and 20 joint adjacency types. Four physical classes split
across regulatory classes. Ticks 3 and 15 share physical sign `+++00` but
have regulatory signs `0++++-` and `0+-++-`. All counts are observed, not an
exhaustive vocabulary or complete reachability result.

The [collision explorer](explorers/signatures/collisions.html) shows that
equally closed contacts can have different next states. A projected relation
can record both outcomes without actual branching at a complete source.
An invertible coordinate change $u=(h-2r,r,b,q,w)$ preserves the full law
under conjugacy while changing sign labels in 414 of 512 edges in each mode.
Realized signs depend on coordinates and justified physical typing; they are
not automatically canonical structural or phenomenal signatures.

Use the [temporal-grain explorer](explorers/signatures/temporal.html) for ordered
patterns, net displacement and event windows. Net signs can conceal reversals.
Repeated signs are not repeated states or subject continuity. Pooled edges
cannot be composed without compatible complete intermediate states.
The earlier [wear-layer history explorer](archives/explorers/choice-history.html)
places native event paths against the nominal wear-indexed domain. Its
common-source assumptions and compression counterexample are described in
the backgrounder's inherited-geometry section.

## Testing the relations and interpreting the output

The [test protocol](tests/protocol.md) declares fixtures, interventions,
predictions and decision rules. The [harness](src/check_relations.py) imports
native stepping and separately records supplied-input interventions, responsive
relocation and completed-state installations. It adapts the
[Life relation tests](../../game-of-life/research/relations.md) without an
independent organization classifier.

| Comparison | Bounded model finding |
| --- | --- |
| R1: contribution and return | Initial contact difference propagates through heater and room to a sensor difference $1/128$ at update three, after the gates have agreed again; thermal changes also alter switching |
| R2: compatibility | Common-root guards $3/2,7/4,7/4,2$ give contacts `1,1,1,0`; individually compatible changes jointly require opening |
| R3: upkeep/restoration | Native cycling, passive loss under interrupted supply, resumed cycling after restoration, and matching installed endpoints with different production histories |
| R4: supplier comparisons | Fixed replay loses intervention responses; responsive relocation preserves the return while reading contact/sensor; the directed photodiode is an independent-supply control |
| R5: inheritance | Wear affects later switching, an inert counter does not, and a matched-state material edit changes the next contact |
| R6: event composition | Reduced descriptions lose predictive distinctions; affine event predictions match native endpoints; censoring differs from exclusion; active wear reaches the 6296 boundary |

All six comparisons returned `SUPPORT` before and after consolidation. Fresh
evidence has the same relation findings, decisive witnesses and trace hashes
as the pre-refactor capture, with new source/path fingerprints.
`SUPPORT` means the comparison obtained its declared witness, not that the
theory or full qualification is proven. `PASS` means an apparatus or
verification check succeeded. Ninety rational one-step probes qualify the
adapters/event predictor; four adverse tests exercise corruption and rehashing,
supplier labels, exclusion versus censoring, and installed-state provenance.

For initial thermal values $1/2,1,3/2$, the upkeep fixtures gave respectively
14/14/15 native switches, zero interrupted-supply switches, and 12 resumed
switches each after restoring supply at cut 64. Installing the native state
at cut 64 gives 13 later switches in each fixture and an installation record.
Removing heat alone cannot prove membership: external support may also be
indispensable.

A capture has 24 trace files and 16,543 updates. Exact preparations and ordered
actions reconstruct every state; rational hashes bind sources and successors,
and short decisive witnesses include full values. Verification checks inventory,
fingerprints, replay and findings without rewriting saved bytes. Existing
output directories are refused. These are development/reconstruction results,
not blind confirmation, independent personnel review or physical experiments.

## UEF correspondence and remaining qualification

The [Lean model](../../lean/thermostat-explained.md) translates this recurrence
and checks bounded return, joint-guard, supplier and wear results, plus general
native contact-event balance. Its 104 endpoint comparisons agree with the pinned
Python engine. This is not a formalization of the complete R1–R6 experiment set
or a proof of the qualification obligations below.

The positive evidence concerns activity producing and changing its continuation
conditions. The [Specification](../../../IER/IER-specification.md#unified-experiential-field-uef),
[Intrinsic Closure](../../../IER/IER-intrinsic-closure.md),
[Processes](../../../IER/IER-processes.md#the-full-membership-relation),
[Ownership](../../../IER/IER-ownership.md), and
[Continuity](../../../IER/IER-continuity.md#physical-stage-continuity)
retain their full conditions.

| Obligation | Current evidence | Remaining argument |
| --- | --- | --- |
| Contribution | Exact thermal/contact/material effects | Constitutive contribution to the identified intrinsic restriction |
| Global bearing | Return constrains local continuation | The same restriction must be intrinsically and globally borne |
| Joint resolution | Compatibility and failures of specified independent suppliers | Non-externalizable resolution, beyond interacting responsive processes |
| Diachronic uptake | Stored heat, hysteresis and effective wear | Owned uptake and physically justified irreversible inheritance |
| Common typing | Declared variables, interval, ordering and interventions | Preserve this typing through stronger claims and changed boundaries |
| Self-sustenance | Repeated generation of switching conditions | Maintenance of constitutive constraint, not only regulated activity |

An independent thermal supplier cannot reproduce the R1 pair from fixed
supplier conditions without contact dependence. A remote module that retains
heater/room dynamics and reads the contact/sensor retains that return rather
than demonstrating independence. These are specific findings, not exhaustive
ownership or membership proofs. The [directed photodiode](../photodiode/explanation.md)
has a stronger negative at its exact pair boundary: $S'=u,D'=S$ has no detector
return and needs no detector model. Neither case classifies arbitrary devices.

Canonical $S,T,R$ distinguish configurations, lawful flow and a physically
typed regime restriction $R\subseteq T$. Arbitrary contact writes do not
establish a physical baseline $T$. Frozen and active deterministic graphs are
alternative laws, not automatically nested restrictions. Singleton support
neither proves nor disproves qualification; the withdrawn all-partitions
support-factorization criterion is not reinstated.

The model supplies non-zero-duration regulatory histories, not all four UEF
conditions or full numerical subject continuity. Forward determinism and wear
do not prove unique qualifying predecessors, continuous owned closure or the
full continuity conjunction. The unresolved task is the physical
membership/ownership interpretation of switching compatibility, without an
extra phenomenal ingredient or independent unity detector.

## Interacting semaphores

Two copies can interact through $J=\kappa(r_1-r_2)$. Their room updates gain
$\mp J/16$; local sensor/contact/wear rules and source-state ordering stay
unchanged. The coupling cancels from the combined energy budget.
$0\leq\kappa\leq57/4$ suffices for nonnegative thermal update coefficients.

![Coupled thermostats](figures/semaphores/coupled-thermostats.svg)

The [two-regulator simulator](src/simulate_semaphores.py) uses floating point,
starts at $(1,1,1,1,0)$ and $(1.8,1.8,1.8,1,0)$, defaults to $\kappa=0.8$,
and checks energy balance and positivity. It remains exploratory rather than
sharing the single-regulator exact relation-suite qualification.

![Coupled history](figures/semaphores/simulation.svg)

The process-condition matrix has local blocks, a coupling column and a
coupling-condition row. Direct cross-regulator blocks remain zero; influence
passes through the coupling process.

$$ \Delta z_1=(H_1+47B_1-D_1-J)/64+\epsilon_1O_1,\qquad \Delta z_2=(H_2+47B_2-D_2+J)/64+\epsilon_2O_2. $$

![Influence blocks](figures/semaphores/influence-blocks.svg)

For a network, room $i$ acquires
$-\sum_j\kappa_{ij}(r_i-r_j)/16$, with symmetric nonnegative couplings.
$\sum_j\kappa_{ij}\leq57/4$ suffices for positivity. Binary gates have a
nominal $2^m$ configuration vocabulary, not proven reachability or unity.

Source gating changes forcing. Pathway gating could instead change connections,
for example $J=\kappa q_3(r_1-r_2)$; the third gate needs a physically
justified switching mechanism. General $y'=A(q,w)y+u(q,w)$ is a new model
family; nonlinear finite condition changes cannot simply reuse constant $K$.
Synchronization, coordination, renewal and intrinsic ownership remain distinct.

## Reproduction and generated files

Run from the repository root:

| Command | Owns |
| --- | --- |
| `make -C apps/machines check` | Model/browser, photodiode and relation checks |
| `make -C apps/machines check-relations` | Six exact comparisons and adverse evidence tests |
| `make -C apps/machines thermostat-research` | Current data, figures, explorer references and coupled example |
| `make -C apps/machines/thermostat archives-data` | Archived choice, directional and inherited-geometry tables/companions |
| `make -C apps/machines/thermostat/archives check` | Archived v1/v2 model checks |

Current tables and summaries are ignored outputs in
`data/{regulator,signatures,semaphores}/`; archived ones are in
`archives/data/{choice,directional,inherited}/`. All 54 formerly tracked CSVs
are generated, not maintained inputs. Builders create missing directories.
Browser reference JavaScript and explanatory SVGs remain tracked so explorers
open without a build or server. Python 3 and Node.js run checks; Graphviz
rebuilds graph figures.

All 54 CSVs were regenerated and compared with the former tracked copies:
their parsed headers, rows and values agree exactly. Differences in some
archived file bytes are line endings. Current and archived builders, both
model/browser checks and the full six-relation suite passed in the new layout.
The complete Machines check also passed in a clean temporary copy with every
generated data directory omitted. All eleven explorer pages are linked from
this explanation and their resources resolve without those outputs. Fresh
evidence replay, repository `check-all` and `policy` passed; no model source
bytes or numerical relation results changed in the consolidation.

```sh
make -C apps/machines research-relations OUTPUT_DIR=../../build/thermostat-relations-current
make -C apps/machines verify-relations RUN_DIR=../../build/thermostat-relations-current
```

Relative paths resolve from `apps/machines`. Earlier evidence keeps its old
source/protocol fingerprints. Reproduce those versions at the corresponding
Git revision, or create a new bundle for this layout; do not refresh old hashes.
The consolidated capture is `build/machines-relations-consolidated-2026-12-13/`
at the repository root, with summary SHA-256
`3472eff6c11577f864ebd5d7ba9b6af285f67cf7186bad947a3a9d3a39f16d88`.

## Remaining work

### Complete the positive-witness argument

The thermal-return comparison starts from the default v3 state with wear frozen.
Record the native room temperature for 64 updates. For the control, take each
[ordinary v3 step](#exact-recurrence-and-update-order) and replace the next room
coordinate with the recorded value for that update. The two baseline runs
agree in all state coordinates for the 64 updates.

| Initial intervention | First room-temperature difference | First sensor-temperature difference |
| --- | --- | --- |
| Open the contact | Update 2, native `1927/2048` and replay `1991/2048` | Update 3, native `8023/8192` and replay `8087/8192` |
| Raise the sensor coordinate from `1` to `9/8` | Update 1, native `497/512` and replay `31/32` | Update 2, native `2177/2048` and replay `17/16` |

The replay supplies the same room-temperature trace under both interventions.
The native room responds to each intervention, and the changed thermal return
affects the later sensor state. These are exact model results in normalized units.

Switching compatibility is the identified candidate restriction. The remaining
task is to justify its intrinsic generation, global bearing and
non-externalizable resolution, using the delivered R1–R6 evidence without
renaming reciprocal influence as full membership. Identify the physical bearer
and process roles; a state coordinate does not automatically name a participant.

For each proposed participant, supply one same-scope argument for contribution,
bearing, joint resolution, uptake and common typing. Link each premise to an
equation, intervention witness or explicit physical assumption. Reuse the
active/frozen and matched-wear comparisons and specify new boundary variations
as actual input laws. A contact-independent thermal supplier fails the tested
contract; a responsive relocation retains return. Neither exhausts all
possible boundaries or resolutions.

Explain what constitutive organization is maintained, against which relevant
loss, and by which activity. Temperature regulation, preservation of machinery
and renewal of material are distinct. A claim of actual machinery renewal needs
a bearer, loss and renewal mechanism; an additional repair module is not a
universal qualification requirement. A justified negative or an exact unresolved
clause is an acceptable disposition of this investigation.

Full numerical continuity remains separate: continuous owned closure,
operational production, typed irreversible inheritance, operation-mediated
change and unique qualifying predecessor/successor must hold together. The
run's forward determinism and effective wear cannot replace that conjunction.

### Extend the mathematics where the claim requires it

The bounded exact event predictor and its Make target are delivered. A complete
partition by first-switch time, exact feasible-region witnesses and operating
domain analysis would extend it. Retain all earlier guard inequalities and
compatible full endpoints when doing so. Finite search failure is not permanent
exclusion, and nominal feasibility is not reachability from the default state.

Any stronger restriction comparison needs a physically typed common baseline
$T$ and operative $R\subseteq T$. Arbitrarily prescribed contact positions
are conditional calculations, not demonstrated native alternatives. A
nonnegative process-net encoding would also have to preserve simultaneous
source fluxes and obligatory guard ordering; a generic firing engine is optional.

### Qualify architectural and physical extensions

The coupled-regulator simulator is outside the single-model relation suite.
Before relying on a stronger network result, check zero-coupling equivalence,
internal coupling-energy cancellation, the nonnegative-coefficient bounds and
source-state guard ordering. Synchronization or correlated switching does not
establish one owned operation. Pathway gates, state-dependent couplings and
material renewal need new explicit mechanisms and separate validation; do not
silently insert them into v3 or treat them as prerequisites for the single-loop
assessment.

Physical transfer needs an identified apparatus, measured thermal response,
contact mechanics and delay, load, and a measured interpretation of wear.
These tests can validate the modeled dependencies for that apparatus; they do
not directly measure experiential identity. New interventions must preserve
the candidate restriction being tested or explicitly declare a changed scope.

`todo-310` and `todo-311` retain author-review and extension ownership.
Consolidation changes presentation, paths and build organization, not canonical
meanings, task completion, acceptance or certification.
