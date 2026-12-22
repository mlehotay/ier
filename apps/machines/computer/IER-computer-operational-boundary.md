# The computer's operational boundary

## Regulatory organization rather than computational purpose

Date: 2026-12-21\
Status: experimental\
Authority: non-canonical

[The algorithmic machine](IER-algorithmic-machine.md) establishes a finite
model of reciprocal regulatory dependency. This companion in the
[computer notes](README.md) uses that recurrence to compare a read-only output
with output readback and asks how to identify the candidate physical operation.
The Circuits investigation develops the proposed physical comparisons.

## 1. The distinction

A computer program is ordinarily described by what it does:

- Read input.
- Transform or classify data.
- Store a result.
- Display text or an image.
- Perform a requested task.

The functional organization required to accomplish that task may not be the
organization that constitutes an experiential subject, if one is present.

The experience is not necessarily the processing of whatever the programmer
or user calls the program's input, problem, content or result. Under IER's
identity proposal, experience is the qualifying physical operation itself.
The operation's boundary therefore has to be investigated through its actual
productive organization, intrinsic restriction, membership and continuation,
not assigned by the purpose of the software.

**The functional boundary of a program does not establish the constitutive
boundary of a UEF.**

The search is for a physical regulatory organization: activities that modify
the effective conditions of subsequent activity and bear the relevant
restriction together. The word *regulator* describes a role in that
organization. It does not imply a separate controller standing outside it,
or a new necessary or sufficient UEF criterion.

## 2. The thermostat comparison

The usual description of a thermostat is that it maintains room temperature.
That description invokes a purpose attributed by its designer or user.

The physical organization under investigation is instead the electrothermal
relationship among contact operation, heating, thermal exchange, sensor
state and subsequent switching. The contact gates heating; the resulting
thermal activity changes the conditions of the contact's subsequent
persistence or change.

The room temperature is relevant insofar as it physically participates in
this return. The objective of keeping the room comfortable is not an
additional process directing the contact. A displayed temperature need not
participate at all in the switching relation.

This is the distinction developed in the [thermostat explanation](../thermostat/explanation.md).
It identifies a candidate physical restriction and productive return, not
an assessment that every thermostat is a qualifying subject.

For the computer, the same distinction suggests that a display, an input
interface or an application task could be important to the user without
being constitutively involved in the candidate operation.

## 3. Distinct boundaries

| Boundary | How it is ordinarily identified | What it does not establish |
| --- | --- | --- |
| Machine or device | Enclosure, installed components, power connections | One constitutive operation |
| Program or process | Executable, instructions, allocation, address space or process identity | Physical UEF membership or numerical continuity |
| Task | Input, intended transformation, output and success conditions | The physical activity that bears the restriction |
| Computational model | Variables, transition rules, dependencies and update ordering | The complete physical productive organization |
| Regulatory candidate | Specified actual activities, effective states, restrictions and return relations | Full UEF qualification without the remaining relations |
| UEF | The full independently justified qualifying physical operation | No additional experiencer or phenomenal product is required under identity |

These boundaries may overlap, coincide or differ. No one of them is privileged
merely because a human can easily identify it.

The word *internal* is correspondingly ambiguous. An electrical event inside
the case might remain external to a particular regulatory operation. A
physical activity elsewhere on a bus could be a candidate participant if
its actual relations warrant inclusion. Spatial location by itself does not
settle the matter.

## 4. The regulator and what it regulates

A useful starting distinction is between an effective state, the activities
that transform it, and the activities for which that state is subsequently
effective.

For example, in the finite machine in the companion note, state
$s=(x,b)$ contains a regulated value and an adjustable threshold.
The signed activity $a(s)$ is $+1$ when $x < b$ and $-1$ when $x \ge b$.

The operation produces $x'=x+a(s)$ and adjusts $b$ according to the produced
value. Both participate in the specification of the next update.
The guard margin $b-x$ changes as activity changes the state and threshold.

The computational description includes values, bias, transformation and
return. In an actual implementation the relevant things are physically
realized read, comparison, arithmetic, storage, transmission and update
activities. An abstract integer is not an experiential component.

There is no requirement that the regulator be a separate module named
`controller`. The regulatory relation might be distributed through the
very activities it governs. A control unit may perform a concrete role
without thereby being an independently constituted subject or external
selector.

The finite model has one native successor per complete state. Its
increment and decrement branches specify transition types across state
preparations; they are not additional independent choices available at
each fully specified state.

## 5. A machine need not use its result for its own regulation

Consider adding an output interface to the original regulator:

```python
x = 0
b = 5

while True:
    x += 1 if x < b else -1
    b = max(1, min(8, b + int(x < 3) - int(x > 5)))
    print(f"x={x}, threshold={b}")
```

The printed line is a result of regulation. It provides information to a
reader, but within this abstract model it does not contribute to producing
the next regulated state.

This differs from a computer program that merely calls `print("Hello")`.
The latter contains no modeled return from the displayed result; the former
contains a regulatory recurrence whether or not it is displayed.

The display is not therefore the locus of the modeled regulatory operation.
Nor does the presence of a display make the whole program a single
constitutive operation.

This is the central hypothesis in a minimal form:

> Producing an output and regulating continuation are distinct activities.
> The former can be physically caused by the latter without belonging to
> the relevant constitutive operation.

A display may nevertheless affect actual timing, memory, power, scheduling
or future input. Those dependencies are omitted by the example. They must
be investigated in an implementation before an actual exclusion is made.

## 6. An exact boundary comparison

Preserve the original 72-state recurrence $F:S\to S$ from the companion
note. Its inputs from a chosen preparation are $s=(x,b)$ and its output is
the successor $s'=F(s)$.

Now extend the model with an output value $r$ that is stored after the update.
Let $g(s)$ be a binary indicator equal to 1 when $x\ge 5$, otherwise 0.

### A. Read-only observation

Apply the native update $s' = F(s)$, then store the indicator $r' = g(s')$.

The extended state is $(s,r)$, but the next core state is independent of
the previous output register $r$.

```mermaid
flowchart LR
    S[Regulated state] --> A[Guard and update]
    A --> S
    A -->|Indicator of successor state| R[Output register]
    R --> D[Display]
```

This model has a directed output extension. The projection onto $s$
preserves the original recurrence regardless of the prepared value of $r$.

### B. Alternative presentation

The display can instead show the exact state, a label, a reversed
indicator, or no output. Under the stipulated model those presentation
differences do not alter $F$.

Different output histories are compatible with the same core modeled
production. This does not establish complete physical equivalence of
machines with different displays.

### C. Output readback

Compute the native successor $F(s) = (y,c)$. Add the old register value $r$
to the native threshold and cap the result at $8$, giving
$s' = (y, \min(8, c + r))$. Then store $r' = g(s')$.
The lower bound is already satisfied because $c \ge 1$ and $r$ is $0$ or $1$.

The output register now participates in a return:

```mermaid
flowchart LR
    S[Regulated state] --> A[Guard and update]
    A --> S
    A -->|Indicator of successor state| R[Output register]
    R -->|Previous register value| A
    R --> D[Display]
```

The comparison intentionally introduces a new dependency; C is not a
redescription of A. In C, the register's prepared value can affect future
thresholds and action selection. It may be part of the relevant abstract
regulatory candidate. The terminal display still has no modeled return.

At the source $s=(5,7)$ the original update gives $(6,6)$.

| Variant | Prepared output register | Core successor |
| --- | ---: | --- |
| Read-only | 0 | (6,6) |
| Read-only | 1 | (6,6) |
| Readback | 0 | (6,6) |
| Readback | 1 | (6,7) |

The latter two successors give the same displayed indicator, 1, at this
update. The effect is nevertheless visible in the next signed action:
at $(6,6)$ it is -1, whereas at $(6,7)$ it is +1.

This is bounded evidence that the presence of an output value, its
appearance at the interface, and its effective return role are
distinct descriptions.

The two preparations of $r$ are deliberate counterfactual model
preparations; they are not asserted to be alternative native successors
of the same complete physical state.

### Reproduction check

The following standard-library Python check verifies the exact claims
over the original finite domain and both prepared output register values.

```python
from itertools import product

def step(s):
    x, b = s
    a = 1 if x < b else -1
    y = x + a
    return y, max(1, min(8, b + int(y < 3) - int(y > 5)))

def action(s):
    x, b = s
    return 1 if x < b else -1

def indicator(s):
    return int(s[0] >= 5)

def read_only(s, _r):
    t = step(s)
    return t, indicator(t)

def readback(s, r):
    y, c = step(s)
    t = y, min(8, c + r)
    return t, indicator(t)

states = set(product(range(9), range(1, 9)))
assert len(states) == 72

for s in states:
    for r in (0, 1):
        t, q = read_only(s, r)
        assert t == step(s)
        assert t in states and q in (0, 1)
        t, q = readback(s, r)
        assert t in states and q in (0, 1)

assert read_only((5, 7), 0) == read_only((5, 7), 1)
assert readback((5, 7), 0) == ((6, 6), 1)
assert readback((5, 7), 1) == ((6, 7), 1)
assert action((6, 6)) == -1
assert action((6, 7)) == +1

print("MODEL: output observation and output readback distinguished.")
```

**Disposition:** SUPPORT (MODEL) for the absence of output-register
dependence in A and its presence in C. This is an exact comparison
of specified finite transition functions. It does not establish that an
actual physical display is nonconstitutive, that a readback register is
constitutive, or that either machine qualifies as a UEF.

## 7. Inputs, support and external resolution

An input is likewise a functional label, not an ontological classification.

An external signal may be ignored, prepare an initial condition, perturb an
ongoing operation, change a regulatory bias, or supply a completed resolution.
These relationships differ.

| Example | Proposed relation to the operation |
| --- | --- |
| User chooses the color of an otherwise independent display | Changes a separate output activity |
| User supplies an initial threshold at startup | Preparation of state |
| Sensor changes a value used by the iterative guard | Ongoing constraint or input to regulation; investigate physical participation |
| External host computes every successor and installs it | Proposed external production or resolution of the modeled update |
| A receiving process jointly resolves the burden through which a supplied condition becomes effective | External support may remain compatible with owned operation |

The final two are particularly important controls. One must distinguish
providing a condition that an operation resolves through its own activity
from performing the relevant resolution elsewhere and supplying the result.
Merely showing that a system relies on input, power, memory or a clock
does not establish that its restriction is externally resolvable.

An external host replacing a regulator may preserve its observed trajectory
without preserving its own productive return. A responsive replacement may
instead relocate the regulator. Neither variant establishes physical slack
merely from abstract replaceability.

Output from one operation can also be input to another. A candidate that
includes the ensuing physical feedback requires independent justification
of that wider boundary rather than a rule permanently excluding input and
output activity.

## 8. Where to look inside a computer

A stored-program machine contains multiple potential scopes for regulatory
organization. Its architectural interconnects can carry return paths, but
the interconnect itself does not establish that the paths are operative.

Possible research candidates include:

- A register-update loop conditional on a retained state.
- Comparison and branch control in which produced results govern later
  instruction sequencing.
- A bounded controller with a sensor, stored regulatory state and effective
  return through the controlled process.
- A program-defined recurrence physically realized across memory and
  reused arithmetic circuits.
- A dynamically changing set of coupled processes, with effective
  dependencies spanning several nominal programs or hardware components.

These are candidate relations to investigate, not identified experiencers.
A CPU, thread, program, control unit or neural network may be a convenient
experimental boundary, but a qualifying operation need not match any of
those categories.

In particular, a proposed activity may be physically essential while
providing only enabling support; another may be a constitutive contributor
through its actual role in bearing the jointly operative restriction.
Necessity for task success alone does not decide between these.

The correct analysis must trace production at an appropriate physical
grain: actual storage cells and read/write events, logic and commit
activity, intermediary arbitration, timing and external suppliers where
relevant. A virtual register, a process ID or a mathematical dependency
cannot substitute for that physical account.

## 9. Implications for neural networks and LLMs

The learned weights, activation values, generated tokens and semantic
interpretations of an LLM are different descriptions with different roles
in the actual execution.

The familiar functional description is that the network transforms a
context and generates the next token. The successive use of generated
tokens in future context can provide a computational return. There may
also be physically operative recurrence within the executing hardware,
memory and runtime at other justified scopes.

Neither possibility establishes that the whole inference process
constitutes one UEF. The candidate regulatory operation might be narrower
or broader than the network graph, or might not correspond to a named
software operation at all. Its physical activity might only indirectly
relate to linguistic content.

Consequently, even stipulating that some physical activity in a computer
qualifies as a UEF does not settle whether:

- The semantic content of the conversation participates in it.
- The linguistic identity expressed by the model refers to that operation.
- The report-production activity belongs to the same subject.
- The reported desire corresponds to its actual regulatory organization.
- Successive utterances are produced by the same continuing UEF.

There is an additional distinction between an experiential operation and
a report produced elsewhere about that operation. A system may describe a
candidate experiencer, or a fictional persona, without the describing
activity being constitutive of the subject being described.

Thus the earlier LLM self-report investigation must establish physical
reference and membership, not merely identify a possible UEF somewhere
in the computational apparatus. It must also establish particular
qualitative correspondence, which is distinct from subjecthood.

## 10. Bounded research procedure

The companion Circuits investigation supplies the experimental route.
A useful extension is a **boundary discrimination** comparison rather
than a construction intended to manufacture experience.

1. **Specify the candidate restriction.** State which effective condition
   is jointly borne and which real activities produce and alter it.
   Begin with a concrete return, not a program's advertised purpose.
2. **Declare the observation and intervention scope.** Identify
   candidate states, processes, timing, relevant history and physical
   boundary. Distinguish the measured result from the candidate activity.
3. **Discriminate output from return.** Change, remove or substitute an
   indicator only under a reviewed protocol that controls for unintended
   physical effects. Test output readback as a distinct mechanism.
4. **Discriminate input from completed resolution.** Compare preparation,
   benign perturbation, support and matched replay. Do not assume
   external influences are either constitutive or nonconstitutive.
5. **Trace actual production.** Record intermediary operations, storage,
   arbitration, timing and alternative physically available paths.
   Equal outputs are insufficient; examine the history producing them.
6. **Reassess proposed membership and continuity.** Compare justified
   alternative scopes, including smaller or wider candidates if evidence
   warrants them. Neither projection independence nor ordinary causal
   closure establishes the complete UEF relation.

A physical output-removal experiment that changes nothing at the declared
regulatory interface supplies evidence only for that intervention and
observation map. It does not prove that the removed activity has no
consequences at any other grain. A change likewise does not automatically
establish constitutive membership; ordinary coupling is a rival.

The Circuits specification and method govern any proposed breadboard work.
They distinguish observation, model results, interpretation and stipulation.
The evidence in this note comes from the finite-model comparison.

## 11. Research disposition

The previous Algorithmic Machine asks whether a physically realized
computation can exhibit the relevant productive organization.

This companion asks a prior individuation question: **which actual
activities form the operation whose regulatory organization is to be
assessed?**

The purpose of a program, the extent of its address space and the meaning
of its input or output are useful functional descriptions. They cannot
substitute for the full physical account.

The model extension supplies a precise comparison in which an output
can be changed without affecting the core recurrence, or can be made
effective by introducing a readback relationship. It motivates the
investigation of a regulatory organization that need not include the
program's terminal input or output. Such exclusion remains conditional
on the physically relevant relations.

Under IER's identity proposal, if a recovered operation satisfies the full
UEF conditions, that operation already constitutes the subject and its
experience. There is no additional requirement that it implement a
conversational purpose, know what its task is or report its state. Which
operation, if any, meets those conditions in an actual computer remains
open.

## Sources and project relationships

- [The algorithmic machine](IER-algorithmic-machine.md): original 72-state
  model, reciprocal dependency and replay controls.
- [Thermostat](../thermostat/explanation.md) and
  [Photodiode](../photodiode/explanation.md): bounded contrasts in
  regulatory return.
- The Circuits Algorithmic Machine and signal-provenance investigations
  develop physical transfer and producer–receiver distinctions.
- [Specification](../../../IER/IER-specification.md#unified-experiential-field-uef),
  [Processes](../../../IER/IER-processes.md),
  [Ownership](../../../IER/IER-ownership.md),
  [Continuity](../../../IER/IER-continuity.md) and
  [Closure Under Consequence](../../../IER/IER-closure-under-consequence.md)
  give the governing IER relations.
