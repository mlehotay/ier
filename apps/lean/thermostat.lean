import Std.Internal.Rat
import Std.Tactic

/-!
Scope: executable exact-rational translation of the stipulated v3 thermostat
recurrence, with bounded witnesses for thermal return, joint switching,
interruption, supplier dependence and effective wear. General results concern
the relay's cases, a fixed supplier contract, composition of updates and
contact-event balance along native finite histories.
No physical membership or ownership predicates or IER implications are supplied.
Domain preservation is checked on declared probes, not proved for all states.
Real-valued dynamics, measured hardware, full event-to-event acceleration,
the 6296-update wear trace and full physical/subject continuity are absent.

Source: apps/machines/thermostat/src/thermostat_regulator_v3.py, SHA-256
243787217382b262811cac848fb8cb9c1b9949bcdcd45b71294333b924a84bb4.
The state describes the heater–room–sensor–contact loop, with external power
and ambient conditions; it does not identify the contact alone with that loop.
`closed = true` represents Python q = 1. Wear uses the OLD contact and guard;
the updated sensor and old wear decide switching. Time step is 1/4.

`Std.Internal.Rat` is Lean 4.19's internal normalized rational implementation,
not Mathlib's rational field API. Closed arithmetic facts use kernel `decide`,
not `native_decide`. Algebraic field laws and all-state rational well-formedness
are not established here. State constructors admit nominal preparations;
`Admissible` records the nonnegative physical domain separately.

These proofs neither establish nor exclude thermostat UEF qualification.
That remains an application question. Mathematical validity, physical adequacy
and warrant for experiential identity are separate. `#print axioms` reports
technical dependencies, not modeling choices or independent physical evidence.
This is not a proof or empirical validation of IER.
-/

set_option warningAsError true
set_option maxRecDepth 8192
set_option maxHeartbeats 8000000

namespace IER.Thermostat

abbrev Q := Std.Internal.Rat

structure State where
  h : Q
  r : Q
  b : Q
  closed : Bool
  w : Q
  deriving DecidableEq, Repr

def Admissible (s : State) : Prop :=
  0 ≤ s.h ∧ 0 ≤ s.r ∧ 0 ≤ s.b ∧ 0 ≤ s.w

instance (s : State) : Decidable (Admissible s) :=
  inferInstanceAs (Decidable (0 ≤ s.h ∧ 0 ≤ s.r ∧ 0 ≤ s.b ∧ 0 ≤ s.w))

def initial : State := ⟨1, 1, 1, true, 0⟩
def epsilon : Q := 1 / 64
def power (s : State) : Q := if s.closed then 2 else 0
def sensorNext (s : State) : Q := (3 * s.b + s.r) / 4
def guard (s : State) : Q := sensorNext s + s.w

/-- Physical gate: equality opens at 2 and closes at 1; otherwise it persists. -/
def relay (closed : Bool) (z : Q) : Bool :=
  if closed then (if 2 ≤ z then false else true)
  else (if z ≤ 1 then true else false)

def opens (s : State) : Bool := s.closed && !relay s.closed (guard s)
def closes (s : State) : Bool := !s.closed && relay s.closed (guard s)

/-- Supplied-power intervention. Only the native call below supplies `2q`. -/
def suppliedStep (p erosion : Q) (s : State) : State :=
  ⟨s.h + (p - s.h + s.r) / 4,
   s.r + (4 * s.h + s.b - 7 * s.r) / 64,
   sensorNext s,
   relay s.closed (guard s),
   s.w + (if opens s then erosion else 0)⟩

def step (erosion : Q) (s : State) : State := suppliedStep (power s) erosion s

def energy (s : State) : Q := s.h + 4 * s.r + s.b / 4

/-- Same update count and law throughout. No claim of physical stage identity. -/
def run (erosion : Q) : Nat → State → State
  | 0, s => s
  | n + 1, s => run erosion n (step erosion s)

theorem run_add (erosion : Q) (m n : Nat) (s : State) :
    run erosion (m + n) s = run erosion n (run erosion m s) := by
  induction m generalizing s with
  | zero => simp [run]
  | succ m ih =>
    simpa [Nat.succ_add, run] using ih (step erosion s)

theorem closed_opens_iff (z : Q) : relay true z = false ↔ 2 ≤ z := by
  simp [relay]

theorem open_closes_iff (z : Q) : relay false z = true ↔ z ≤ 1 := by
  simp [relay]

theorem deadband_persists (q : Bool) (z : Q)
    (belowUpper : ¬ 2 ≤ z) (aboveLower : ¬ z ≤ 1) : relay q z = q := by
  cases q <;> simp [relay, belowUpper, aboveLower]

theorem first_step : step 0 initial = ⟨3 / 2, 31 / 32, 1, true, 0⟩ := by decide

/-- Equality decisions are checked on nominal constant-temperature states. -/
theorem threshold_equalities :
    (step 0 ⟨2, 2, 2, true, 0⟩).closed = false ∧
    (step 0 ⟨1, 1, 1, false, 0⟩).closed = true := by decide

/-- R1: native closed-minus-open differences reach heater, room, then sensor. -/
theorem return_path :
    let a : State := { initial with closed := false }
    (run 0 1 initial).h - (run 0 1 a).h = 1 / 2 ∧
    (run 0 1 initial).r = (run 0 1 a).r ∧
    (run 0 1 initial).b = (run 0 1 a).b ∧
    (run 0 2 initial).r - (run 0 2 a).r = 1 / 32 ∧
    (run 0 2 initial).b = (run 0 2 a).b ∧
    (run 0 3 initial).b - (run 0 3 a).b = 1 / 128 ∧
    (step 0 ⟨3 / 2, 3 / 2, 3 / 2, true, 0⟩).closed = true ∧
    (step 0 ⟨2, 2, 2, true, 0⟩).closed = false := by decide

/-- R2: either change alone preserves the contact; the combination opens it. -/
theorem joint_guard :
    let base : State := ⟨3 / 2, 3 / 2, 3 / 2, true, 0⟩
    let sensor : State := { base with b := 11 / 6 }
    (step 0 base).closed = true ∧
    (step 0 { base with r := 5 / 2 }).closed = true ∧
    (step 0 sensor).closed = true ∧
    (step 0 { sensor with r := 5 / 2 }).closed = false ∧
    (step 0 { base with w := 1 / 4 }).closed = true ∧
    (step 0 { sensor with w := 1 / 4 }).closed = false := by decide

/-- Bounded R3 premise, not the 512-step loss/restoration experiment. -/
theorem interrupted_energy :
    energy (suppliedStep 0 0 initial) < energy initial ∧
    energy (step 0 initial) - energy initial = 3 / 8 ∧
    (suppliedStep 0 0 initial).closed = true := by decide

/-- Supplier inputs deliberately exclude contact and any contact-dependent
initialization. This is one same-source contract, not all physical replacements. -/
structure SupplierInput where
  h : Q
  r : Q
  b : Q
  w : Q
  deriving DecidableEq

def supplierInput (s : State) : SupplierInput := ⟨s.h, s.r, s.b, s.w⟩

def MatchesHeater (f : SupplierInput → Q) : Prop :=
  ∀ s, Admissible s → f (supplierInput s) = (step 0 s).h

/-- R4: a contact-blind heater-successor supplier cannot match this contract
on all admissible preparations. A responsive relocation is not excluded. -/
theorem no_contact_blind_supplier (f : SupplierInput → Q) : ¬ MatchesHeater f := by
  intro matchAll
  have a := matchAll initial (by decide)
  have b := matchAll { initial with closed := false } (by decide)
  have conflict : (step 0 initial).h =
      (step 0 { initial with closed := false }).h := a.symm.trans b
  exact (by decide : (step 0 initial).h ≠
    (step 0 { initial with closed := false }).h) conflict

/-- R5: otherwise matched preparations disagree solely through effective wear. -/
theorem wear_changes_switch :
    let fresh : State := ⟨2, 255 / 128, 255 / 128, true, 0⟩
    (step epsilon fresh).closed = true ∧
    (step epsilon { fresh with w := epsilon }).closed = false ∧
    (step epsilon { fresh with w := epsilon }).w = 1 / 32 := by decide

/-- Adverse order controls: updated sensor, but no premature wear increment. -/
theorem ordering_controls :
    let stale : State := ⟨1, 3, 7 / 4, true, 0⟩
    let premature : State := ⟨2, 127 / 64, 127 / 64, true, 0⟩
    stale.b < 2 ∧ (step 0 stale).closed = false ∧
    guard premature < 2 ∧ 2 ≤ guard premature + epsilon ∧
    (step epsilon premature).closed = true ∧
    (step epsilon premature).w = 0 := by decide

/-- The 45 source preparations used by the Python one-step qualification. -/
def probes : List State :=
  [initial, ⟨4, 1, 2, true, 0⟩, ⟨0, 2, 1, true, 0⟩,
   ⟨1, 0, 2, true, 0⟩, ⟨0, 0, 0, false, 2⟩] ++
  [false, true].flatMap (fun q =>
    ([0, 1 / 2, 1, 2] : List Q).flatMap (fun w =>
      ([0, 1 / 2, 1, 3 / 2, 2] : List Q).map (fun z => ⟨z, z, z, q, w⟩)))

/-- Rearranged thermal oracle with threshold priority independent of contact.
Thresholds cannot overlap; this is compared on the finite probe family only. -/
def oracle (erosion : Q) (s : State) : State :=
  let z := (3 * s.b + s.r) / 4 + s.w
  let q := if 2 ≤ z then false else if z ≤ 1 then true else s.closed
  ⟨(3 * s.h + s.r + power s) / 4,
   (4 * s.h + 57 * s.r + s.b) / 64,
   (3 * s.b + s.r) / 4, q,
   s.w + (if s.closed && !q then erosion else 0)⟩

def probeCheck (erosion : Q) (s : State) : Bool :=
  decide (Admissible s ∧ Admissible (step erosion s) ∧
    step erosion s = oracle erosion s ∧
    energy (step erosion s) - energy s = (power s - s.r / 2) / 4)

theorem ninety_oracle_checks :
    probes.length = 45 ∧
    probes.all (probeCheck 0) = true ∧
    probes.all (probeCheck epsilon) = true := by decide

def bit (q : Bool) : Nat := if q then 1 else 0

def openingCount : Bool → List Bool → Nat
  | _, [] => 0
  | q, t :: ts => (if q && !t then 1 else 0) + openingCount t ts

def closingCount : Bool → List Bool → Nat
  | _, [] => 0
  | q, t :: ts => (if !q && t then 1 else 0) + closingCount t ts

def endContact : Bool → List Bool → Bool
  | q, [] => q
  | _, t :: ts => endContact t ts

/-- Any finite binary contact history has this balance, including native runs.
Equality of event counts requires equal endpoint contacts, not arbitrary horizons.
This is bookkeeping, not a proof of continued cycling or UEF continuity. -/
theorem event_balance (history : List Bool) (q : Bool) :
    closingCount q history + bit q =
      openingCount q history + bit (endContact q history) := by
  induction history generalizing q with
  | nil => simp [openingCount, closingCount, endContact]
  | cons t ts ih =>
    have tailBalance := ih t
    cases q <;> cases t <;>
      simp [openingCount, closingCount, endContact, bit] at * <;> omega

/-- Successor contact observations along the actual recurrence. The initial
contact is supplied separately to the event ledger. -/
def contactHistory (erosion : Q) : Nat → State → List Bool
  | 0, _ => []
  | n + 1, s =>
    let t := step erosion s
    t.closed :: contactHistory erosion n t

theorem history_endpoint (erosion : Q) (n : Nat) (s : State) :
    endContact s.closed (contactHistory erosion n s) = (run erosion n s).closed := by
  induction n generalizing s with
  | zero => rfl
  | succ n ih => simpa [contactHistory, endContact, run] using ih (step erosion s)

theorem native_event_balance (erosion : Q) (n : Nat) (s : State) :
    closingCount s.closed (contactHistory erosion n s) + bit s.closed =
      openingCount s.closed (contactHistory erosion n s) + bit (run erosion n s).closed := by
  have balance := event_balance (contactHistory erosion n s) s.closed
  rw [history_endpoint] at balance
  exact balance

/-- A closed-start/open-end native history has one extra opening, regardless
of its duration. This does not compute when a particular run ends. -/
theorem native_opening_surplus (erosion : Q) (n : Nat) (s : State)
    (startsClosed : s.closed = true) (endsOpen : (run erosion n s).closed = false) :
    openingCount s.closed (contactHistory erosion n s) =
      closingCount s.closed (contactHistory erosion n s) + 1 := by
  have balance := native_event_balance erosion n s
  simpa [startsClosed, endsOpen, bit] using balance.symm

#print axioms run_add
#print axioms closed_opens_iff
#print axioms deadband_persists
#print axioms return_path
#print axioms joint_guard
#print axioms no_contact_blind_supplier
#print axioms wear_changes_switch
#print axioms ordering_controls
#print axioms ninety_oracle_checks
#print axioms event_balance
#print axioms history_endpoint
#print axioms native_event_balance
#print axioms native_opening_surplus

end IER.Thermostat
