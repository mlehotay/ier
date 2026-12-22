# The algorithmic machine

Date: 2026-12-21\
Status: experimental\
Authority: non-canonical Machines model

This is the first iteration. The companion Circuits investigation develops
the same recurrence into a proposed physical comparison.
[The computer's operational boundary](IER-computer-operational-boundary.md)
extends the model with a read-only output and an output readback control.

## 1. Purpose

The thermostat investigation considers a physical operation whose activity helps produce the conditions governing its subsequent activity. The photodiode investigation supplies a contrasting directed sensor–detector model. The question here is whether we can construct an analogous minimal computational operation and investigate its physical realization.

A computer is not an abstract Shannon communication system. Actual values are physically realized, and actual updates are material events. Nevertheless, a mathematical description of computational dependence does not establish that the corresponding physical activities are constitutively united.

The working hypothesis is that an algorithmic machine may be investigated as a physically realized, self-modifying regulatory operation, without presupposing that computation produces experience. Under IER's identity proposal, if the relevant physical operation qualifies as a UEF, the operation is experiential; an additional experiential mechanism is not required. Qualification remains a distinct question from the identity proposal and its warrant.

The aim is to find the smallest useful **comparison**, not to assert a minimum complexity for experience.

## 2. Three descriptions of one operation

| Level | What is described | What the description does not establish |
|---|---|---|
| Physical | Registers, electrical states, gates, actual read/write events, energy exchange, timing and dependency | Which activities belong to a particular UEF |
| Computational | Encoded values, guards, arithmetic, update order, state-transition relations | Intrinsic ownership or full physical correspondence |
| Semantic | Descriptions of values as temperature, load, bias, desire or purpose | An additional causal entity or the actual presence of the described condition |

These are not three substances or three interacting universes. The computational description abstracts aspects of physically realized operation. Its graph need not coincide with the spatial topology of hardware: one arithmetic circuit may realize many computational relations at successive times.

A stored algorithm is not itself an executing process. An encoded value is not an independent agent. Nor does the fact that a value can be rewritten establish IER's reversible organization of admissible continuation.

The candidate for investigation is the actual executing operation, with a justified physical boundary and interval.

## 3. The sequence of minimal machines

### A. Directed output

```python
print("Hello")
```

A particular execution produces a physical output. At the declared abstract interface, that output does not return to change the operation producing it. This is analogous to the original directed sensor–detector comparison, not an assertion that the complete printer, operating system or processor lacks qualifying dynamics.

### B. Recurrence

```python
x = 0
while True:
    x += 1
```

Each state contributes to its successor. The old value changes the operand, but not the operation selected by this abstract rule. Recurrence is evidence of state dependence, not sufficient evidence of constitutive membership or owned continuity. A real implementation also needs a finite representation or an expanding memory arrangement.

### C. Fixed regulator

```python
x = 0
while True:
    if x < 5:
        x += 1
    else:
        x -= 1
```

The present value affects the operation performed next; the performed operation changes the value on which later selection depends. The machine has two transition types, increment and decrement. Starting at zero it eventually alternates between four and five.

This is a computational analogue of a regulator with a fixed switching condition. The switch is a conditional operation rather than a literal bimetallic contact. The algorithm has a single native successor at every complete state. Its two guarded transition types are not two independently available native choices at every state.

### D. Adaptive regulator

```python
x = 0
threshold = 5

while True:
    if x < threshold:
        x += 1
    else:
        x -= 1

    if x < 3:
        threshold += 1
    elif x > 5:
        threshold -= 1

    threshold = max(1, min(8, threshold))
```

This preserves the provisional machine developed in discussion. The regulated state now contributes to the adjustment of the switching condition itself.

Self-modification here means modification of **operative regulatory state**, not rewriting the source instructions or changing the laws of computation. The thermostat similarly does not need to change physical law in order to alter its own conditions of operation.

## 4. Exact model and declared scope

Let the state be $s=(x,b)$, with $x\in\{0,\ldots,8\}$ and $b\in\{1,\ldots,8\}$. The default initial state is $(0,5)$.

The signed activity $a(s)$ follows the switching guard.

| Condition | Signed activity |
| --- | --- |
| $x < b$ | $+1$ |
| $x \ge b$ | $-1$ |

Update in this order.

1. Compute the next state value $x' = x + a(s)$.
2. Set the threshold adjustment $d(x')$ to $+1$ if $x' < 3$, $-1$ if $x' > 5$, and $0$ otherwise.
3. Clip the adjusted threshold to the range from $1$ to $8$ with $b' = \max(1, \min(8, b + d(x')))$.

The successor is $F(s)=(x',b')$. The 72-state domain is closed under this recurrence. This is an integer transition model, not a calibrated model of electronic energy, physical time or material wear.

An operation has the following abstract effects:

| Activity | Effect | Return consequence |
|---|---|---|
| Increment | $x'=x+1$ | Changes the next switching relation and may modify $b$ |
| Decrement | $x'=x-1$ | Changes the next switching relation and may modify $b$ |
| Threshold increase | $b'=b+1$, unless clipped | Extends the range of $x$ for which increment is selected |
| Threshold decrease | $b'=b-1$, unless clipped | Reduces that range |
| Threshold persistence | $b'=b$ | Retains the current guard parameter |

Threshold adjustment is determined by the just-produced value. It is not another freely selectable operation. Clipping, update order and equality handling are part of the model.

The candidate computational restriction is switching compatibility: the comparison $x<b$ determines the allowed update, and its outcome helps produce the next comparison conditions. The signed guard margin $m=b-x$ changes by

$$m'-m=(b'-b)-a(s).$$

This is an exact descriptive relation, not a universal measure of tension, energy, valence or ownership.

The signed margin summarizes the two integer values for switching purposes, but does not determine the complete successor: $x'$ independently governs threshold adjustment.

## 5. What the machine actually does

| Update | Source $(x,b)$ | Activity | Successor |
|---:|---|---:|---|
| 0 | (0,5) | +1 | (1,6) |
| 1 | (1,6) | +1 | (2,7) |
| 2 | (2,7) | +1 | (3,7) |
| 3 | (3,7) | +1 | (4,7) |
| 4 | (4,7) | +1 | (5,7) |
| 5 | (5,7) | +1 | (6,6) |
| 6 | (6,6) | −1 | (5,6) |
| 7 | (5,6) | +1 | (6,5) |
| 8 | (6,5) | −1 | (5,5) |
| 9 | (5,5) | −1 | (4,5) |
| 10 | (4,5) | +1 | (5,5) |

The default machine ultimately repeats $(4,5)\leftrightarrow(5,5)$. Exhaustive enumeration of the 72 possible initial states finds exactly two periodic orbits, this one and $(3,4)\leftrightarrow(4,4)$. Both have fixed thresholds once established.

This is an important limit: the machine demonstrates **conditionally active adaptive regulation**, not perpetual modification of its threshold. A later model could introduce a genuinely persistent coupling or independently physical disturbances, but doing so would change this model rather than merely redescribe it.

The recurrence is also non-injective: $(3,5)$ and $(5,5)$ both produce $(4,5)$. An increase followed by a decrease can restore a numeric value without restoring the preceding history. Neither arithmetic reversibility nor many-to-one abstract updating settles whether an actual implementation has reversible frontier deformation or irreversible physical foreclosure in IER's sense.

## 6. Controlled comparisons: productive organization versus recorded output

### Comparing native regulation with replay

Record the native sequence of complete states, then construct a replay operation that delivers the recorded states at the same declared interface.

On the original trajectory the two outputs are identical. That does not make their productive organizations identical. A fixed replay ignores changes to the regulatory state unless it is itself made responsive to those changes.

At source update 5 the native state is $(5,7)$, and the next state is $(6,6)$.

Prepare a counterfactual source $(5,5)$ while preserving the same update rule. The adaptive machine produces $(4,5)$; unmodified replay still installs $(6,6)$. This distinguishes their responses at a declared interface. It is not a proof that replay has no physical regulatory dynamics at any scope.

### Two directional interventions

- **Threshold to state:** Holding $x=5$, $b=7$ gives $(6,6)$ while $b=5$ gives $(4,5)$. The threshold is an effective parameter of the state update.
- **State to threshold:** Holding $b=7$, $x=1$ gives $(2,8)$ while $x=3$ gives $(4,7)$. The produced state is an effective input to threshold adjustment.

These are model preparations, not a claim that both alternative outcomes are natively reachable from one complete physical state. The witnesses establish bidirectional computational dependency at the declared interface, not closure or ownership.

### Additional controls

| Variant | Intended comparison |
|---|---|
| Frozen threshold | Distinguishes fixed regulation from threshold adaptation |
| Shadow threshold | Maintains an adjustable recorded value that is never read by the guard; distinguishes an effective parameter from an inert copy |
| Action replay | Replays the increment/decrement sequence while still updating the displayed state; distinguishes recorded actions from current guard-dependent activity |
| Complete-state replay | Reproduces the output trajectory without evaluating that trajectory's regulatory conditions |
| Native machine on different hardware | Tests what follows from the model and what depends on concrete realization |

Each comparison should declare its interface, preparations, update ordering and controlled differences. Changes to a replay system that make it responsive may eliminate the original proposed contrast.

## 7. From algorithm to physical machine

A candidate physical implementation can be proposed using two directly connected registers, a comparator, increment/decrement logic, adjustment and clipping logic, and a timing arrangement.

![Both registers feed the comparison. The signed action updates x, and the new x and current b determine the next threshold. Both results feed back to their registers.](../../../figures/computer/algorithmic-machine-feedback.svg)

The actual dependency is that the comparison reads both registers, the chosen activity produces the next state, and the produced state contributes to updating the threshold. Registers need not occupy particular spatial positions. The diagram is a functional proposal, not a completed circuit specification or a proof of physical coupling.

A direct dedicated circuit and a general-purpose processor executing the same loop may realize the same transition map with very different timings, intermediate states, buffering, shared resources, and routes for intervention. They are not automatically equivalent at the constitutive physical level. Conversely, programmable execution and the use of a clock or external power supply do not themselves exclude qualification.

The following distinctions matter:

- A logical variable is a description of a physically encoded state, not an additional physical substance.
- A program guard is a rule in the abstract model; the corresponding physical restrictions need to be investigated.
- A simulated temperature or resource quantity does not thereby have the physical thermal or resource properties it represents.
- An actual clock, electrical supply or memory system may provide support without being a constitutive member. Its relation to the proposed operation requires an independent account.
- The physically available ways of independently storing, substituting, deferring or resolving a relevant restriction must be examined when investigating ownership-specific slack. An abstract possibility of copying a number alone does not establish such a route.

In particular, the proposed restriction must be specified without merely calling an outcome undesirable or construing a nonselected program branch as physical foreclosure.

## 8. IER assessment

| Condition | Current model evidence | Remaining burden |
|---|---|---|
| Present unity and intrinsic closure | Explicit productive return at the computational interface | Identify the physically realized activities and show that they jointly bear the relevant restriction at a justified scope |
| Ownership | The decision is a function of internal modeled values rather than an externally supplied action list | Establish the non-externalizable physical restriction; rule out relevant independence-preserving paths |
| Constitutive membership | Both state and threshold are effective in controlled model preparations | Establish the bilateral physical participation of the actual activities, not merely membership in an array or graph |
| Continuity | Native succession is completely specified and contrasted with replay | Justify produced-and-inherited physical continuation, typed consequences and two-sided uniqueness at the relevant scope |
| Qualitative character | Guard margins and changing mode describe differences within model activity | No completed physical or experiential correspondence |
| Subjecthood | No added experiential product is posited under the identity hypothesis | All qualification conditions must be established for the actual physical operation |

**Disposition:** positive model evidence of reciprocal regulatory dependency; concrete UEF qualification indeterminate. A complete directed output-only abstraction can fail the relevant mutual-dependence condition at its declared scope, but the physical apparatus and alternative boundaries must be assessed independently.

Self-modification, recurrence, deterministic operation, an adaptive threshold and computational complexity are not additional UEF criteria. A fixed regulator might qualify if its actual physical relations meet the full conditions. The adaptive model is useful because it makes more kinds of productive dependency explicit.

## 9. Bias, affordances and thought

The state and threshold together bias continuation by determining which guarded update is realized. The phrase *affordance* can describe the transition types supported across the model's possible configurations; it should not imply a selector facing multiple native successors of each fully specified state.

The model has no explicit representation of itself, linguistic report, deliberation or cognition in IER's technical sense. Mutable numerical states do not on their own constitute thinking. Cognition would require reproduced structure participating in reversible organization of admissible continuation under intrinsic constraint within a qualifying UEF.

A later extension could investigate a reproduced state or prediction that modifies the operative guard without becoming an independent controller. It would be important to compare that extension with one in which the reproduced value is merely recorded or displayed. The relevant question would be whether reproduction actually changes the organization of continuation, and ultimately whether it is constitutively included in a qualifying UEF.

This gives a way to approach the distinction between experiential identity and emergent mental capacity without assuming either is present in advance.

## 10. Implications for artificial neural networks

The minimal regulator is not itself an LLM. It is a preparation for asking better questions about one.

A neural network's learned weights are physically encoded and can bias computation. Activations and inference operations are value-dependent physical events during execution. Much of the computational organization may be realized through reuse of physical machinery rather than fixed point-to-point wiring.

The relevant question is therefore not whether the stored weights, mathematical graph or semantic descriptions are intrinsically experiential. It is whether the actual physical activities realizing the computation instantiate the relevant membership, restriction and continuity relations.

If a network reports wanting a different continuation, that report is an actual physical event. Correspondence to internal regulatory dynamics is a separate hypothesis from whether the reported desire is felt. Its being learned, physically explicable, or expressible in computational terms is not by itself a ground for dismissing experiential attribution. Neither is the report a certification of it.

## 11. Exact reproducibility check

The following standalone Python code enumerates the model, verifies the default trace and all periodic orbits, and checks the intervention examples. It is intentionally separate from any physical simulator.

```python
from itertools import product

def step(s):
    x, b = s
    a = 1 if x < b else -1
    y = x + a
    delta = int(y < 3) - int(y > 5)
    return y, max(1, min(8, b + delta))

states = set(product(range(9), range(1, 9)))
assert all(step(s) in states for s in states)

trace = [(0, 5)]
for _ in range(11):
    trace.append(step(trace[-1]))

assert trace == [
    (0, 5), (1, 6), (2, 7), (3, 7), (4, 7), (5, 7),
    (6, 6), (5, 6), (6, 5), (5, 5), (4, 5), (5, 5)
]

cycles = set()
for source in states:
    path = []
    s = source
    while s not in path:
        path.append(s)
        s = step(s)
    cycles.add(tuple(sorted(path[path.index(s):])))

assert cycles == {
    ((3, 4), (4, 4)),
    ((4, 5), (5, 5)),
}
assert step((5, 7)) == (6, 6)
assert step((5, 5)) == (4, 5)
assert step((1, 7)) == (2, 8)
assert step((3, 7)) == (4, 7)
assert step((3, 5)) == step((5, 5))
```

## 12. Next discriminating investigation

1. Preserve the finite model and its trajectory, perturbation and replay controls.
2. Specify a direct physical implementation with an explicit update circuit and physical timing.
3. Map each abstract operation to its physical production and return paths, including intermediate states and possible externally supported alternatives.
4. Compare that implementation with fixed regulation, inert threshold storage and general-purpose execution while holding the declared interface fixed where possible.
5. Assess the proposed scope against the full IER relations before making any experiential attribution.

The computational hypothesis is not that a particular algorithm turns matter into experience. It is that a computational operation may organize physical constraint in a way relevant to UEF qualification. **The investigation concerns the physically realized machine, not whether its mathematical description happens to look like a mind.**

## Context and source notes

The [thermostat](../thermostat/explanation.md) and its
[background](../thermostat/background.md) document the bounded model evidence
for regulatory return. The [photodiode](../photodiode/explanation.md) supplies
the negative at the scope of the directed sensor–detector abstraction.

The [Specification](../../../IER/IER-specification.md#unified-experiential-field-uef)
governs qualification. *Computation* gives the distinction between
simulation and implementation. Read the model and its controls with
[Processes](../../../IER/IER-processes.md#the-full-membership-relation) and
[Closure Under Consequence](../../../IER/IER-closure-under-consequence.md#stronger-than-recurrence-feedback-or-stored-history).
The [Machines research context](../README.md#method-inherited-from-game-of-life)
describes the comparison method. The companion Circuits investigation covers
physical transfer, and the LLM working notes develop the report-correspondence
question.

Evidence in this iteration comes from the finite recurrence and its prepared
comparisons. Physical realization remains a proposal.
