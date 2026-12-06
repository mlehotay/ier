---
ier:
  aligned_with:
  - certification: 10.12.5-core-theory-r2
    reviewed_on: '2026-12-05'
    review: df9aa54a1eee461a81844ea3f22746886d4e76bc:traceability/reviews/core-theory-10.12.5-current-annotations.md#member-19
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
    guardrails:
    - IER-canon
    - IER-nonentailment
  version: 10.12.4
---

# Mathematics

## Core Mathematical Basis for Informational Experiential Realism

**Informational Experiential Realism (IER v10.12.4)**\
*T1 · Mathematical Support · Non-Normative · Canon-Constrained*


## Status, Scope, and Authority

This document is supportive and non-normative.

It introduces:

* no ontological primitives
* no empirical or diagnostic criteria
* no epistemic access claims
* no ethical rules

The Specification retains normative authority. Canonical definition owners retain their respective structural scope; mathematical support adds no independent experiential criterion.

The purpose of this document is to provide the core mathematical basis used
to express structural relations in the IER corpus.

This article also explains the core structures built directly from that
register: admissible futures, trajectories, partitions and factorization,
reachability contraction, directional geometry, and reachability margins.
The complete set of accepted supplementary idioms is registered separately in
*IER-math-addons*. Those forms include directed graphs, dynamical-region
language, frontier geometry, finite matrices and eigenmodes, stabilization and
update operators, and local narrative, diagnostic, and representational
formalisms. They remain grounded in the basis defined here and do not replace
it.

Mathematics in IER:

* clarifies structural organization
* stabilizes terminology
* provides compact notation

It does not introduce probability, optimization, measurement, or observer-relative interpretation.


## Informational Language Disclaimer

Within the core physical register, uses of the terms:

* information
* structure
* constraint
* state
* transition
* trajectory
* vector
* future cone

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


## Register Architecture

IER uses one mathematical basis with several accepted explanatory idioms.
The basis is:

```text
S                 physically admissible configurations
T                 lawful flow relation on S x S
R                 regime-relative subrelation of T
A(s)              successors admissible from s
gamma             a path or realized trajectory
P, pi_i           partitions and projections
non-factorization  missing recombinations in specified successor support
contraction        irreversible loss of reachability
```

Canonical articles may express structures grounded in this basis through the
following accepted idiom families:

* successor sets, trajectories, partitions, and projections
* directed graphs and graph paths
* topology, basins, attractors, phase spaces, and landscapes
* frontier vectors, future cones, curvature, criticality, margins, finite
  matrices, and eigenmodes
* stabilization-set and update operators
* narrative, diagnostic, analogical, and representational formalisms.

These idioms need not be translated away merely because the same structure
could be paraphrased using $S$, $T$, $R$, or $A(s)$. Their validity depends on
clear local typing and consistency with the core basis, not on uniform surface
notation throughout the corpus.

No accepted form introduces probability or requires advanced mathematics.
Terms borrowed from topology, geometry, dynamical systems, or linear algebra
carry only the bounded structural meanings stated by their IER definition
owners and by *IER-math-addons*.


## Minimal Formal Setup

Let $S$ denote the set of physically admissible global configurations of a system.

Configurations denote complete physically admissible global organization at a moment.

They introduce no change or coordination by themselves.


### Transition Relation

Physical law constrains which configurations may succeed which others.

Define a transition relation:

$$ T \subseteq S \times S $$

An ordered pair

$$ (s, s') \in T $$

means the system can transition from configuration $s$ to configuration $s'$.

No probabilities or observers are assumed.


## Orders of Information

IER distinguishes orders of information by the relational structure specified over the same underlying configuration set.

Each order introduces additional structural commitment.


### Configuration

At the configuration order only the elements of $S$ are specified.

Configurations describe what exists physically at a moment.

No change, coordination, or constraint is implied.

Configuration alone is never sufficient for experience.


### Flow

At the flow order the transition relation $T$ is introduced.

Flow specifies which configurations may follow which others.

The pair

$$ (S, T), \qquad T \subseteq S \times S $$

therefore defines a reachability structure.

Flow describes lawful admissible succession, not control, choice, or deliberation.


### Constraint

At the constraint order admissible transitions are restricted.

A constraint regime is defined as:

$$ R \subseteq T $$

Interpretation:

Only transitions in $R$ are admissible under that regime.

Constraint structure expresses global restrictions on evolution.


### Coherence

At the coherence order, intrinsic constraint concerns the present organization of activity and its continuation conditions.

Present unity consists in one self-updating organization whose constituent activities jointly transform the conditions of their own continuation.

This states the constitutive organization; it is not a necessary-and-sufficient
attribution test. The full membership relation states what constitutive inclusion
requires; a UEF's boundary is the constitutive extent of its operation, not a
spatial enclosure. A concrete attribution must justify which activities instantiate
that relation, distinguish joint resolution from interacting organizations, and
establish how activity maintains constitutive organization while changing its
continuation conditions. Neither causal coupling nor organizational maintenance
alone establishes a UEF. These are requirements on physical application of the
supplied account, not an additional mechanism left to complete the theory.

The earlier identification with all-partitions successor-support non-factorization is withdrawn. The fourth-order classification remains an explanatory commitment whose concrete physical instantiation requires independent evidence, not a mathematical test for experience. Ownership, membership, continuity and the identity proposal remain distinct.

### Structural Character of the Orders

The orders are produced by progressive enrichment of relational structure over the same configuration set.

```
configuration  : specify S
flow           : introduce T
constraint     : restrict R as a subset of T
coherence      : impose global intrinsic constraint
```

The increase in order represents greater structural commitment, not temporal differentiation.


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


## Reading a Finite Physical Model

Suppose a model uses binary coordinates for two physical components. At one declared frontier, law permits successors `00`, `01`, `10`, `11`; a physically specified organizational restriction makes `11` unavailable. This stipulation supplies the local comparison between $T$ and operative $R$, with $A(s)=\{00,01,10\}$. It is a conditional teaching model, not a method for inferring restriction from a drawing.

| Object | What the example states |
| --- | --- |
| $T$ | The four transitions are lawful under the baseline physical conditions. |
| $R$ | Three remain reachable under the operative organization. |
| $A(s)$ | Those three successors form one outgoing fibre at this frontier. |
| Actual successor `01` | One supported transition occurs; occurrence alone is not foreclosure of the other two. |
| Projected supports | Both are $\{0,1\}$; their product also contains the unavailable `11`. |

The last row shows non-factorization across this specified cut. It does not establish a mathematical claim over an entire declared partition family, and neither result establishes present unity, ownership, constitutive membership, continuity, or experience. Projecting a global relation over several source configurations would mix their different outgoing fibres; the product comparison must remain conditioned on the same source frontier.

At the next frontier, $A(s_1)$ is evaluated under its own physically effective conditions. Different successor labels do not prove that earlier reachability was irreversibly reduced. A realized path records succession; collapse requires its separately typed comparison, and numerical persistence requires full $\mathrm{Adj}_{dia}$. No symbol in this walkthrough supplies a chooser or probability weight.

## Trajectories

A trajectory through admissible structure may be written:

$$ \gamma = (s_0, s_1, ..., s_n) $$

such that

$$ (s_i, s_{i+1}) \in R $$

A trajectory is a structural description of realized continuation.

The actual physical occurrence of the next configuration is called successor realization.


## Reachability Contraction (Collapse)

Collapse corresponds to irreversible contraction of admissible futures.

If $t_c$ is a collapse time:

$$ A_{t_c^+} \subset A_{t_c^-} $$

Interpretation:

* a region of reachable futures disappears
* the admissible future structure strictly contracts.

Before/after inclusion requires common physical typing and a permissible mapping of the compared alternatives. Changed state labels or ordinary successor occurrence do not establish contraction.

Collapse is:

* discrete
* exclusive
* irreversible.


## Directional Geometry of Futures

Admissible futures may be interpreted geometrically as directions of continuation.

Let

$$ E_{\text{out}}(s) = { \vec{e}_1, \vec{e}_2, ..., \vec{e}_k } $$

represent admissible continuation directions from configuration $s$.

Vectors represent directions of propagation within admissible future structure.

They are:

* coordinate-free
* non-spatial
* purely structural.

Vector notation is a geometric shorthand and does not replace the underlying admissible-successor formulation.


## Future Cones

The set of admissible continuation directions forms a future cone.

Cone width may be written as $\Omega(s)$.

Interpretation:

* large $\Omega(s)$ → broad directional spread of reachable continuation
* small $\Omega(s)$ → narrow directional spread of reachable continuation
* $\Omega(s)=0$ → the described directions have no angular spread.

Zero spread does not establish a singleton successor set: distinct physical continuations can share one represented direction. A justified direction-to-successor correspondence is required for a cardinality claim.

Cone width represents directional spread, not probability.


## Alignment Angles

Let $\vec{v}(t)$ denote the current continuation direction.

For continuation direction $\vec{e}_i$, define the alignment angle
$\theta_i$.

Interpretation:

* small $\theta_i$ → strong alignment
* large $\theta_i$ → strong deviation.

Apparent decision-like reorientation may be described geometrically as turning within the future cone.


## Separation Angles

For two continuation directions $\vec{e}_i$ and $\vec{e}_j$, define the
separation angle $\phi_{ij}$.

Interpretation:

* small $\phi_{ij}$ → futures propagate similarly
* large $\phi_{ij}$ → futures diverge strongly.


## Directional Narrowing

Narrowing may be represented geometrically as contraction of cone width:

$$ \Omega(t+1) < \Omega(t) $$

This expresses change in directional spread while compared alternatives can remain reachable. Cone narrowing alone does not establish membership loss or predict collapse; narrowing is not required at every successor.


## Reachability Margin

Directional reachability margin describes graded proximity to loss of reachability.

For continuation $e_i$:

$$ m_i(s) = \frac{v_i}{v_i + c_i} $$

The ratio is defined only when $v_i+c_i>0$. With non-negative viability
and cost, zero cost and positive viability yield margin $1$; no margin is
defined at $v_i=c_i=0$. This domain restriction is not a collapse threshold.

where

* $v_i \ge 0$ is viability weight
* $c_i \ge 0$ is switching cost.

Properties:

$$ 0 \le m_i(s) \le 1 $$

Interpretation:

* larger margin → greater structural room before foreclosure
* smaller margin → closer to reachability loss.

Margins exist only while the continuation remains reachable.

They do not determine collapse.


## Example Scalar Deformation Variables

Application documents may introduce local scalar variables to describe an example system.

For example:

$$ \tau(t) = t_f - t $$

may denote time remaining until a boundary event.

The expression $|\Delta x(t)| \le \tfrac12 a_{\max} \tau^2$ uses:

* $\Delta x(t)$ for displacement or correction distance
* $\Delta x_{\max}(t)$ for maximum available correction distance
* $a_{\max}$ for a maximum acceleration bound
* $\tau$ for remaining time

A proportionality such as:

$$ c_i(t) \propto \frac{1}{\Delta x_{\max}(t)} $$

or an example form:

$$ c_i(t) = \frac{k}{\Delta x_{\max}(t)} $$

uses $k > 0$ as a positive scaling constant.

These variables are application-level descriptors.
They illustrate how ordinary continuous quantities may deform reachability margins before a discrete collapse event.
They do not introduce physics beyond the example and do not change the core IER mathematical register.


## Limits of IER Mathematics

The core basis is intentionally elementary. It includes:

* sets
* relations
* admissible futures
* trajectories
* partitions and projection maps
* predicate-defined subsets of existing sets
* vectors as directional notation
* angles, cone geometry, curvature, and criticality
* simple scalar ratios
* elementary inequalities and proportionalities in examples

The supplementary register in *IER-math-addons* also accepts graph and path
representations; topology, basin, attractor, phase-space, and landscape
language; finite frontier matrices and eigenmodes; stabilization and update
operators; and typed local narrative, diagnostic, analogical, and
representational formalisms.

These accepted forms may carry explanatory work in their owning articles.
They remain downstream of the core basis: none redefines physical
configuration, lawful flow, admissibility, collapse, or realized continuation.


### Predicate-Defined Subsets

Subsets of existing sets may be defined using standard set-builder notation:

$$ \{ x \in X \mid P(x) \} $$

where $P$ is a condition expressed using the allowed logical and relational forms.

Such predicates:

* do **not** introduce new primitives
* do **not** define new dynamics
* do **not** introduce probability, optimization, or epistemic structure

They serve only to select elements from already-defined sets based on structural conditions.


IER mathematics does not employ:

* probability
* optimization
* statistical inference
* manifold geometry
* measure theory
* functional analysis

Mathematics serves only to express structural admissibility and constraint organization.


## Summary

The IER mathematical register describes:

* configuration structure
* admissible transitions
* constraint regimes
* coherence under intrinsic constraint
* admissible futures
* trajectories through admissible structure
* partitions and projection maps
* predicate-defined subsets of existing structures
* collapse as reachability contraction
* directional future-cone geometry
* reachability margins
* application-level scalar deformation variables

Accepted supplementary forms are collected in *IER-math-addons*. They
include graph and matrix descriptions, dynamical-region and topology idioms,
local operators, and typed representational formalisms. They do not replace or
complete the structures above.

These forms provide compact notation for structural relations already defined in the theory.

They introduce no additional ontology and imply no probabilistic, computational, or observer-relative interpretation.


## Appendix A - Mathematical Background

This appendix summarizes the minimal mathematical concepts assumed in the IER corpus.
Readers familiar with elementary set theory and relations may skip this appendix.


### Sets and Relations

State set: $S$

Transition relation:

$$ T \subseteq S \times S $$

Constraint regime:

$$ R \subseteq T $$


### Partitions and Projection Maps

In discussions of intrinsic closure, the system may be partitioned into components.

Let

$$ P = {\Sigma_1, \Sigma_2, \dots, \Sigma_k} $$

be a partition of the system.

Projection maps are written as $\pi_i : S \rightarrow S_i$.

They map a global configuration to the configuration of subsystem $i$.

Induced relations:

$$ R_i = {(\pi_i(s),\pi_i(s')) \mid (s,s') \in R} $$

#### Restriction-Sensitive Structure

Properties defined over projected or restricted configurations need not be preserved under restriction.

Let $\Sigma \subseteq G$ and $A \subset \Sigma$.

A structural condition evaluated on $\Sigma$, such as:

* connectivity under a relation
* absence of boundary-crossing relations
* satisfaction of a structural predicate

may differ from the same condition evaluated on $A$, because:

* relations may include cross-boundary structure within $\Sigma$
* projection to $A$ removes that structure

Thus:

> structural properties defined via relations or predicates may fail to be preserved under restriction.

This behavior reflects standard properties of relations under projection and does not introduce new mathematical structure.


### Factorability

A regime $R$ factorizes across partition $P$ if

$$ (s,s') \in R \iff \forall i,\ (\pi_i(s),\pi_i(s')) \in R_i $$

A frontier-specific support comparison instead uses the outgoing fibre at a fixed source and its block projections at the same physical typing. Relation-level decomposability and fixed-source support factorization are different questions. A declared exhaustive partition claim requires exhaustive evidence for that mathematical claim, not for a unity verdict.

Failure across a specified cut establishes missing recombinations across that cut only. Neither that result nor an exhaustive non-product result establishes present unity, ownership, constitutive membership, numerical persistence or experience. Singleton or product support alone does not establish disunity. Concrete attribution of the stated present organization requires independent physical evidence.


### Admissible Futures

Admissible futures:

$$ A(s) = \{ s' \in S \mid (s,s') \in R \} $$

Time-indexed form:

$$ A_t = { s' \in S \mid (s(t),s') \in R(t) } $$


### Trajectories

A trajectory:

$$ \gamma = (s_0, ..., s_n) $$

with

$$ (s_i,s_{i+1}) \in R $$


### Reachability Contraction

Collapse:

$$ A_{t^+} \subset A_{t^-} $$


### Directional Geometry

Continuation directions:

$$ E_{\text{out}}(s) = {\vec{e}_1, \vec{e}_2, ..., \vec{e}_k} $$

Current continuation direction: $\vec{v}(t)$

Cone width: $\Omega(s)$

Alignment angle: $\theta_i$

Separation angle: $\phi_{ij}$

These quantities are geometric descriptors only.

They do not introduce optimization, probability, or literal spatial embedding.


### Reachability Margin Encoding

Directional reachability margin:

$$ m_i(s) = \frac{v_i}{v_i + c_i} $$

The ratio is defined only when $v_i+c_i>0$. With non-negative viability
and cost, zero cost and positive viability yield margin $1$; no margin is
defined at $v_i=c_i=0$. This domain restriction is not a collapse threshold.

where

* $v_i \ge 0$ is viability weight
* $c_i \ge 0$ is switching cost.

Bounds:

$$ 0 \le m_i(s) \le 1 $$

Reachability margin is:

* direction-specific
* pre-collapse
* non-probabilistic.


### Example Scalar Variables

Some application documents introduce ordinary scalar variables for examples.

Time remaining:

$$ \tau(t) = t_f - t $$

Maximum correction distance: $\Delta x_{\max}(t)$

Acceleration bound: $a_{\max}$

Example inequality: $|\Delta x(t)| \le \tfrac12 a_{\max} \tau^2$

Example switching-cost scaling:

$$ c_i(t) = \frac{k}{\Delta x_{\max}(t)} $$

where $k > 0$ is a positive scaling constant.

Here $\Delta$ is the Greek letter delta, conventionally used for change or difference.
These variables are local to the application example and do not add new IER primitives.


### Logical Notation

Some IER documents use standard logical notation when expressing structural relations or definitions.

Readers may encounter symbols such as:

$$ \forall,\ \exists,\ \Rightarrow,\ \iff,\ \neg,\ \neq,\ \equiv,\ \to $$

These symbols carry their ordinary meanings from elementary logic.

Their use in IER:

* expresses structural relations between mathematical statements
* does not introduce modal, probabilistic, epistemic, or semantic interpretation
* does not expand the mathematical register beyond the structures described in this document.

These logical forms may also be used inside set-builder expressions defining subsets of already-established structures.


### Mathematical Scope

The core mathematical basis is limited to:

* sets
* relations
* admissible futures
* trajectories
* partitions and projection maps
* predicate-defined subsets of existing sets
* vectors as directional notation
* angles, cone geometry, curvature, and criticality
* simple scalar ratios
* elementary inequalities and proportionalities in examples

The accepted supplementary register is defined in *IER-math-addons*. It
includes directed graphs and paths; topology, basins, attractors, phase spaces,
and landscapes; bounded finite-matrix and eigenmode notation for frontier
geometry; stabilization and update operators; and typed local narrative,
diagnostic, analogical, and representational formalisms.

No probability or optimization is introduced. Semantic or cognitive
representation is permitted only where an article explicitly defines a local
representational domain distinct from physical admissibility.

No advanced mathematical machinery is required by the accepted register.


### Appendix Orientation Signal

IER mathematics expresses:

* admissible configurations
* admissible transitions
* regime restriction
* trajectories
* directional continuation
* reachability contraction
* graded pre-collapse geometry

Mathematics clarifies structural admissibility only.

## Intermission - Structural Fact

A description of possible continuation does not choose the actual successor.
