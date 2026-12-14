# Lean plan for core theory relations and physical examples

This is a future-work plan for extending the [Hello Lean examples](README.md).
The current code encodes membership and adjacency logic with supplied physical
predicates, conditional slack results, and small stipulated examples. It does
not implement physical continuity conditions or maximal token chains. Proposed
core coverage and physical-example models below are not completed work.

Date: 22 November 2026\
Advice and implementation review: 28 November 2026\
Status: proposed implementation sequence; planning only\
Authority: non-canonical application plan

## What Lean can check

The aim is an audited formal account of IER's commitments, derivations, and
remaining obligations. Encoding the Specification and Unity is a starting point;
it is insufficient for checking the broader theory without the structural
definitions and arguments those articles depend on.

Lean can check whether a conclusion follows from the encoded definitions and
premises. Whether those statements faithfully express IER requires source
review. Whether a model describes a real physical example requires evidence.
Whether experiential identity is warranted remains a further philosophical
question. Keep these assessments separate in completion records.

An accepted proof can establish only a conditional result when its physical
relations are supplied as hypotheses. Replacing every IER assertion with an
axiom and obtaining successful compilation would not establish the assertions
or their joint consistency. The absence of technical axiom dependencies also
does not remove explicit hypotheses or modeling choices.

## Formalization architecture

The original expansion advice calls for six connected layers. These are proposed
responsibilities for future modules and records, not six implemented libraries.

| Layer | Content to encode or record | Intended check |
| --- | --- | --- |
| Physical framework | States, lawful transitions, trajectories, intervals, projections, and interventions | Mathematical coherence of the physical vocabulary and matching context for evidence |
| Structural relations | Intrinsic constraint, closure, ownership, membership, continuity, and multiscale relations | Consequences of definitions and interactions among distinct relations |
| IER commitments | Identity, UEF qualification commitments, subjecthood, standing, and ethical commitments | Conditional reasoning under explicitly identified theory premises |
| Derived claims | Unity, continuity consequences, dominance conflicts, and participation changes | Whether stated arguments follow from their premises |
| Models and countermodels | Bounded physical models, satisfying instances, and alternative interpretations | Satisfiability of selected premises and failure of proposed implications at a declared scope |
| Coverage | Canonical passages and claim IDs mapped to declarations and open obligations | What was formalized, assumed, excluded with reasons, or left unresolved |

The structural layer needs the relevant canonical definition owners, including
`IER-processes.md`, `IER-continuity.md`, `IER-intrinsic-closure.md`,
`IER-ownership.md`, `IER-multiscale-uefs.md`, and `IER-math.md`. Merely giving
their vocabulary predicate names leaves their physical content uninterpreted.
The library must expose how membership, ownership, present organization, and
continuity are related without silently treating them as equivalent.

The shared physical framework should eventually connect those relations. For
example, operation-mediated membership change must refer to the modeled
membership relation, and a continuing token needs temporal structure and the
maximal one-to-one chain account. The current adjacency definition supplies
neither connection by itself.

## Original advice and current implementation

This comparison records the advice retained from the opening discussion and
its implementation status on 28 November. Planning coverage is distinct from
implemented coverage.

| Advice | Current state | Remaining work |
| --- | --- | --- |
| Make the starting example reproducible | Installation guide and Make target exist; examples were checked with Lean 4.19.0 | The documentation selects that version; a checked-in toolchain pin remains future work |
| Use shared physical types and explicit context | Generic context and stage types, supplied predicates, and toy state types exist | Physical declarations, evidence compatibility, stage duration, and temporal order |
| Formalize structural definitions from their canonical owners | Membership conjunction, local adjacency, and parameterized slack relations are encoded | Physical content and interactions of the core structural relations |
| Separate definitions, commitments, theorems, open obligations, and application evidence | The plan distinguishes all five; slack has an explicit commitment structure | A systematic record of those roles for the revised core |
| Represent experiential identity separately from an existence biconditional | The representation requirement is recorded below | A reviewed encoding of operation, experience, and subject identity |
| Audit specification and ethical derivations | Commitment and derived-claim layers are explicit in this plan | Expose the premises for standing, harm, responsibility, and other claimed consequences |
| Preserve incomplete UEF qualification | README, module scope notes, and this plan retain the open physical burdens | Do not count invented completion conditions as canonical results |
| Extend local adjacency to full token continuity | Fork/convergence lemmas and a stipulated two-stage Vector example exist | Temporal structure, physical stage individuation, maximal chains, and their assumptions |
| Use satisfying models and countermodels | Life, slack, Vector, and kettle have bounded stipulated examples | Substantive models exercising the new relations and justified physical correspondence |
| Distinguish insufficiency from negation | Slack and kettle contain bounded countermodels | Apply this discipline to every proposed non-entailment claim in the core review |
| Track canonical claim coverage | Registry inputs and a proposed record format are identified below | No claim-to-declaration coverage table or full-core audit is implemented |

The present code is the Hello Lean relational skeleton described in the README.
The [thermostat module](thermostat-explained.md), added on 13 December,
implements the exact v3 rational recurrence, bounded return/compatibility/wear
witnesses, a declared supplier-contract obstruction and general finite native
contact-event balance. It includes 90 oracle checks and an optional 104-endpoint
comparison against the pinned Python source. It does not formalize every R1–R6
experiment, define physical membership/ownership or settle thermostat UEF
qualification. The general physical-framework and theory-coverage work above
remains open.

It is not the completed six-layer formalization. Rab and Stapled Net remain
proposed applications, not checked Lean models.

## Goal and starting point

Encode the relations in the `core-theory` file set in Lean, then use those
definitions and their proved consequences to check bounded models of physical
examples, beginning with Rab transport and the Stapled Net. The intended result
is a reusable relation library with explicit premises and source coverage.

Preserve the definitions and proofs of ChatGPT's
[IER-unity.lean](IER-unity.lean) proof of concept, with its
[explanation](IER-lean-explained.md), as the starting artifact. Retain the scope
disclaimers in its documentation. It contains membership and adjacency lemmas plus a local Game of Life calculation;
it does not yet implement the physical predicates or full token continuity.
Its recorded Lean version is 4.19.0 and it needs no Mathlib. Reproduce that
baseline before choosing a toolchain for new modules.

This plan authorizes no canonical revision or empirical attribution. Checking
an example means establishing what follows in its declared model and identifying
which physical premises have evidence. It does not supply a diagnostic of
experience, identity or unity.

## Scope and source baseline

The development repository's `data/file-sets.yml` registry and
`data/core-theory-scope.txt` manifest own membership. These files, the `_work/`
records and the example sources named below are development references, not
included in this public Lean export. Resolve membership in the development
repository with:

```sh
make file-set FILE_SET=core-theory
```

On 4 December the author approved the 40-file constitutive theory selection,
independently of Paper 01. Its member and combined account were accepted on
5 December as `10.12.5-core-theory`, with compatible bounded maintenance
`10.12.5-core-theory-r2`. `IER-unity.md` is a member of that forty-source set.
The development record `traceability/core-theory-selection.md` preserves the
membership decision; `data/file-sets.yml` identifies the accepted benchmark.
The completed `todo-227` review is not an outstanding prerequisite.

Freeze formalization coverage against the actual member list and accepted
source snapshot when implementation begins. Record the repository revision and
any relevant later source differences. Existing compilation does not establish
formalization of those forty articles or their claims. Record wider definition
owners as explicit imports rather than silently expanding the selected core.

Assess every selected article for formalizable relations and argument roles.
A philosophical or interpretive passage may require a reviewed scope note
rather than a Lean theorem. File coverage alone does not establish claim coverage.

## Representation and evidence

Start with a shared vocabulary for physical states, lawful transitions,
occurring processes, operation contexts, intervals and interventions. Keep
states and descriptions distinct from the processes they describe. Represent
common operation, restriction, grain, scale, regime and interval explicitly
where possible, so evidence from incompatible contexts cannot be combined
merely by assigning it the same label.

For each relation or argument, distinguish:

- **Definition:** terminology and mathematical structure fixed by a source.
- **Commitment:** an explicit theory premise used in conditional proofs.
- **Theorem:** a consequence derived from separately identified premises.
- **Open obligation:** an incomplete physical formulation or unresolved argument.
- **Application evidence:** support for a premise in one declared preparation.

Use explicit parameter structures for physical relations and theory commitments.
Do not make an unfinished premise disappear behind a global axiom or `sorry`.
An experience/UEF biconditional can express existence correspondence, but does
not alone capture the stronger identity of experience, subject and operation.
Review that representation separately before claiming identity coverage.

For specification and ethical arguments, expose each premise needed for the
claimed consequence. Do not label a result derived from identity if the proof
also needs an unstated normative premise. If a consequence is adopted by
definition or as a theory commitment, record that role. This audit can reveal
an implicit premise; it cannot decide its philosophical justification or
silently amend the canonical argument.

Maintain a small coverage table alongside later modules: canonical path and
section, applicable claim/invariant IDs, Lean declaration, status, premises,
source baseline and remaining obligation. Reuse the existing
claims (`data/claims.csv`), source mappings (`data/claim-sources.csv`),
claim relations (`data/claim-relations.csv`) and
invariants (`data/invariants.csv`) for navigation; canonical prose controls
meaning. Record uncovered passages as well as translated registry entries.

## Implementation sequence

1. **Reproduce the starting proof.** Install one pinned toolchain, run the
   preserved file and inspect its four axiom reports. Add a narrow Make target
   and a separate entry point for new work. Keep the initial dependency set
   small; add Mathlib only when a concrete relation needs it.
2. **Encode the first physical slice.** Introduce explicit context and transition
   types, then implement typed membership and local stage adjacency in new
   modules. Prove each missing membership clause blocks membership and retain
   the fork/convergence results. Distinguish unestablished from refuted premises.
3. **Extend the relation library.** Follow the revised core and its dependencies:
   constraint and admissibility; closure, ownership and participation; produced
   and inherited continuity; trajectories and maximal token chains; regime and
   multiscale relations; other relations identified by the coverage review.
   State any ordering, time-domain or maximality assumptions explicitly.
4. **Encode conditional IER consequences.** Connect structural premises to
   specification commitments and unity consequences without supplying an
   invented qualification test. Keep incomplete present-organization conditions
   visible. Support factorization is not a necessary or sufficient unity test.
5. **Check bounded examples.** Give each example its own state space, transition
   rules, interventions, evidence mapping and unresolved premises. Reuse library
   definitions without weakening them to obtain a desired result.
6. **Review coverage and adequacy.** Review translated statements against prose,
   prove substantive examples satisfy their stated premises, and construct
   countermodels where appropriate. Report checked consequences, assumptions
   and remaining obligations separately. Compilation alone does not establish
   consistency, faithful translation or empirical adequacy.

The first implementation milestone is steps 1–2 plus one small example result;
it does not require translating the entire core first. Each later batch should
be reviewable and checked before extending coverage.

The next reviewable deliverable should pair one bounded relation module with
its passage-to-declaration coverage record and a substantive satisfying model.
Record which statements are definitions, commitments, or derived results, which
physical predicates remain supplied, and which new conclusions were proved.
A fresh predicate name and a conjunction-projection lemma alone do not complete
a physical relation. Preserve the existing examples as regression checks while
building this first slice.

## Rab transport checks

Start from the development repository's physical correspondence ledger,
`provenance/mechanism/phase-3-correspondence-ledger-2026-11-17.md`, and its assessment,
`provenance/mechanism/phase-4-assessment-2026-11-17.md`, reading their current
dispositions before historical proposals. Follow their primary source locators
for retained empirical premises. The public
[biological transport companion](../neuroscience/biological-transport.md)
provides an accessible evidence route and its limits.

Choose one preparation, interval and transition question first, such as the
plant ARA7/MON1–CCZ1/RABG3f recruitment and activation account. Represent cargo,
regulator state, membrane association and downstream readouts separately. Label
which model transitions are experimentally supported and which are assumptions.
Do not concatenate animal, plant, purified, protoplast and seedling results into
one observed continuous operation.

Check stated dependencies, enabling conditions, intervention compatibility and
production/uptake consequences where the evidence supports them. Track missing
membership, ownership, maintenance and full-continuity premises explicitly.
General relation lemmas and Life calculations do not establish Rab mechanisms.

## Stapled Net checks

Use the development sources `IER-stapled-net-model.md`,
`IER-stapled-net-apparatus.md` and `IER-stapled-net-discussion.md` under
`examples/collections/stapled-net/` as distinct mechanical and interpretive
sources. Review their correspondences
against current canonical owners before translating them. In particular, the
Discussion's support-factorization wording must not be imported as a current
unity criterion.

Begin with a finite grasper-state model: OPEN, CLOSED and LOCKED; CLOSED may
reopen, while LOCKED may not reopen within a run. Prove the difference in
permitted immediate successors even when visible seating geometry is equal.
Keep capture-and-seat conditions explicit rather than inventing mechanics.

Extend to permitted sequences only when the required geometry and transition
rules are declared. Distinguish immediate capture availability from multi-step
mechanical attainability and from canonical UEF reachability. Removal of B2's
reopening transition does not establish B1's permanent uncapturability or
canonical collapse. Treat reset as ending the run, not as a within-run reversal.

## Checks and completion records

The first slack slice is implemented in [IER-slack.lean](IER-slack.lean):
parameterized independent resolution pathways, saturation, conditional exclusion
and finite countermodels. It retains explicit physical and theory premises;
this does not complete typed physical evidence or core coverage. The development
repository's `make check-lean` target checks it alongside the preserved unity
proof of concept.

For each implementation batch, run the owning Lean Make target, reject unfinished
proofs, inspect axiom dependencies and review both explicit hypotheses and
commitment structures. Use concrete satisfying models to detect vacuous results.
For a claim of non-entailment, supply a countermodel at the stated scope where
possible; absence of a proof is not a proof of negation.

In particular, “coupling does not establish unity” is a claim about the
insufficiency of that premise, not “coupling implies absence of unity.” An
unknown membership clause is not a refuted clause. A finite countermodel only
addresses the implication under its declared definitions and assumptions.

For each batch, require both a proof audit and a modeling audit. The proof audit
checks the toolchain, unfinished proofs, technical axiom dependencies, explicit
hypotheses, and imported commitments. The modeling audit checks source fidelity,
common physical typing, a satisfying instance of the relevant premises, and the
limits of any countermodel. A satisfying instance establishes the selected
model's satisfiability relative to the underlying logic; it is not an absolute
consistency proof for all of IER or evidence that the model is physically realized.

Record toolchain, command, result, source snapshot and limits. Repository checks
validate integration; Lean checks the encoded proofs; source review assesses
translation fidelity. Neither establishes IER's truth or physical applicability.
Each example report should state exactly which relations were checked and which physical premises remain unestablished. Full core coverage
is complete only when every in-scope relation or argument has an explicit
formalization or reviewed disposition, with open burdens retained.
