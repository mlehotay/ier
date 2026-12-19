---
ier:
  version: 10.12.4
  provides:
  - UC079
  - UI018
  tier: T2
  role: ELABORATION
  layer: future_cone
  domain:
  - boundary_and_futures
  - trajectories
  category: constraint_geometry
  status: canonical
  requires:
    hard:
    - IER-specification
    structural:
    - IER-futures
    - IER-non-product-state-spaces
    - IER-reachability-margin
    - IER-stabilization
    - IER-settlement
    - IER-resolution
    guardrails:
    - IER-canon
    - IER-nonentailment
  aligned_with:
  - certification: 10.12.5-core-theory
    reviewed_on: '2026-12-05'
    review: 55458023b75725b5c1042da7b6eb119975e197e2:traceability/reviews/public-repo-canon-10.12.5.md#member-27
  - certification: 10.12.5-public-repo-canon
    reviewed_on: '2026-12-05'
    review: df9aa54a1eee461a81844ea3f22746886d4e76bc:traceability/reviews/public-repo-canon-10.12.5-current-annotations.md#member-27
---
# Global Extendability

## Global Extendability in Non-Product Admissible-Future Structures

**Informational Experiential Realism (IER v10.12.4)**\
*T2 · ELABORATION · Non-Normative · Canon-Constrained*

## Status, Scope, and Authority

This document is explanatory and non-normative.

It:

* introduces no ontological primitives
* introduces no new dynamical laws
* does not redefine admissibility, viability, stabilization, possibility, or collapse
* introduces no selector, chooser, evaluator, or optimization mechanism
* introduces no probabilistic interpretation
* introduces no interpretation of quantum mechanics
* does not modify the identity claim of Informational Experiential Realism

Its purpose is narrow:

> to clarify the distinction between local reachability and global extendability within non-product admissible-future structures.

This clarification follows the canonical IER framework.

The relevant canonical IER documents govern this clarification.

If any statement here conflicts with canonical Tier-1 commitments, the canonical documents prevail.


## Orientation

Ordinary intuition tends to assume:

```text id="4x2m7q"
if a continuation is locally possible
then some global continuation must realize it
```

Pointwise product support permits combination of represented subsystem
successors at that frontier. It does not guarantee a further global trajectory.

However, *IER-non-product-state-spaces* establishes that admissible futures need not factorize into independently combinable subsystem continuations.

Within such structures:

* subsystem futures may become jointly constrained,
* local continuations may fail to combine globally,
* and continuation may cease to remain extendable despite remaining locally coherent.

This document clarifies that distinction.


## Reachability Is Not Extendability

*IER-reachability-margin* defines reachability as a binary boundary condition:

```text id="7m2r5w"
reachable
or
unreachable
```

A continuation is reachable if it remains admissible at the current history - future boundary.

However, reachability concerns only:

> immediate admissibility at the current frontier.

It does not guarantee:

* long-term continuation,
* stabilization,
* coherent propagation,
* or participation in any globally sustainable trajectory.

As *IER-stabilization* states:

> “Immediate reachability does not guarantee continued existence of admissible successors.”

This distinction is foundational.


## Extendability

A continuation is globally extendable if:

> it belongs to at least one admissible trajectory that can continue coherently under the global admissible-future structure.

Very loosely:

```text id="6r4m1x"
reachable now
is weaker than
extendable through continuation
```

Global extendability therefore concerns:

* persistence of admissible successors,
* coherent continuation across time,
* compatibility with coupled future topology,
* and participation in stabilizable trajectories.

Extendability is not:

* preference,
* selection,
* success,
* optimization,
* or persistence of local coherence alone.

It is a structural property of admissible continuation geometry. Every claim
must state the operative physical domain, global constraints, and continuation
horizon. A coherent finite extension is not an indefinite extension or a
proof of numerical subject continuity. For example, an immediate global
successor can be admissible while having no further coherent successor over
the horizon in question. This failure requires neither a selector nor a
retroactive removal of its original admissibility.


## Immediate Support and a Two-Step Horizon

Consider a declared model with $A(s)=\{u,v\}$, $A(u)=\{w\}$, and $A(v)=\{f\}$. Both $u$ and $v$ are immediately admissible physical successors. Stipulate that $u$ and $w$ preserve the organization under study, while $f$ is its failure configuration. Over a two-step coherent-continuation horizon, $s\to u\to w$ qualifies, whereas $s\to v\to f$ is lawful but fails that stated coherence condition.

Nothing retroactively removes $v$ from $A(s)$. The longer-horizon verdict concerns coherent extension, not immediate physical reachability or a new foreclosure event. The example needs no claim of non-product support: even a product fibre does not guarantee later coherent continuation. Separately, a forbidden recombination across a same-fibre partition fails immediate global admissibility before the horizon question arises. Neither comparison proves numerical subject continuity.

## Product and Non-Product Futures

In a product future structure:

```text id="5j1w8m"
local subsystem futures
combine freely
```

If subsystem A admits:

```text id="3q8v2m"
A1 A2
```

and subsystem B admits:

```text id="8n4r7x"
B1 B2
```

then all combinations remain globally admissible.

Pointwise product support establishes compatibility of these immediate
combinations only. A later horizon can introduce constraints or dead ends;
temporal extendability requires additional evidence even in this case.


In a non-product future structure:

```text id="1x7m3q"
some subsystem continuations
cannot coexist globally
```

Some combinations fail to belong to the admissible successor structure even while remaining locally coherent.

As established in *IER-non-product-state-spaces*:

> Individually projected results need not coexist in one globally admissible successor.

This produces the central distinction:

```text id="7v2k5m"
local reachability
does not guarantee
global extendability
```


## Local Coherence Without Global Extension

Within non-product future structures, a continuation may remain:

* locally reachable,
* locally coherent,
* locally viable,
* and structurally describable,

while still failing to participate in any globally extendable trajectory.

Distinguish two failures: subsystem continuations may fail to combine into
any immediate global successor; an actual global successor may be immediately
admissible but lack a coherent further extension over the stated horizon.
Subsystem support must come from projections of the same global fibre, rather
than unconstrained local permissions. Neither failure alone is a collapse event.

The important point is subtle.

The continuation is not:

* corrected,
* rejected,
* overridden,
* or removed by external arbitration.

Rather:

```text id="5w8m2r"
the continuation
never belonged
to any globally extendable future structure
```

The apparent contradiction arises because local admissibility and global extendability are distinct structural conditions.


## Reachability Margin and Extendability

The directional reachability-margin account introduces a graded descriptor as a pre-collapse measure of proximity to foreclosure.

A continuation may therefore possess:

* positive reachability margin,
* local viability,
* and temporary coherence,

while still lacking globally extendable continuation.

This reveals an important structural separation:

| structure            | question                                                             |
| --- | --- |
| reachability         | can the continuation occur immediately?                              |
| reachability margin  | how close is it to foreclosure?                                      |
| viability            | how robust is the future region?                                     |
| stabilization        | can coherent propagation persist?                                    |
| global extendability | does the continuation belong to any globally sustainable trajectory? |

These layers must not be conflated.


## Extendability and Stabilization

*IER-stabilization* defines stabilization in terms of extendable trajectories supporting coherent continuation under intrinsic constraint.

The stabilization set is $\Upsilon(A_{t^+})$.

A continuation may therefore remain:

* reachable,
* locally coherent,
* and temporarily viable,

while failing to belong to $\Upsilon(A_{t^+})$.

In such cases:

```text id="1m4k7x"
continuation exists locally
without globally stabilizable extension
```

This is not terminal collapse.

The global system may continue normally.

Only the local continuation fails to participate in any extendable admissible trajectory.


## Extendability and Settlement

*IER-settlement* (“What Settlement Is (Minimal Definition)”) uses a
bounded sense: irreversible foreclosure has left a single dynamically supportable
continuation in a declared comparison domain. Ordinary realization of one
successor is insufficient; already-singular continuation need not involve a
new settlement event. General collapse can leave several alternatives.

Non-product support alone does not establish that settlement in one region
affects every other region. The physical extent of actual settlement must be
justified through the operative relations and comparison.

Separately, the extendability comparison can establish:

```text id="6x2m8w"
some locally coherent descriptions
lack a globally sustainable extension
```

No selector removes the continuation.

No observer chooses among futures.

Static nonmembership in the extendable set is not removal of a previously
admissible physical successor. Settlement or collapse additionally requires
actual irreversible contraction under a physically justified comparison.

As *IER-resolution* emphasizes:

> Generic physical resolution need not be experiential agency.

UEF pipeline resolution retains its typed ownership context; the generic
physical use must not silently replace that context.

Extendability is therefore structural, not evaluative.


## Extendability and Trajectory Geometry

Ordinary branching-tree intuition assumes:

```text id="8q1v4m"
every locally reachable branch
extends into some future path
```

The assumption can fail through later coherence conditions even with pointwise product support; non-product support introduces the additional immediate combination question.

Instead:

```text id="5m7r2x"
continuation geometry
contains global compatibility constraints
```

Some represented extension attempts fail even without:

* viability vanishes locally,
* margins collapse immediately,
* or the global system fails,

but because:

* the continuation cannot participate in any globally coherent extension.

This resembles:

```text id="2k7m5w"
topological non-extendability
within coupled admissible-future structure
```

rather than ordinary collapse.


## Why This Appears Paradoxical

The tempting but unsupported reconstruction is:

```text id="9r2m5v"
if each subsystem continuation appears possible
then the combined continuation should also remain possible
```

This inference fails in non-product future structures.

Global admissibility is not reconstructed from independent subsystem permissions.

Instead:

```text id="3x7m1q"
the global admissible structure
determines
which local continuations
can coexist coherently
```

The resulting phenomenon may appear like:

* contradiction,
* retroactive correction,
* remote influence,
* or delayed inconsistency.

Under the present framing, however, the issue is simpler:

> some locally coherent continuations were never globally extendable.


## What This Document Does Not Claim

This document does not claim:

* that futures physically pre-exist
* that reality evaluates trajectories
* that continuations are chosen
* that entanglement requires consciousness
* that admissibility is probabilistic
* that local events are unreal
* that causality is bypassed
* that quantum systems are Unified Experiential Fields
* that collapse selects among possibilities

The account presented here is structural only.


## Structural Summary

Under Informational Experiential Realism:

* local reachability concerns immediate admissibility,
* stabilization concerns coherent extendable trajectories,
* non-product future structures constrain which continuations can coexist globally,
* and some locally coherent continuations therefore fail to belong to any globally extendable admissible trajectory.

Concise formulation:

```text id="6w1m8r"
local reachability
does not guarantee
global extendability
```

Or equivalently:

```text id="4m8x2q"
a continuation may remain locally coherent
while belonging to no globally stabilizable future
```

No additional metaphysical mechanism is required.


## Intermission - Structural Fact

A future may remain locally reachable while failing to participate in any extendable global continuation.

The failure is not correction.

It is non-extendability under coupled admissible structure.
