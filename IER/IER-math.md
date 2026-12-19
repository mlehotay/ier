---
ier:
  aligned_with:
  - certification: 10.12.7-core-theory
    reviewed_on: '2026-12-16'
    review: 92ba8fa7bb669fa76f3343c1a9f7b35445aa827a:traceability/reviews/core-theory-10.12.7-current-annotations.md#member-math
  - certification: 10.12.5-public-repo-canon
    reviewed_on: '2026-12-05'
    review: df9aa54a1eee461a81844ea3f22746886d4e76bc:traceability/reviews/public-repo-canon-10.12.5-current-annotations.md#member-35
  tier: T1
  role: FOUNDATION
  layer: dodecagon
  domain:
  - foundations
  category: foundations
  status: canonical
  filename: IER-math.md
  provides:
  - UC008
  - UC009
  - UC010
  - UI004
  - UI014
  - UI017
  - UI033
  requires:
    hard:
    - IER-specification
    structural:
    - IER-information
    - IER-intrinsic-closure
    - IER-futures
    - IER-collapse
    - IER-curvature
    - IER-resolution
    - IER-reachability-margin
    - IER-vector-geometry
    - IER-math-addons
    guardrails:
    - IER-canon
    - IER-nonentailment
  version: 10.12.7
---

# Mathematics

## Core Mathematical Basis for Informational Experiential Realism

**Informational Experiential Realism (IER v10.12.7)**\
*T1 · Mathematical Support · Non-Normative · Canon-Constrained*

## Status, Scope, and Authority

This non-normative mathematical support defines the core descriptive basis for
configurations, lawful and operative relations, admissible futures, trajectories,
partitions, projections, factorization and reachability contraction. It clarifies
organization and stabilizes terminology through compact notation; it introduces
no ontological primitive, empirical or diagnostic criterion, epistemic access
claim or ethical rule. It supplies no probability, optimization, measurement or
observer-relative interpretation.

The Specification retains normative authority, and canonical definition owners
control their structural relations. Mathematics adds no independent experiential
criterion. The supplementary idioms in Mathematical Add-ons (*IER-math-addons*)
remain grounded in this basis and do not replace it.

## Informational Language Disclaimer

Within the core physical register, uses of the terms:

* information
* structure
* constraint
* state
* transition
* trajectory

refer strictly to physically instantiated organization of intrinsic constraint.

They do not by themselves refer to:

* semantic information
* cognitive or semantic representation
* inference
* probability
* observers
* epistemic access.

Mathematics is used here as a structural description language.

Some canonical articles also define explicitly typed narrative, diagnostic,
anticipated-future, analogical, or other representational forms. Those local
forms are accepted in the supplementary register described in
*IER-math-addons*. Their representational role does not alter the physical
meaning of $S$, $T$, $R$, or $A(s)$.

## Minimal Formal Setup

Let $S$ denote the set of physically admissible global configurations of a system.

Configurations denote complete physically admissible global organization at a moment.

They introduce no change or coordination by themselves.

A description of possible continuation does not choose the actual successor.

### Transition Relation

Physical law constrains which configurations may succeed which others.

Define a transition relation:

$$ T \subseteq S \times S $$

An ordered pair

$$ (s, s') \in T $$

means the system can transition from configuration $s$ to configuration $s'$.

No probabilities or observers are assumed.

### Constraint

At the constraint order admissible transitions are restricted.

A constraint regime is defined as:

$$ R \subseteq T $$

Interpretation:

Only transitions in $R$ are admissible under that regime.

Constraint structure expresses global restrictions on evolution.

### Logical Notation

Standard logical symbols express structural relations between statements:

| Symbol | Ordinary reading |
| --- | --- |
| $\forall$ | for every |
| $\exists$ | there exists |
| $\Rightarrow$ | implies |
| $\iff$ | if and only if |
| $\neg$ | not |
| $\neq$ | is not equal to |
| $\equiv$ | is equivalent to, under the stated definition |
| $\to$ | maps to, or implies, according to the declared use |

These symbols introduce no modal, probabilistic, epistemic or semantic
interpretation. They may also appear inside set-builder expressions.

### Predicate-Defined Subsets

Subsets of existing sets may be defined using standard set-builder notation:

$$ \{ x \in X \mid P(x) \} $$

where $P$ is a condition expressed using the allowed logical and relational forms.

Such predicates:

* do **not** introduce new primitives
* do **not** define new dynamics
* do **not** introduce probability, optimization, or epistemic structure

They serve only to select elements from already-defined sets based on structural conditions.

## Admissible Futures

For configuration $s$, define the admissible future set

$$ A(s) = \{ s' \in S \mid (s,s') \in R \} $$

Interpretation:

* reachable successor configurations
* the local continuation structure

This structure may also be described as:

* admissible futures
* choice space
* continuation topology
* future cone (under geometric interpretation)

These names can describe views of declared physical admissibility when their owning articles supply that typing. They are not unqualified identities: a cognitively anticipated choice space is a different relation, and a cone or topology is a stated representation of support.

When the effective state and regime are indexed by time, the same definition
may be written:

$$ A_t = { s' \in S \mid (s(t),s') \in R(t) } $$

The application must state the physical meaning of its time indexing. The
notation alone adds no dynamics or permissible before/after comparison.

### Admissibility Domains

Pre-UEF local-resolution availability, physical successors within a qualifying UEF, and cognitively anticipated futures have distinct types. The same relational register can describe those questions without identifying them. An anticipated alternative need not be physically reachable; a graph or cone is a view of declared support, and its appearance establishes neither probability nor a second possibility space. Multiplicity alone implies neither independence-preserving slack nor experiential choice.

### Topology Language

IER may use *topology* as a compact name for the organization of admissible
continuation. In any mathematical use, the term must resolve to a structure
already defined here, such as:

* reachability or exclusion in $R$ and $A(s)$
* branching or persistence among admissible continuations
* connectivity among reachable configurations
* factorization or non-factorization across a stated partition.

Topology language introduces no additional state space, geometry, dynamics,
or ontological primitive.

## Partitions and Projection Maps

In discussions of intrinsic closure, the system may be partitioned into
components. Let $G$ denote the considered physical system; this is a component
partition of $G$, not a partition of the configuration set $S$.

Let

$$ P = {\Sigma_1, \Sigma_2, \dots, \Sigma_k} $$

be a partition of the system.

Projection maps are written as $\pi_i : S \rightarrow S_i$.

They map a global configuration to the configuration of subsystem $i$.

Induced relations:

$$ R_i = {(\pi_i(s),\pi_i(s')) \mid (s,s') \in R} $$

### Restriction-Sensitive Structure

Properties defined over projected or restricted configurations need not be preserved under restriction.

Let $\Sigma \subseteq G$ and $B \subset \Sigma$ be component scopes.

A structural condition evaluated on $\Sigma$, such as:

* connectivity under a relation
* absence of boundary-crossing relations
* satisfaction of a structural predicate

may differ from the same condition evaluated on $B$, because:

* relations may include cross-boundary structure within $\Sigma$
* projection to $B$ removes that structure

Thus:

> structural properties defined via relations or predicates may fail to be preserved under restriction.

This behavior reflects standard properties of relations under projection and does not introduce new mathematical structure.

### Factorability

A regime $R$ factorizes across partition $P$ if

$$ (s,s') \in R \iff \forall i,\ (\pi_i(s),\pi_i(s')) \in R_i $$

A frontier-specific support comparison instead uses the outgoing fibre at a fixed source and its block projections at the same physical typing. Relation-level decomposability and fixed-source support factorization are different questions. A declared exhaustive partition claim requires exhaustive evidence for that mathematical claim, not for a unity verdict.

Failure across a specified cut establishes missing recombinations across that cut only. Neither that result nor an exhaustive non-product result establishes present unity, ownership, constitutive membership, numerical persistence or experience. Singleton or product support alone does not establish disunity. Concrete attribution of the stated present organization requires independent physical evidence.

## Reading a Finite Physical Model

Suppose a model uses binary coordinates for two physical components. At one declared frontier, law permits successors `00`, `01`, `10`, `11`; a physically specified organizational restriction makes `11` unavailable. This stipulation supplies the local comparison between $T$ and operative $R$, with $A(s)=\{00,01,10\}$. It is a conditional teaching model, not a method for inferring restriction from a drawing.

| Object | What the example states |
| ---------------------- | -------------------------------------------------------------- |
| $T$ | The four transitions are lawful under the baseline physical conditions. |
| $R$ | Three remain reachable under the operative organization. |
| $A(s)$ | Those three successors form one outgoing fibre at this frontier. |
| Actual successor `01` | One transition occurs. This alone does not foreclose the others. |
| Projected supports | Both are $\{0,1\}$; their product also contains the unavailable `11`. |

The last row shows non-factorization across this specified cut. It does not establish a mathematical claim over an entire declared partition family, and neither result establishes present unity, ownership, constitutive membership, continuity, or experience. Projecting a global relation over several source configurations would mix their different outgoing fibres; the product comparison must remain conditioned on the same source frontier.

At the next frontier, $A(s_1)$ is evaluated under its own physically effective conditions. Different successor labels do not prove that earlier reachability was irreversibly reduced. A realized path records succession; collapse requires its separately typed comparison, and numerical persistence requires full $\mathrm{Adj}_{dia}$. No symbol in this walkthrough supplies a chooser or probability weight.

## Trajectories

A trajectory through admissible structure may be written:

$$ \gamma = (s_0, s_1, ..., s_n) $$

such that

$$ (s_i, s_{i+1}) \in R $$

The step condition describes an admissible path. When $\gamma$ denotes the
realized continuation, it is a structural description of that actual trajectory.

The actual physical occurrence of the next configuration is called successor realization.

## Reachability Contraction (Collapse)

Collapse corresponds to irreversible contraction of admissible futures.

If $t_c$ is a collapse time:

$$ A_{t_c^+} \subset A_{t_c^-} $$

Interpretation:

* a region of reachable futures disappears
* the admissible future structure strictly contracts.

Before/after inclusion requires common physical typing and a permissible mapping of the compared alternatives. Changed state labels or ordinary successor occurrence do not establish contraction.

This inclusion describes reachability loss; it does not replace the full
physical conditions for collapse in *IER-collapse*.

Collapse is:

* discrete
* exclusive
* irreversible.

## Orders of Information

IER distinguishes orders of information by the relational structure specified over the same underlying configuration set.

These orders interpret the formalism in *IER-information*; they are not four
additional mathematical primitives. Each order introduces additional structural
commitment. The developed account of present organization belongs to
*IER-intrinsic-closure*.

### Configuration

At the configuration order only the elements of $S$ are specified.

Configurations describe what exists physically at a moment.

No change, coordination, or constraint is implied.

Configuration alone is never sufficient for experience.

### Flow

At the flow order the transition relation $T$ is introduced.

Flow specifies which configurations may follow which others.

The pair $(S,T)$ therefore defines a reachability structure.

Flow describes lawful admissible succession, not control, choice, or deliberation.

### Regime Restriction

At the constraint order admissible transitions are restricted by the operative
relation $R$ defined under Constraint above. Only transitions in $R$ remain
admissible under that regime; it expresses global restrictions on evolution.
*IER-information* concerns the physically constrained
exclusion of continuations. Enumerating configurations, assigning encodings
or describing lawful flow alone supplies no regime-specific exclusion.

### Coherence

At the coherence order, intrinsic constraint concerns the present organization of activity and its continuation conditions.

Present unity consists in one self-updating organization whose constituent activities jointly transform the conditions of their own continuation.

This states the constitutive organization; it is not a necessary-and-sufficient
attribution test. The full membership relation states what constitutive inclusion
requires; a UEF's boundary is the constitutive extent of its operation, not a
spatial enclosure. A concrete attribution must justify which activities instantiate
that relation, distinguish joint resolution from interacting organizations, and
establish how activity maintains constitutive organization while changing its
continuation conditions.

Neither causal coupling nor organizational maintenance
alone establishes a UEF. These are requirements on physical application of the
supplied account, not an additional mechanism left to complete the theory.

The earlier identification with all-partitions successor-support non-factorization is withdrawn. The fourth-order classification remains an explanatory commitment whose concrete physical instantiation requires independent evidence, not a mathematical test for experience. Ownership, membership, continuity and the identity proposal remain distinct.

### Structural Character of the Orders

The orders are produced by progressive enrichment of relational structure over the same configuration set.

| Order | Structural commitment |
| --- | --- |
| Configuration | Specify the configuration set $S$. |
| Flow | Introduce the transition relation $T$. |
| Constraint | Restrict $T$ to the subset $R$. |
| Coherence | Impose global intrinsic constraint. |

The increase in order represents greater structural commitment, not temporal differentiation.

## Directional Geometry of Futures

Admissible continuation can be described through a justified directional
projection. Vectors, cones, widths and angles belong to the supplementary
notation in *IER-math-addons*, developed in *IER-vector-geometry*. They are
coordinate-free structural descriptions, not literal spatial embedding or
another physical possibility space. A direction-to-successor correspondence
must be justified: distinct successors can share a direction, so zero angular
spread does not establish a singleton successor set. Neither spread nor
multiplicity supplies probability, a chooser or an attribution of experience.

Directional spread can narrow while the compared alternatives remain reachable.
Geometry, costs and margins may change without membership loss; changed labels
or a narrower drawing do not establish the physically typed contraction above.

## Reachability Margin

Reachability is binary under the stated operative relation. A reachability
margin describes graded, direction-specific room before a still-reachable
continuation loses reachability. It is non-probabilistic and does not determine
collapse. Its viability/cost formula is a supplementary scalar encoding, defined
in the reachability margin section of *IER-math-addons* and developed
in *IER-reachability-margin*. It is not needed to define $R$ or $A(s)$.

## Register Architecture

IER uses one mathematical basis with several accepted explanatory idioms.
The basis is:

| Notation | Meaning |
| --- | --- |
| $S$ | physically admissible configurations |
| $T$ | lawful flow relation on $S \times S$ |
| $R$ | regime-relative subrelation of $T$ |
| $A(s)$ | successors admissible from $s$ |
| $\gamma$ | a path or realized trajectory |
| $P, \pi_i$ | partitions and projections |
| non-factorization | missing recombinations in specified successor support |
| contraction | irreversible loss of reachability |

The accepted-form map and shared supplementary notation are in
*IER-math-addons*. These forms may carry explanatory work in their owning
articles without being prerequisites of the basic register. They need not be
translated away into uniform surface notation; their validity depends on local
typing and consistency with the physically interpreted basis.

## Limits of IER Mathematics

The basic register uses sets, relations, elementary logic, predicate-defined
subsets, paths, partitions, projections and physically typed comparisons.
These structures describe admissibility and realized continuation; they do not
select successors, establish a subject or introduce probability, optimization,
measurement or epistemic authority.

Optional geometry, scalar encodings, graphs, finite matrices, locally typed
operators and representational forms are described in *IER-math-addons* and
their owning articles. Mathematical elementariness does not make an application
encoding a basic definition. No advanced mathematical theory is required by
this register; bounded external comparisons retain their stated scopes.

## Summary

$S$, $T$, $R$ and $A(s)$ distinguish physical configuration, lawful flow,
operative restriction and outgoing successors. Paths describe continuation;
partitions and projections support declared structural comparisons.
Irreversible reachability loss requires a common physical typing or justified
mapping. None of these mathematical descriptions supplies a selector or a
criterion of experience. Supplementary notation describes the same physically
typed account without completing or replacing its basic relations.
