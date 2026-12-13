#!/usr/bin/env python3
"""Reconstruct Tononi 2008's binary photodiode at its stated logical grain.

The source gives D_next = S and no D-to-S influence. S_next = input is an
explicit boundary completion for repeated comparisons, not a semiconductor
model. Uniform repertoires below belong to the 2008 calculation only.
"""
from fractions import Fraction as F
from itertools import product
import json


STATES = tuple(product((0, 1), repeat=2))


def advance(state, boundary):
    sensor, detector = state
    return boundary, sensor


def history(initial, boundaries):
    states = [initial]
    for boundary in boundaries:
        states.append(advance(states[-1], boundary))
    return states


def log2_power_of_two(value):
    numerator, denominator = value.numerator, value.denominator
    assert numerator & (numerator - 1) == 0
    assert denominator & (denominator - 1) == 0
    return numerator.bit_length() - denominator.bit_length()


def divergence(actual, comparison):
    """Exact KL in bits for these power-of-two probability ratios."""
    assert sum(actual) == sum(comparison) == 1
    return sum((p * log2_power_of_two(p / q)
                for p, q in zip(actual, comparison) if p), F(0))


def examine():
    # Condition a uniform prior over (S0,D0) on current D1 = 1.
    compatible = [s for s in STATES if advance(s, 1) == (1, 1)]
    assert compatible == [(1, 0), (1, 1)]
    prior = [F(1, 4)] * 4
    actual = [F(int(s in compatible), len(compatible)) for s in STATES]
    assert actual == [0, 0, F(1, 2), F(1, 2)]
    assert divergence(actual, prior) == 1
    # At the S|D cut each singleton lacks an internal mechanism specifying
    # its past: their product is uniform. This is the specified 2008 cut.
    singleton = [F(1, 2), F(1, 2)]
    cut_repertoire = [a * b for a in singleton for b in singleton]
    assert divergence(actual, cut_repertoire) == 1
    # Two independent copies: total effective information 2, cross-copy Phi 0.
    joint = [a * b for a in actual for b in actual]
    potential_joint = [F(1, 16)] * 16
    assert divergence(joint, potential_joint) == 2
    assert divergence(joint, [a * b for a in actual for b in actual]) == 0

    rows = [{'before': list(s), 'boundary': u, 'after': list(advance(s, u))}
            for s in STATES for u in (0, 1)]
    # Direct dependence comparisons, not a support-factorization unity test.
    assert all(advance((s, 0), u) == advance((s, 1), u)
               for s, u in product((0, 1), repeat=2))
    assert all(advance((0, d), u)[1] != advance((1, d), u)[1]
               for d, u in product((0, 1), repeat=2))
    compared = 0
    for initial in STATES:
        for inputs in product((0, 1), repeat=4):
            native = history(initial, inputs)
            # Sensor supplier has no model of detector state or dynamics.
            sensor = initial[0]
            detector = initial[1]
            split = [(sensor, detector)]
            for boundary in inputs:
                completed_signal = sensor
                sensor = boundary
                detector = completed_signal
                split.append((sensor, detector))
            assert split == native
            assert native[2] == (inputs[1], inputs[0])
            compared += 1
    assert compared == 64

    # Fixed replay differs from the independent input-responsive supplier.
    reference = history((0, 0), (0, 0))
    changed = history((1, 0), (0, 0))
    assert reference[1][1] == 0 and changed[1][1] == 1
    # An actual return-sensitive architecture must fail the independence claim.
    def reciprocal(state, boundary):
        sensor, detector = state
        return detector, sensor
    assert reciprocal((0, 0), 0)[0] != reciprocal((0, 1), 0)[0]
    # Adding detector-local history does not create a D-to-S productive path.
    def detector_memory(state, boundary):
        sensor, detector = state
        return boundary, sensor ^ detector
    assert all(detector_memory((s, 0), u)[0] == detector_memory((s, 1), u)[0]
               for s, u in product((0, 1), repeat=2))
    assert detector_memory((1, 0), 0)[1] != detector_memory((1, 1), 0)[1]

    return {
        'source': 'Tononi 2008, Figures 1-2; pp. 219-222, 234-236',
        'scope': 'idealized binary sensor-detector pair; no hidden return path',
        'boundary_completion': 'S_next = u; D_next = S',
        'state_order': ['00', '01', '10', '11'],
        'fig1_actual_repertoire': [str(p) for p in actual],
        'fig1_effective_information_bits': 1,
        'single_pair_S_D_cut_relative_entropy_bits_2008': 1,
        'two_independent_pairs_effective_information_bits': 2,
        'two_independent_pairs_cross_pair_relative_entropy_bits': 0,
        'transition_rows': rows,
        'detector_to_sensor_effect': False,
        'sensor_to_detector_effect': True,
        'independent_supplier_matched_histories': compared,
        'two_step_state': ['u1', 'u0'],
        'fixed_replay_initial_sensor_intervention_detector': [0, 1],
        'reciprocal_adversary_detected': True,
        'detector_memory_without_sensor_bearing': True,
        'inference_limit': 'physical implementation and UEF status are assessed in prose',
    }


if __name__ == '__main__':
    print(json.dumps(examine(), indent=2))
