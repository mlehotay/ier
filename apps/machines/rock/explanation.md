# Rock: cohesion, frontier and distributed continuation

**Investigation note · v0.1 · noncanonical · idealized physical model**

## 1. Motivation

The photodiode, thermostat and stipulated squeaky gate present increasingly difficult questions about physical continuation. A directed photodiode can fail a return-dependence condition. The thermostat supplies positive witnesses of causal return, distributed thermal constraint, switching and effective history. In the squeaky-gate illustration, concrete differentiated activity and its consequence for later organization are not yet evidence of qualification. A nonqualifying gate is stipulated, not established by experiment.

A rock challenges the apparent distinction between passive material and regulator. Material cohesion is itself instantiated physical constraint. A rock can undergo deformation, vibration, residual stress, and fracture; these transformations affect subsequent activity. It is not obvious that an admissible operational boundary must correspond to a casing, sensor, switch, or even a biological membrane.

The research question is whether a finite cohesive material can instantiate the same relevant relations as the thermostat, and in particular whether it can bear a jointly resolved continuation at an independently justified scope. There is no categorical exclusion based on being made of stone, being externally loaded, or operating slowly. Neither spatial cohesion nor reciprocal coupling alone is sufficient.

This note follows the separate burdens in IER Specification, Intrinsic Closure, Processes, Ownership, Continuity, Closure Under Consequence, Subjecthood and Felt Character. The experiment is a noncanonical application; it neither changes those definitions nor establishes a physical rock as a UEF.

## 2. The physical idealization

The complete *declared model*, not a complete physical rock, is a freely moving two-dimensional triangular network. Twenty regions are point masses at reference positions

```
X(c,r) = (c + 0.5 (r mod 2), sqrt(3) r / 2)
c = 0..4, r = 0..3
```

All reference-nearest-neighbor pairs (distance 1) are connected by 43 central-force springs. Mass and spring stiffness are both one in dimensionless units. A bond has reference length L, stiffness k, tensile strain limit theta and Boolean intact state q. Its elastic force vanishes when removed. There is no central controller or chosen actuator.

The state at a time is x_i (position), v_i (velocity), q_b (bond survival), and history of actual losses/work. For the mechanical recurrence the cumulative ledger terms are bookkeeping only; they do not alter the successor. Bond survival is an operative history variable.

For an intact bond b joining i and j:

- r = x_j - x_i; ell = |r|; unit direction u = r / ell.
- Extension e = ell - L; tensile strain eps = e / L.
- Force on i from j is k e u; the force on j is the negative.
- Elastic energy U_b = k e² / 2.
- Fracture margin m_b = theta_b - eps_b.

Node accelerations are the sum of internal spring forces, prescribed external traction when present, and linear velocity damping divided by mass. There is no hard constraint forcing static equilibrium. Propagation is finite-time mechanical dynamics, not instantaneous global redistribution through an external solver. Numerical integration uses dimensionless dt=0.02, split exact velocity damping around a velocity-Verlet-like step, with fracture evaluated at the updated positions before the final kick.

The basic damage rule is deliberately discrete: when an intact bond reaches tensile strain >= theta, it is removed permanently and the stored spring energy at removal is entered as a fracture loss. Thresholds are 0.13 except for a small, geometrically declared interior weak seam in the matched traction experiments (0.045). Compression does not break bonds. There is no fictitious restoring spring across a removed bond. No continuum calibration, contact repulsion, mineral chemistry, crack-tip plasticity, healing, heat transfer, three-dimensional elasticity or viscoelastic creep is asserted.

The damping coefficient is 0.12 except in the undamped kick contrasts. Damping is an externalized/unresolved energy sink in this reduced description: heat generation and its return to the rock are not modeled. Fracture energy is likewise removed from resolved mechanics rather than modeled as a thermal or surface-energy process. These omissions matter for any physical ownership attribution.

## 3. Constraint geometry and the frontier

In the thermostat, thermal variables change a scalar switching guard. Here there are 43 coupled margins (fewer once bonds have broken), distributed across material regions. The admissible mechanical successor is produced by the full current state under the declared law and forcing. No process is independently given a free choice of break or persist.

Within this simplified model:
- Elastic continuation changes x and v without any permanent change of q.
- Fracture changes q from true to false, altering later forces and available mechanical paths.
- Persist denotes the absence of a bond removal; it is not the absence of activity.

These modes may serve as descriptive affordances at a justified grain. They are not an independently constructed menu of physically live alternatives. A deterministic time step has a single model successor for a complete state and forcing. A counterfactual range would require an independently specified perturbation class, not just a list of possible events. The vector of fracture margins is a useful projection of the frontier; it is not the canonical frontier R(t) or a complete continuation geometry.

The rock contains no distinguished switch through which all its constraints are channelled. The relation is distributed: force changes motion, motion changes extension, extension changes forces and can remove a bond, and a removed bond changes force production. A bond's contribution and its own subsequent strain can be mutually dependent. The fact that constraints redistribute does not, by itself, show globally non-externalizable resolution.

![Brittle lattice](figures/lattice-fracture.svg)

## 4. Comparison to the thermostat and gate

| Relation | Thermostat regulator | Squeaky gate illustration | Rock model |
|---|---|---|---|
| Physical configuration | Heating, room, bimetal and switch variables | Contact configuration, position, deformation | Node positions, velocities, survival of bonds |
| Native restriction | Thermal flow and guard conditions | Material contact and motion laws | Central forces and tensile thresholds |
| Return | Switching affects later thermal conditions of switching | Motion changes contacts governing later motion | Strain changes force, force changes later strain |
| Directional projection | Changes of thermal state, switch and wear | Changes in loading/yielding/vibration | Changes in energies, margin, intact count |
| Effective history | Switch-induced wear changes future thresholds | Wear changes subsequent motion | Bond loss changes future forces |
| Boundary question | Is thermal support or switching constitutive? | Is hinge/support/loading constitutive? | Are lattice regions, traction, damping and surrounding material constitutive? |

The rock's history is not simply an observer's stored record. The bond-survival vector participates directly in the successor law. Two geometrically similar lattices with different surviving bonds can have different force responses. This supplies a candidate for physically effective inherited deformation. Calling it canonical sedimentation would additionally require the canonical irreversible foreclosure and post-collapse integration relation; that relation is not established by the damage variable alone.

## 5. Experiments

All default runs last 20 dimensionless time units. The external force is held constant per step; matched pulse runs apply equal and opposite outward traction of magnitude 0.12 to every edge node until t=7, then zero. A kick is an initial velocity of 0.15 on all nodes in one edge column, not an ongoing external feedback controller.

| Run | Modification | Intended contrast |
|---|---|---|
| rest | No strain, kick or applied load | Stationary null control |
| isolated | Initial horizontal strain 0.035; damped; no applied load | Stored energy and transient coupled relaxation |
| pulse_elastic | Weak seam; traction; fracture rule disabled | Matched no-removal intervention |
| pulse_brittle | Same initial state, weak seam and traction; fracture enabled | Effective inherited change |
| kick_full | Left kick, intact, no damping or fracture | Propagation |
| kick_cut | Same kick; remove all bonds crossing central column cut before t=0 | Structurally separated negative control |
| kick_reverse | Right kick, intact, no damping or fracture | Reverse propagation |
| kick_reverse_cut | Same right kick; central cut | Reverse negative control |

Traction is an externally specified driver, not part of a model of the wider causal environment. "Isolated" means no applied traction, not thermodynamic isolation (its damping sink remains). An undamped kick conserves momentum and approximately conserves resolved energy but may continue to translate as a whole; edge speed is measured in the fixed reference frame, not a local stress or centre-of-mass-subtracted velocity. The cut control nevertheless demonstrates no motion at the initially stationary disconnected far edge.

### Observed results (default parameters)

- Rest stays unchanged at the model grain. This is a reduced mechanical equilibrium, not a statement about all microscopic activity.
- The pre-strained isolated lattice begins with resolved energy 0.010861 and ends with 0.0009343. It retains all 43 bonds. The run demonstrates relaxation, not independently verified termination of a UEF.
- Suppressing fracture leaves all 43 bonds intact. This is a deliberately altered model law, not a prospective trajectory in the brittle model after the first threshold crossing.
- In the brittle run, 15 bonds break in 13 integration events. The first is t=1.80; the last is t=8.18, after the external traction ends. 28 bonds remain in four graph-connected components.
- In the left-kick experiment the far-edge peak RMS speed is about 0.11417 with intact coupling and exactly zero in the cut control; reversing the kick gives 0.11346 and zero respectively.

![Matched pulse](figures/matched-fracture.svg)

![Reciprocal propagation](figures/reciprocal-kick.svg)

The graph components count says which nodes are connected by surviving paths. It is not a numerical count of UEFs. The cut intervention removes modeled dependencies; it does not show that the same restriction is independently resolved without changing the original regime.

## 6. Energy account and numerical limitations

Let E = kinetic + stored elastic energy. The ledger is

```
residual = E(t) + cumulative damping loss + cumulative fracture loss
             - E(0) - cumulative applied work
```

Applied work is computed from the constant-per-step external force dotted with the corresponding displacement. Damping loss is the change in kinetic energy across each exact damping substep. Fracture loss is the elastic energy of each removed spring at the removal positions. It is a model loss term, not a calibrated fracture toughness law. The discrete force update and late threshold detection leave a nonzero integration residual.

![Energy ledger](figures/energy-ledger.svg)

At dt=0.02, the maximum absolute ledger residual is 1.247e-3 in the brittle run and 1.231e-5 in the matched elastic run. For dt = 0.04, 0.02, 0.01 and 0.005, the brittle maximum residuals are approximately 2.50e-3, 1.25e-3, 6.23e-4 and 3.11e-4. All four runs end with 28 bonds and four graph components. This supports numerical refinement for these summaries, not proof of event-wise convergence, model correctness or physical validity. Threshold detection is discrete and ties can occur at a step.

![Refinement](figures/refinement.svg)

## 7. Directional signatures and descriptive compression

The observed signature is four symbols recording the signs of change over a native step in (kinetic energy, elastic energy, minimum margin among intact bonds, count of intact bonds), with tolerance 1e-9 in model units. Zero is a proxy within that tolerance, not a theoretical condition of stasis. If no intact bonds remain, the minimum is undefined (the plotting/recording interface represents it as null; the signature calculation uses zero only as a computational placeholder). None of the default runs reaches that case.

Counts and adjacencies record observed recurrence transitions; they neither enumerate the full physical state space nor establish transition closure. The browser explorer demonstrates that the same signature can recur in materially distinct positions, energies and margins. In particular, the minimum-margin variable may jump upward solely because the most stressed bond was removed, not because the whole lattice became viable.

## 8. IER qualification: what is and is not established

| Question | Evidence supplied | Still required |
|---|---|---|
| Candidate physical operation | Explicit model state, law, grain and finite time | Independently grounded physical mapping to a particular rock |
| Present unity / intrinsic closure | Recurrent mechanical contribution and force return | Show one jointly self-updating organization, rather than coupled independently settling subregions |
| Ownership | Bidirectional response disappears in severed control | Independently define the same relevant restriction and test whether resolution can be externalized or independently localized while preserving the candidate |
| Membership | Bonds and nodes contribute to future forces, and are affected by them | Global bearing, joint resolution, diachronic uptake and common typing for each proposed process at the same scope |
| Diachronic continuity | Native states physically produced by the model transition; irreversible survival vector | Full stage-indexed qualification, including the two-sided unique qualifying predecessor/successor; linear simulation trace is not proof |
| Qualitative character | Concrete simulated mechanical differentiation | Independent experiential qualification and mapping to a real physical occurrence |

The identity hypothesis remains conditional: if a concrete operation satisfies the full UEF conditions, it is its own experience and subject; no additional experiential ingredient or recipient is required. The lattice merely helps interrogate the physical antecedent. It does not establish experiential character, suffering, ethical status, or a rock-wide UEF.

## 9. Next tests

1. Replace a spatial partition with an independently evolving reactive boundary, not just a fixed replay or a cut. Determine whether a matched interface preserves counterfactual responses without carrying the original joint resolution with it.
2. Replace the damping and fracture sinks with explicit energy redistribution (including thermal dynamics). Assess whether these processes are support or constitutive.
3. Compare resolutions at several justified spatial and temporal grains, without choosing a desired UEF verdict as the criterion for selecting a boundary.
4. Add history-bearing plasticity and slow creep; keep threshold laws and timestep evidence explicit.
5. Consider balanced disturbances around maintained nonequilibrium, not only terminal relaxation. Do not assume that external energy supply entails external ownership.
6. Ask which aspects of cohesion are generic material persistence and which are an actual produced, jointly borne continuation of one operation.

The most productive next result may be a negative witness. If a particular restriction can settle independently on either side while preserving the claimed regime, that would discriminate ordinary cohesive persistence from qualifying closure more effectively than stipulating that rocks cannot experience.
