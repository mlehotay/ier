# Lean formalization

**IER Hello Lean: introductory proofs about a small relational skeleton.**

The examples encode selected logical forms and check elementary consequences.
They do not yet provide physical definitions of IER's membership and continuity
conditions. A field named `continuousClosure`, for example, is a place to supply
a proposition about two stages; its name does not implement physical closure.

In `IER-unity.lean`, the five-clause stage-adjacency relation has the following
implementation boundary:

| Part | Implemented in Lean | Still supplied by the user of the model |
| --- | --- | --- |
| Continuity clauses 1–4 | Four predicate fields and their conjunction | Definitions of closure, production, inheritance and operation-mediated change |
| Continuity clause 5 | Unique successor and predecessor among stages satisfying clauses 1–4 | The comparison domain and justification for its physical adequacy |
| Constitutive membership | Conjunction of five predicate fields | The physical meaning and satisfaction of each predicate |
| Token persistence | No maximal-chain definition | Stage durations, temporal structure and the full chain account |

The continuity proofs show that a competing successor or predecessor defeats
uniqueness. They do not establish the physical premises. In particular,
`operationMediatedChange` is not connected to `ConstitutiveMember` in the code,
and the generic `Stage` type carries no duration or temporal order.

Vector pickup supplies toy predicates and qualification by stipulation. The
slack example takes pathway predicates and theory implications as inputs. The
kettle and Life examples compute results within explicitly defined finite models.
The thermostat implements an exact-rational recurrence with bounded relation
witnesses, a supplier impossibility result and native contact-event balance.
Its full UEF qualification remains unresolved, rather than excluded.
The [formalization plan](IER-lean-plan.md) describes future work beyond these
examples; its proposed coverage is not current implementation.

Successful compilation and theorem checking establish that the encoded proofs
follow from their definitions and premises. `#print axioms` reports technical
axiom dependencies, not all explicit hypotheses or modeling choices. An empty
report does not make a result assumption-free or establish a physical claim.

This is not a proof or empirical validation of IER. Mathematical validity,
physical applicability and metaphysical warrant remain separate: the examples
do not establish physical instantiation or adequacy, UEF qualification, intrinsic
constraint as necessary or sufficient for experience, experiential identity, or
superiority to competing theories. Their mathematical content can be studied
independently of the truth of IER's identity proposal.

## Status

Status: experimental\
Authority: non-canonical

This project starts with a small Lean proof of concept for IER relations. The
planned expansion will encode relations from the revised core-theory file set
and use them to check bounded models of physical examples, including Rab
transport and the Stapled Net.

## Files

- [Proof source](IER-unity.lean): membership and stage-adjacency lemmas, plus a
  local Game of Life calculation.
- [Slack relations](IER-slack.lean): available independent resolution pathways,
  saturation, conditional exclusion results, and finite countermodels.
- [Vector pickup](vector-pickup-explained.md): two hypothetical histories with
  the same cradle state and different continuity, using
  [vector-pickup.lean](vector-pickup.lean).
- [Epistemic Kettle](epistemic-kettle-explained.md): rival predictions,
  discriminating trials, and remaining observational equivalence, using
  [epistemic-kettle.lean](epistemic-kettle.lean).
- [Thermostat](thermostat-explained.md): the v3 recurrence, switching, return,
  supplier and wear witnesses, and event balance, using
  [thermostat.lean](thermostat.lean). An optional
  [comparison script](check_thermostat.py) checks 104 endpoints against Python.
- [Explanation](IER-lean-explained.md): the definitions, four results, and their
  application limits.
- [Formalization plan](IER-lean-plan.md): scope, implementation sequence,
  evidence requirements, and proposed physical-example checks.

## Run the proof of concept

For a minimal command-line setup on Ubuntu in WSL, follow the
[WSL installation guide](install-wsl.md).

The examples use Lean 4.19.0 and require no Mathlib. From this
directory, run:

```sh
make
```

The unity file includes four `#print axioms` commands for inspecting proof
dependencies. Its physical membership and continuity predicates are parameters;
applying the lemmas requires evidence for the stated premises.

From the development repository root, `make check-lean` checks all five modules
and puts the unity and thermostat import artifacts in `build/lean/`.
Use `make check-lean LEAN=/path/to/lean` to select a toolchain explicitly.
The standalone [Makefile](Makefile) also ships in the public export. From this
directory, `make` (or `make check-lean`) checks all five modules and writes
`build/lean/{IER-unity,thermostat}.olean`. Use `make clean-lean` to remove generated Lean
artifacts, or `make LEAN=/path/to/lean` to choose a toolchain. The root Makefile
includes this same implementation.

For the thermostat alone, run `make check-thermostat` here. The optional
`make check-thermostat-parity` also requires Python 3 and the sibling Machines
project, and checks generated equalities against its pinned v3 engine.

## Slack formalization

The slack file uses one context for the candidate, restriction, grain, interval,
and interventions. An available pathway supplies slack only when it preserves
independence and completes the relevant burden through localization, indefinite
deferral, or external resolution. Its physical predicates remain parameters;
finite delay and external supply do not automatically satisfy them.

The Lean name `HasSlack` therefore refers specifically to **informational
slack**, not every relational accommodation described in the revised
[Slack](../../IER/IER-slack.md#relational-accommodation-and-informational-slack)
article. A participant's ability to accommodate another variation does not
supply the `ResolutionPath` premise for its operation's owned burden.
`Saturated` negates that specialized path existence at the same context.
Dynamic changes in accommodation, recruitment and constitutive scope are not
implemented or proved by this module; the existing proofs need no broader
exclusion theorem.

The code proves that saturation is absence of those resolution pathways. Under
explicit IER commitments about the necessary features of UEF operation and
experience requiring a UEF, it proves that slack excludes both at the same
scope. Those commitments are visible hypotheses, not independently established
physical tests or a proof of experiential identity.

Finite stipulated models have the same two successors with and without slack.
A further model satisfies the commitments while having saturation and no UEF.
These are logical countermodels to sufficiency claims, not biological models.
The file reports axiom dependencies for its main results.

## Scope of the checks

Successful compilation means Lean accepted the file; theorem verification checks
that a proof has its declared type under the supplied definitions and premises.
Neither certifies consistency of arbitrary assumptions, translation fidelity,
physical applicability, or metaphysical warrant. `#print axioms` lists technical
axiom dependencies of a declaration, not all modeling choices, definitions, or
explicit hypotheses. An empty list supplies no assumption-free claim about reality.
The relational models remain intelligible independently of experiential identity.

Lean checks the encoded conclusions against their definitions and assumptions.
The initial file does not establish the physical predicates, full token
continuity, or UEF qualification. The physical adequacy of a model and its
correspondence to an example require separate evidence and review.

The [Specification](../../IER/IER-specification.md) controls IER's normative
commitments. Its formal results alone establish neither physical UEF qualification nor the
identity proposal; a concrete application needs independent physical evidence.

Return to the [applications index](../README.md).

## Adding modules

Begin every new `.lean` file's module documentation with a scope note specific
to that module, before technical exposition (after imports where required).
Identify implemented definitions and proved results, supplied predicates and
premises, and missing structure. Distinguish a named predicate from a physical
definition and a stipulated example from an independently justified application.
Retain the verification limits above and keep theory commitments explicit.
