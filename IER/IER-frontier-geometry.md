---
ier:
  tier: T2
  role: BRIDGE
  layer: future_cone
  domain:
  - history_and_propagation
  category: structural_history_II
  status: canonical
  filename: IER-frontier-geometry.md
  provides:
  - UC043
  requires:
    hard:
    - IER-specification
    - IER-math-addons
    structural:
    - IER-futures
    - IER-choice-space
    - IER-reachability-margin
    - IER-viability
    - IER-robustness
    - IER-collapse
    - IER-welding
    - IER-propagation
    - IER-sedimentation
    - IER-continuity
    guardrails:
    - IER-canon
    - IER-nonentailment
    - IER-diagnostics
  aligned_with:
  - certification: 10.12.5-core-theory
    reviewed_on: '2026-12-05'
    review: 55458023b75725b5c1042da7b6eb119975e197e2:traceability/reviews/public-repo-canon-10.12.5.md#member-25
  - certification: 10.12.5-public-repo-canon
    reviewed_on: '2026-12-05'
    review: df9aa54a1eee461a81844ea3f22746886d4e76bc:traceability/reviews/public-repo-canon-10.12.5-current-annotations.md#member-25
---

# Frontier Geometry

## Local Directional Reachability and Atomic Foreclosure

**Informational Experiential Realism (IER v10.11.6)**\
*T2 · BRIDGE · Non-Normative · Canon-Constrained*

## Status, Scope, and Authority

This article describes frontier geometry: the directional organization of
reachable continuation. It includes direction-dependent margins and their coupling,
and introduces no probability, selector, interior field, or additional causal
entity. The Specification retains normative authority; *IER-collapse*,
*IER-reachability-margin*, *IER-viability*, *IER-robustness*, and *Mathematical Add-ons*
retain their definition and notation scopes.

A graph or matrix describes physically instantiated continuation structure.
The system need not contain or compute either representation. Neither a
geometric fit nor the existence of a matrix establishes a UEF.

## The Frontier and Its Outgoing Continuations

Fix a physical candidate boundary, grain, interval, frontier configuration
$s$, and operative regime restriction. The admissible-successor fibre
$A(s)$ contains the successors allowed by that restriction. For UEF discourse,
the qualifying operation must already be established; geometry does not
supply its closure, ownership, or membership conditions.

A directed graph can represent configurations and admissible transitions.
For a finite local representation, index the represented outgoing
continuations by $I=\{1,\ldots,n\}$. Omitted continuations must be identified
as outside the representation or physically inadmissible. Omission from a
diagram is not foreclosure.

Each represented continuation may have nonnegative viability $v_i$ and
switching cost $c_i$. These quantities describe support and reorientation
resistance. They do not weight a lottery over successors.

## Directional Margins and Coupling

Different directions can have different sustainment margins. They can also
share coordination requirements, depend on overlapping organization, or
respond together to deformation. Independent scalar descriptions can omit
such coupling.

The normalized scalar in *IER-reachability-margin* is
$m_i=v_i/(v_i+c_i)$, defined when $v_i+c_i>0$. The approved local matrix
encoding uses a different diagonal:

$$ M_{ii}(s)=\frac{v_i}{c_i+\epsilon},\qquad \epsilon>0. $$

These are distinct encodings with distinct domains. The matrix diagonal is
nonnegative and need not be bounded by one. Its zero value does not establish
that the corresponding continuation is unreachable. Binary membership in
$A(s)$ must be assessed independently.

## Finite Local Matrix Encoding

Where a finite matrix representation is appropriate, use
$M(s)\in\mathbb{R}^{n\times n}$, symmetric and positive semidefinite.
The off-diagonal entries encode the chosen structural coupling among the
indexed continuations.

Symmetry and positive semidefiniteness are restrictions on this local
representation, not consequences of nonnegative diagonal entries or of
physical reachability alone. The chosen couplings must satisfy those
restrictions and have a justified physical interpretation. This article
supplies no universal method of extracting them from a system.

The matrix represents local geometry only. It does not represent transfer
of intrinsic constraint, a conserved resource, probabilistic correlation,
or simultaneous realization of several successors. Positive
semidefiniteness gives nonnegative eigenvalues; it supplies no theorem about
physical oscillation, stability, or collapse.

## Eigenstructure and Coupled Modes

The permitted finite local eigenstructure is

$$ M(s)q=\lambda q,\qquad q\ne0. $$

An eigenvector describes a coupled direction in the chosen encoding, and
its eigenvalue describes the corresponding encoded margin magnitude.
A small or zero eigenvalue is not a universal foreclosure threshold,
collapse trigger, or diagnosis of subjecthood. No dynamics of matrix powers,
inversion, or mode selection is introduced.

A diagram may illustrate three selected independent modes with positive and
negative orientations, giving six arrows around a center. A hexagonal compass
is an illustrative layout, not a claim that all frontiers have three modes,
that either sign is physically admissible, or that this diagram governs
actual continuation.

## A Zero Mode With Supported Continuations

As an illustrative finite encoding, let two represented continuations each have diagonal margin magnitude $1$ and chosen coupling $1$. Then

$$ M=\begin{pmatrix}1&1\\1&1\end{pmatrix}. $$

The matrix is symmetric and positive semidefinite, with eigenvalues $2$ and $0$. The zero eigenvector direction is proportional to $(1,-1)$; it is a signed combination in the encoding, not automatically an admissible physical continuation. Both indexed physical successors can remain supported. No eigenvalue calculation has removed either edge.

By contrast, independently establishing an actual irreversible loss of one of those physical successors would change its support status whether or not this matrix displayed a vanishing mode. The matrix explains coupled encoding; the physical comparison establishes foreclosure. The stipulated values demonstrate admissible notation, not a universal extraction rule or physical PSD theorem.

## Geometry and Atomic Collapse

Costs, margins, coupling, and directional spread can change while all
compared alternatives remain reachable. Smooth deformation is possible in
an appropriate model; it is not required at every physical frontier.

Collapse instead names atomic irreversible foreclosure of a connected region
of admissible continuation. In a common physically justified comparison,
its support change can be expressed as

$$ A_{t_c^+}(s)\subset A_{t_c^-}(s). $$

When configurations or labels differ across the event, the comparison must
use a justified physical mapping. Changing coordinates, narrowing a cone,
or setting an entry of $M$ to zero does not establish this contraction.
Collapse need not remove every sibling or leave a singleton successor.
Ordinary realization of one successor does not itself foreclose the others.

## Temporal Locality and Inherited Organization

$M(s)$ describes the selected current frontier. At a later configuration,
$M(s')$ describes its local geometry if the same representation remains
appropriate. The matrix is not a transported or conserved physical object.

When foreclosure occurs, welding incorporates its deformation and propagation
redistributes its consequences; stabilized inheritance can become sedimentation.
Previously inherited organization can remain effective at later frontiers.
A fresh collapse, welding, propagation, or sedimentation episode is not
required whenever a successor is realized or a matrix is redescribed.

## Boundaries of the Representation

Viability concerns sustainment under recruitment; robustness concerns
intra-regime deformation tolerance. Neither establishes numerical identity.
A graph path or continuous matrix family also fails to establish the full
stage relation governing a token UEF operation.

The finite matrix and graph are optional descriptions of one physical
admissibility structure. They introduce no second space or force, selector,
probability distribution, graded collapse, experience threshold, or moral
ranking. Concrete physical encoding and attribution remain research burdens.

## Intermission - Structural Fact

A disappearing mode in a representation is not yet a disappearing physical future.
