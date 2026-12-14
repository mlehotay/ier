# Thermostat in Lean

Status: experimental, non-canonical model and proofs

[thermostat.lean](thermostat.lean) translates the exact v3 thermostat recurrence
and proves bounded relation witnesses and several general bookkeeping results.
It models the heater–room–sensor–contact regulating loop, with optional effective
wear, external electrical supply and fixed ambient conditions. The bimetal
contact alone is a different candidate boundary.

The thermostat might qualify as a UEF; this module neither establishes nor
excludes it. It does not supply physical definitions or satisfaction proofs for
constitutive membership, intrinsic global bearing, non-externalizable resolution
or the full subject-continuity conditions. Compilation cannot settle those
questions or independently justify experiential identity.

## The recurrence

The state has exact rational coordinates `h`, `r`, `b`, `w` and a Boolean
`closed`, corresponding to the Python model's binary `q`.
`Admissible` records nonnegative thermal coordinates and wear. Constructors
also permit nominal states outside this physical domain; there is no claim
that every constructible state is physically admissible or reachable.

One update is:

```text
h' = h + (2q - h + r)/4
r' = r + (4h + b - 7r)/64
b' = (3b + r)/4
z  = b' + w

closed contact: open if z >= 2; otherwise remain closed
open contact: close if z <= 1; otherwise remain open
w' = w + erosion if this update opens the contact; otherwise w
```

The step is `1/4` in the source model's uncalibrated time units. `erosion = 0`
is frozen wear and `epsilon = 1/64` is active wear. Thermal updating uses the
source contact, switching reads the updated sensor and source wear, and wear
changes last. The new contact gates the following interval. `suppliedStep`
replaces native power `2q` with a declared input; it is an intervention, not
an alternative scheduling of the native law.

The [machine explanation](../machines/thermostat/explanation.md) owns the
physical abstraction and its limits. The unchanged Python source is pinned at
SHA-256 `243787217382b262811cac848fb8cb9c1b9949bcdcd45b71294333b924a84bb4`.

## What is proved

| Declaration | Result and scope |
| --- | --- |
| `first_step` | The default successor is `(3/2,31/32,1,true,0)` |
| `closed_opens_iff`, `open_closes_iff`, `deadband_persists` | General relay case rules, including equality and hysteretic persistence |
| `return_path` | Two native preparations differing only in contact produce heater difference `1/2`, room difference `1/32`, then sensor difference `1/128`; thermal preparations also change the contact decision |
| `joint_guard` | Selected room/sensor and wear/sensor pairs open jointly while either change alone preserves contact |
| `interrupted_energy` | A one-step zero-power intervention loses modeled thermal energy; the powered default step gains `3/8` |
| `no_contact_blind_supplier` | No single heater-successor function of the fixed `(h,r,b,w)` input can reproduce every admissible native preparation while ignoring contact |
| `wear_changes_switch` | Matched thermal/contact preparations with different retained wear make different switching decisions |
| `ordering_controls` | A stale-sensor rule and a premature wear increment would disagree with the stipulated update |
| `ninety_oracle_checks` | Forty-five source preparations at each of two wear settings agree with a rearranged oracle, preserve the declared domain and satisfy the native energy budget |
| `run_add` | Splitting a finite run at any update count preserves its endpoint under the same law |
| `history_endpoint`, `native_event_balance` | The contact ledger follows native updates; closings plus the initial closed bit equal openings plus the final closed bit |
| `native_opening_surplus` | Any native history beginning closed and ending open has exactly one more opening than closing |

The supplier theorem has a specific contract. Both contact preparations expose
the same input to the supplier, but require different heater successors. A
replacement allowed to read contact, retain its return path or initialize itself
differently for the two preparations is outside that independence contract.
The theorem does not exclude every relocation or establish a constitutive
boundary by itself.

The event-balance theorem explains why openings and closings need not be equal.
It is connected to `step` through `contactHistory`; it does not prove ongoing
cycling. In particular, it does not independently reproduce the Python run's
6296-update stopping result or its 64-opening/63-closing totals.

## Relation-suite coverage

The [Python protocol](../machines/thermostat/tests/protocol.md) and its complete
R1–R6 suite remain the source for the longer experiments.

| Relation | Lean coverage |
| --- | --- |
| R1: productive return | Short exact return-path and thermal-switching witnesses |
| R2: joint compatibility | Both declared common-source joint-guard fixtures |
| R3: upkeep | A one-step interruption premise; not the 512-step interruption, resumption and installation comparisons |
| R4: suppliers | A general impossibility result for the declared contact-blind heater-output contract; not the complete replay, relocation or photodiode study |
| R5: effective history | Matched-wear and ordering witnesses; not the long frozen/active trajectory divergence |
| R6: event composition and degradation | General update composition and native event-count balance; not the accelerated event solver or exhaustion/asymptotic proof |

The energy identity and domain preservation are checked on the finite probe
family, not proved for every admissible rational state. Rational modeling does
not enumerate the continuous physical state space. No UEF score, classifier or
new physical qualification condition is introduced.

## Run and compare

From this directory:

```sh
make check-thermostat
make check-thermostat-parity
make
```

`make` includes the thermostat alongside the four existing Lean modules.
From the development repository root, `make check-lean` checks all five.
The optional parity target additionally requires Python 3 and the sibling
`apps/machines` project; the Lean proof target itself needs neither.

[check_thermostat.py](check_thermostat.py) imports the pinned Python engine,
generates 104 concrete endpoint equalities and asks Lean to prove them against
the new module: 90 one-step oracle cases, eight ordering/wear controls and six
short trajectory endpoints. It refuses a changed engine fingerprint and keeps
generated proof files temporary. This supplies bounded cross-language evidence,
not a universal equivalence theorem or a new empirical test of hardware.

The module uses Lean 4.19.0's `Std.Internal.Rat` without Mathlib. This is an
internal normalized-rational implementation, so a toolchain upgrade needs
review. Closed arithmetic proofs use kernel `decide`, not `native_decide`.
The module prints technical axiom dependencies for its principal results;
`propext` and, for the event arithmetic, `Quot.sound` are standard Lean axioms.
These reports do not list every modeling assumption or certify physical
applicability. No unproved physical premise is represented as an accepted UEF.
