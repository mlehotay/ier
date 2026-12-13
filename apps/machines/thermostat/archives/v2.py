#!/usr/bin/env python3
"""Thermostat v2: energy-balanced thermal return and effective contact history.

All parameters are illustrative. Results describe this model, not UEF status.
The v1 short-episode calculation remains in trace.py.
"""
from dataclasses import dataclass, replace
from fractions import Fraction as F
import json


@dataclass(frozen=True)
class Parameters:
    dt: F = F(1, 4)
    heater_capacity: F = F(1)
    room_capacity: F = F(4)
    sensor_capacity: F = F(1, 4)
    heater_room: F = F(1)
    room_sensor: F = F(1, 4)
    room_ambient: F = F(1, 2)
    power: F = F(2)
    lower: F = F(1)
    upper: F = F(2)
    recession_per_opening: F = F(0)

    def __post_init__(self):
        if min(self.dt, self.heater_capacity, self.room_capacity,
               self.sensor_capacity) <= 0:
            raise ValueError('time step and capacities must be positive')
        if min(self.heater_room, self.room_sensor, self.room_ambient,
               self.power, self.recession_per_opening) < 0:
            raise ValueError('conductances, power, and recession must be nonnegative')
        if self.lower >= self.upper:
            raise ValueError('hysteresis thresholds must be ordered')
        # Nonnegative Euler weights: passive updates cannot create overshoot.
        for capacity, conductance in (
            (self.heater_capacity, self.heater_room),
            (self.room_capacity, self.heater_room + self.room_sensor + self.room_ambient),
            (self.sensor_capacity, self.room_sensor),
        ):
            if self.dt * conductance > capacity:
                raise ValueError('time step exceeds the passive convex-update bound')


@dataclass(frozen=True)
class State:
    heater: F = F(1)
    room: F = F(1)
    sensor: F = F(1)
    contact: int = 1
    recession: F = F(0)

    def __post_init__(self):
        if self.contact not in (0, 1) or self.recession < 0:
            raise ValueError('invalid contact state or recession')


def energy(s, p):
    """Thermal energy above ambient, excluding control-contact work."""
    return (p.heater_capacity * s.heater + p.room_capacity * s.room
            + p.sensor_capacity * s.sensor)


def step(s, p, supplied_power=None):
    """Execute one simultaneous thermal update, then switch, then retain wear.

    supplied_power is a boundary heat input, not a completed-state write.
    Recession is an optional loaded-opening material-loss surrogate, in K of
    actuator displacement. It shifts both thresholds down. No renewal is modeled.
    """
    power = p.power * s.contact if supplied_power is None else supplied_power
    hr = p.heater_room * (s.heater - s.room)
    rb = p.room_sensor * (s.room - s.sensor)
    ra = p.room_ambient * s.room
    h = s.heater + p.dt * (power - hr) / p.heater_capacity
    r = s.room + p.dt * (hr - rb - ra) / p.room_capacity
    b = s.sensor + p.dt * rb / p.sensor_capacity
    q = (0 if b >= p.upper - s.recession else
         1 if b <= p.lower - s.recession else s.contact)
    # Contact switches a separately supplied control circuit. Its energy is
    # outside the three-node thermal budget; loaded opening is stipulated here.
    w = s.recession + p.recession_per_opening * (s.contact == 1 and q == 0)
    return State(h, r, b, q, w)


def run(initial, p, ticks=512, replay=None):
    states = [initial]
    for k in range(ticks):
        states.append(step(states[-1], p, None if replay is None else replay[k]))
    return states


def switching(states):
    return [{'tick': k, 'contact': s.contact}
            for k, s in enumerate(states[1:], 1)
            if s.contact != states[k - 1].contact]


def first_difference(left, right, field):
    return next((k for k, (a, b) in enumerate(zip(left, right))
                 if getattr(a, field) != getattr(b, field)), None)


def snapshot(s):
    return {name: str(getattr(s, name))
            for name in ('heater', 'room', 'sensor', 'contact', 'recession')}


def examine():
    p, initial = Parameters(), State()
    baseline = run(initial, p)
    transitions = switching(baseline)
    assert {row['contact'] for row in transitions} == {0, 1}
    assert len(transitions) >= 4

    # Hand-derived first step and thermal conservation on every executed cut.
    assert baseline[1] == State(F(3, 2), F(31, 32), F(1), 1)
    for contact in (0, 1):
        assert step(State(F(2), F(2), F(2), contact), p).contact == 0
        assert step(State(F(1), F(1), F(1), contact), p).contact == 1
        middle = F(3, 2)
        assert step(State(middle, middle, middle, contact), p).contact == contact
    for before, after in zip(baseline, baseline[1:]):
        assert energy(after, p) - energy(before, p) == p.dt * (
            p.power * before.contact - p.room_ambient * before.room)

    # Removing active heat supply produces passive cooling rather than renewal.
    passive = run(initial, replace(p, power=F(0)))
    assert all(energy(b, p) < energy(a, p)
               for a, b in zip(passive, passive[1:]))
    assert not any(row['contact'] == 0 for row in switching(passive))

    # A fixed power replay matches one history, but fails a contact intervention.
    power_replay = [p.power * s.contact for s in baseline[:-1]]
    assert run(initial, p, replay=power_replay) == baseline
    opened = replace(initial, contact=0)
    native_open = run(opened, p)
    replay_open = run(opened, p, replay=power_replay)
    assert native_open[1].heater == 1 and replay_open[1].heater == F(3, 2)
    assert first_difference(native_open, replay_open, 'sensor') == 3

    # Move the complete heater/room dynamics across an interface. Their
    # response to every contact input is preserved by the same recurrence,
    # including the sensor's return heat load; this relocates the resolver.
    remote = initial
    for expected in baseline[1:]:
        hr = p.heater_room * (remote.heater - remote.room)
        rb = p.room_sensor * (remote.room - remote.sensor)
        next_h = remote.heater + p.dt * (p.power * remote.contact - hr) / p.heater_capacity
        next_r = remote.room + p.dt * (hr - rb - p.room_ambient * remote.room) / p.room_capacity
        local = step(remote, p)
        remote = replace(local, heater=next_h, room=next_r)
        assert remote == expected

    # Optional physically interpreted consequence: loaded-opening erosion.
    # It is not an observation or a required feature of every thermostat.
    wear_p = replace(p, recession_per_opening=F(1, 64))
    worn = run(initial, wear_p)
    wear_events = switching(worn)
    assert all(b.recession >= a.recession for a, b in zip(worn, worn[1:]))
    assert worn[-1].recession == F(sum(row['contact'] == 0 for row in wear_events), 64)
    assert first_difference(baseline, worn, 'contact') is not None
    # Delete only the material consequence at a common later thermal state.
    probe_b = F(255, 128)  # Between worn upper threshold 127/64 and intact 2.
    probe = State(F(2), probe_b, probe_b, 1, F(1, 64))
    restored = replace(probe, recession=F(0))
    assert step(probe, wear_p).contact == 0
    assert step(restored, wear_p).contact == 1
    # An observer's counter that never enters a physical update has no effect.
    observer_count = 0
    observer = initial
    for expected in baseline[1:]:
        new = step(observer, p)
        observer_count += int(observer.contact == 1 and new.contact == 0)
        observer = new
        assert observer == expected

    # Finer integration must retain cycling and the intervention discrimination.
    fine_p = replace(p, dt=p.dt / 2)
    fine = run(initial, fine_p, ticks=1024)
    assert len(switching(fine)) >= 4
    assert abs(transitions[0]['tick'] * p.dt
               - switching(fine)[0]['tick'] * fine_p.dt) <= 2 * p.dt
    # Two nearby power settings must preserve the relation, not the exact ticks.
    nearby = {}
    for power in (F(7, 4), F(9, 4)):
        varied = run(initial, replace(p, power=power))
        assert len(switching(varied)) >= 4
        nearby[str(power)] = switching(varied)[0]['tick']
    # Provenance controls: forcing executes the update; installation does not.
    native = step(initial, p)
    forced = step(opened, p, supplied_power=p.power)
    installed = replace(native)  # Copy a completed state instead of advancing.
    assert native == forced == installed == baseline[1]
    provenance = [
        {'case': 'native', 'event': 'step', 'before': snapshot(initial),
         'after': snapshot(native)},
        {'case': 'forced', 'event': 'step_with_boundary_power',
         'power': str(p.power), 'before': snapshot(opened), 'after': snapshot(forced)},
        {'case': 'installed', 'event': 'copy_completed_state', 'after': snapshot(installed)},
        {'case': 'endpoint_only', 'event': None, 'after': snapshot(installed)},
    ]
    # These records describe this fixture's calls, not an endpoint classifier.
    return {
        'model': 'thermostat-organization-v2',
        'parameters': {name: str(getattr(p, name)) for name in p.__dataclass_fields__},
        'initial': snapshot(initial),
        'ticks': 512,
        'baseline_switches': transitions,
        'first_step': snapshot(baseline[1]),
        'energy_balance_exact_cuts': 512,
        'threshold_equality_and_deadband_cases': 6,
        'passive_energy_strictly_decreasing_cuts': 512,
        'replay_contact_intervention_next_heater': ['1', '3/2'],
        'replay_contact_intervention_sensor_difference_tick': 3,
        'worn_switches': wear_events,
        'recession_increment': '1/64',
        'final_recession': str(worn[-1].recession),
        'first_contact_difference_with_wear': first_difference(baseline, worn, 'contact'),
        'same_thermal_state_probe': snapshot(probe),
        'probe_contact_worn_restored': [0, 1],
        'observer_only_counter_openings': observer_count,
        'finer_step_switches': switching(fine),
        'nearby_power_first_opening_ticks': nearby,
        'provenance_controls': provenance,
        'qualification': 'not computed by this model',
    }


if __name__ == '__main__':
    print(json.dumps(examine(), indent=2))
