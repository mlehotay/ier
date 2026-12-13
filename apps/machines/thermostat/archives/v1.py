#!/usr/bin/env python3
"""Exact short-episode calculation for ier-thermostat-investigation.md.

Coordinates are normalized model units, not calibrated physical measurements.
"""
from fractions import Fraction as F


def step(state, supplied_heater=None):
    b, q, h, t = state
    next_b = (b + t) / 2
    next_h = (h + 4 * q) / 2 if supplied_heater is None else supplied_heater
    next_t = (t + h) / 2
    next_q = 0 if next_b >= 1 else 1 if next_b <= -1 else q
    return next_b, next_q, next_h, next_t


def trajectory(initial, ticks=6, replay=None):
    states = [tuple(F(v) for v in initial)]
    for k in range(ticks):
        states.append(step(states[-1], None if replay is None else replay[k + 1][2]))
    return states


def main():
    a = trajectory((0, 1, 0, 0))
    b = trajectory((0, 0, 0, 0))
    c = trajectory((0, 1, 0, F(1, 2)))
    print('tick | A (B,q,H,T) | B (B,q,H,T) | C (B,q,H,T)')
    for k, row in enumerate(zip(a, b, c)):
        print(str(k) + ' | ' + ' | '.join('(' + ','.join(map(str, x)) + ')' for x in row))
    # Independent hand-derived checkpoints and threshold/update-order checks.
    assert a[4] == (F(5, 4), 0, F(15, 4), F(11, 4))
    assert c[6] == (F(171, 64), 0, F(15, 16), F(329, 128))
    for q in (0, 1):
        assert step(tuple(map(F, (1, q, 0, 1))))[1] == 0
        assert step(tuple(map(F, (-1, q, 0, -1))))[1] == 1
        assert step(tuple(map(F, (0, q, 0, 0))))[1] == q
    assert [x[1:3] for x in a] == [x[1:3] for x in c]
    print('A/C sensor difference at tick 3:', c[3][0] - a[3][0])
    print('Ticks closed before opening:', sum(x[1] for x in a[:4]))
    replay = trajectory((0, 1, 0, 0), replay=a)
    assert replay == a
    # Open the initial contact: native heating changes, a fixed replay ignores it.
    replay_open = trajectory((0, 0, 0, 0), replay=a)
    assert replay_open[1][2] == 2 and b[1][2] == 0
    print('Contact intervention, next native/replayed heater:', b[1][2], replay_open[1][2])
    print('Exact trace, equality/deadband controls, and replay intervention verified.')


if __name__ == '__main__':
    main()
