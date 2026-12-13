#!/usr/bin/env python3
"""Exact, bounded thermostat relation checks; no UEF classifier.

Without arguments, check the suite without writing evidence. --output-dir
creates a fresh replayable bundle; --verify checks one without changing it.
"""
import argparse
from dataclasses import replace
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
from pathlib import Path
import sys

from thermostat_regulator_v3 import State, energy, fluxes, guard_coordinate, step

THERMOSTAT = Path(__file__).resolve().parents[1]
PACKAGE = THERMOSTAT
MACHINES = THERMOSTAT.parent
PROTOCOL = THERMOSTAT / 'tests/protocol.md'
ENGINE = PACKAGE / 'src/thermostat_regulator_v3.py'
EXPECTED_ENGINE = '243787217382b262811cac848fb8cb9c1b9949bcdcd45b71294333b924a84bb4'
EPS = Q(1, 64)
FIELDS = ('h', 'r', 'b', 'q', 'w')
A = ((Q(3, 4), Q(1, 4), Q(0)),
     (Q(1, 16), Q(57, 64), Q(1, 64)),
     (Q(0), Q(1, 4), Q(3, 4)))
U = (Q(1, 2), Q(0), Q(0))


class Failure(Exception):
    def __init__(self, message, result='COUNTEREXAMPLE'):
        super().__init__(message)
        self.result = result


def require(condition, message, result='COUNTEREXAMPLE'):
    if not condition:
        raise Failure(message, result)


def file_hash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def state_values(s):
    return tuple(getattr(s, key) for key in FIELDS)


def state_json(s):
    return {key: str(getattr(s, key)) for key in FIELDS}


def rational_hash(values):
    """Hash canonical exact fractions in binary, without huge decimal strings."""
    digest = hashlib.sha256()
    for value in values:
        value = Q(value)
        for integer in (value.numerator, value.denominator):
            raw = abs(integer).to_bytes(max(1, (abs(integer).bit_length()+7)//8), 'big')
            digest.update(b'-' if integer < 0 else b'+')
            digest.update(len(raw).to_bytes(8, 'big'))
            digest.update(raw)
    return digest.hexdigest()


def state_hash(s):
    return rational_hash(state_values(s))


def line_bytes(value):
    return (json.dumps(value, sort_keys=True, separators=(',', ':')) + '\n').encode()


class Trace:
    """Initial exact state + ordered actions reconstruct every exact successor.

    State hashes bind that reconstruction without dumping thousands of digits
    per coordinate at every long-horizon update. Installs carry complete states.
    """
    def __init__(self, name, initial, erosion, directory=None):
        self.name = name
        self.state = initial
        self.erosion = erosion
        self.tick = self.segment = self.installs = 0
        self.events = []
        self.digest = hashlib.sha256()
        self.path = directory / (name + '.jsonl') if directory else None
        self.file = self.path.open('xb') if self.path else None
        self.emit({'event': 'prepare', 'state': state_json(initial),
                   'erosion': str(erosion), 'tick': 0, 'segment': 0})

    def emit(self, record):
        data = line_bytes(record)
        self.digest.update(data)
        if self.file:
            self.file.write(data)

    def advance(self, power=None, relocated=False):
        before = self.state
        if relocated:
            after, reads = relocate(before, self.erosion)
            kind = 'responsive-relocation-step'
        else:
            after = step(before, self.erosion) if power is None else supplied_step(before, power, self.erosion)
            reads = None
            kind = 'native-step' if power is None else 'step-with-supply-intervention'
        self.tick += 1
        action = 'open' if before.q > after.q else 'close' if before.q < after.q else 'persist'
        if action != 'persist':
            self.events.append([self.tick, action])
        self.emit({'event': kind, 'tick': self.tick, 'segment': self.segment,
                   'source_sha256': state_hash(before), 'after_sha256': state_hash(after),
                   'contact_before': before.q, 'contact_after': after.q,
                   'wear_after': str(after.w), 'power': str(2*before.q if power is None else power),
                   'action': action, 'receiver_reads': reads})
        self.state = after
        return after

    def install(self, state):
        before = self.state
        self.segment += 1
        self.installs += 1
        self.state = state
        self.emit({'event': 'install-completed-state', 'tick': self.tick,
                   'segment': self.segment, 'source_sha256': state_hash(before),
                   'state': state_json(state)})

    def finish(self):
        if self.file:
            self.file.close()
        return {'trace': self.name + '.jsonl', 'sha256': self.digest.hexdigest(),
                'updates': self.tick, 'installations': self.installs,
                'switches': self.events, 'final_state_sha256': state_hash(self.state)}


def supplied_step(s, power, erosion=Q(0)):
    """Only the heater input is intervened on; all other changes are native."""
    if power < 0:
        raise ValueError('Negative supplied power')
    native = step(s, erosion)
    return replace(native, h=s.h+(power-s.h+s.r)/4)


def relocate(s, erosion=Q(0)):
    """Remote heater/room retain their state and read actual receiver inputs."""
    reads = []

    def receive(key):
        reads.append(key)
        return getattr(s, key)

    q, b = receive('q'), receive('b')
    remote_h = (3*s.h+s.r+2*q)/4
    remote_r = (4*s.h+57*s.r+b)/64
    local = step(s, erosion)
    return replace(local, h=remote_h, r=remote_r), reads


def supplier_result(preserves, receiver_reads):
    if not preserves:
        return 'response-not-preserved'
    return 'preserved-with-return' if receiver_reads else 'independent-at-declared-cut'


def require_supplier_label(label, preserves, reads):
    require(label == supplier_result(preserves, reads), 'Unsupported supplier label', 'APPARATUS-FAIL')


def require_native_provenance(trace_result):
    require(trace_result['installations'] == 0, 'Installed endpoint labeled native production', 'APPARATUS-FAIL')


def witness(s, erosion=Q(0)):
    t = step(s, erosion)
    return {'source': state_json(s), 'successor': state_json(t),
            'guard': str(guard_coordinate(s)),
            'fluxes': [str(v) for v in fluxes(s)],
            'action': 'open' if s.q > t.q else 'close' if s.q < t.q else 'persist'}


def expect_rejected(call, message):
    try:
        call()
    except Failure:
        return
    raise Failure(message, 'APPARATUS-FAIL')


def qualify():
    probes = [State(), State(Q(4), Q(1), Q(2)), State(Q(0), Q(2), Q(1)),
              State(Q(1), Q(0), Q(2)), State(Q(0), Q(0), Q(0), 0, Q(2))]
    probes += [State(z, z, z, q, w) for q in (0, 1)
               for w in (Q(0), Q(1, 2), Q(1), Q(2))
               for z in (Q(0), Q(1, 2), Q(1), Q(3, 2), Q(2))]
    count = 0
    for erosion in (Q(0), EPS):
        for s in probes:
            t = step(s, erosion)
            sensor = (3*s.b+s.r)/4
            q = 0 if sensor+s.w >= 2 else 1 if sensor+s.w <= 1 else s.q
            oracle = State((3*s.h+s.r+2*s.q)/4, (4*s.h+57*s.r+s.b)/64,
                           sensor, q, s.w+erosion*(s.q == 1 and q == 0))
            require(t == oracle, 'One-step oracle mismatch', 'APPARATUS-FAIL')
            require(supplied_step(s, Q(2*s.q), erosion) == t, 'Native adapter mismatch', 'APPARATUS-FAIL')
            remote, reads = relocate(s, erosion)
            require(remote == t and reads == ['q', 'b'], 'Relocation mismatch', 'APPARATUS-FAIL')
            event = next_event(s, erosion, horizon=1)
            require((event['status'] == 'event') == (s.q != t.q),
                    'One-step event predictor mismatch', 'APPARATUS-FAIL')
            if event['status'] == 'event':
                require(event['state'] == t, 'One-step event endpoint mismatch', 'APPARATUS-FAIL')
            for power in (Q(0), Q(3, 2), Q(2)):
                forced = supplied_step(s, power, erosion)
                require(energy(forced)-energy(s) == (power-s.r/2)/4,
                        'Intervention energy mismatch', 'APPARATUS-FAIL')
                require(min(forced.h, forced.r, forced.b, forced.w) >= 0,
                        'Positivity mismatch', 'APPARATUS-FAIL')
            count += 1
    require(step(State()) == State(Q(3, 2), Q(31, 32), Q(1)), 'First-step mismatch', 'APPARATUS-FAIL')
    stale = State(Q(1), Q(3), Q(7, 4), 1)
    require(stale.b < 2 and step(stale).q == 0, 'Stale sensor mutant not detected', 'APPARATUS-FAIL')
    premature = State(Q(2), Q(127, 64), Q(127, 64), 1)
    require(guard_coordinate(premature) < 2 <= guard_coordinate(premature)+EPS
            and step(premature, EPS).q == 1, 'Premature wear mutant not detected', 'APPARATUS-FAIL')
    expect_rejected(lambda: require_supplier_label('independent-at-declared-cut', True, ['q', 'b']),
                    'Relocation mislabeled independent')
    expect_rejected(lambda: require_supplier_label('preserved-with-return', False, []),
                    'Broken replay mislabeled responsive')
    expect_rejected(lambda: require_native_provenance({'installations': 1}),
                    'Installation mislabeled native')
    return {'status': 'SUPPORT', 'oracle_and_adapter_probes': count,
            'adverse_controls': ['stale-sensor', 'premature-wear', 'relocation-label',
                                 'replay-label', 'installed-provenance']}


def run_trace(name, initial, erosion=Q(0), count=512, directory=None, power=None,
              relocated=False, install_at=None, observer=False):
    trace = Trace(name, initial, erosion, directory)
    states = [initial]
    observer_count = 0
    try:
        for tick in range(count):
            if install_at is not None and tick == 64:
                trace.install(install_at)
                states[-1] = install_at
            before = trace.state
            after = trace.advance(None if power is None else power(tick, before), relocated)
            if observer:
                observer_count += int(before.q > after.q)
            states.append(after)
        return states, trace.finish(), observer_count
    finally:
        if trace.file and not trace.file.closed:
            trace.file.close()


def r1(directory):
    left, lt, _ = run_trace('r1-open', State(q=0), count=3, directory=directory)
    right, rt, _ = run_trace('r1-closed', State(), count=3, directory=directory)
    require(right[1].h-left[1].h == Q(1, 2) and right[1].r == left[1].r
            and right[1].b == left[1].b, 'R1 first-step prediction')
    require(right[2].r-left[2].r == Q(1, 32) and right[2].b == left[2].b, 'R1 room propagation')
    require(right[3].b-left[3].b == Q(1, 128), 'R1 sensor propagation')
    require(all(a.q == b.q == 1 for a, b in zip(left[1:], right[1:])), 'R1 native contact histories')
    sources = [State(z, z, z) for z in (Q(3, 2), Q(2))]
    require([step(s).q for s in sources] == [1, 0], 'R1 thermal return')
    return {'status': 'SUPPORT', 'traces': [lt, rt],
            'thermal_return': [witness(s) for s in sources],
            'sensor_difference_update_3': '1/128'}


def r2():
    root = State(Q(3, 2), Q(3, 2), Q(3, 2))
    cases = {}
    for field, amount in (('r', Q(1)), ('w', Q(1, 4))):
        sources = [root, replace(root, **{field: getattr(root, field)+amount}),
                   replace(root, b=root.b+Q(1, 3)),
                   replace(root, b=root.b+Q(1, 3), **{field: getattr(root, field)+amount})]
        require([guard_coordinate(s) for s in sources] == [Q(3, 2), Q(7, 4), Q(7, 4), Q(2)],
                'R2 joint guards')
        require([step(s).q for s in sources] == [1, 1, 1, 0], 'R2 joint compatibility')
        cases[field] = [witness(s) for s in sources]
    return {'status': 'SUPPORT', 'common_source_preparations': cases}


def r3(directory):
    results = []
    for a in (Q(1, 2), Q(1), Q(3, 2)):
        initial = State(a, a, a)
        prefix = 'r3-' + str(a).replace('/', '_')
        native, nt, _ = run_trace(prefix+'-native', initial, directory=directory)
        interrupted, it, _ = run_trace(prefix+'-interrupted', initial, directory=directory,
                                      power=lambda tick, s: Q(0))
        resumed, res, _ = run_trace(prefix+'-resumed', initial, directory=directory,
                                   power=lambda tick, s: Q(0) if tick < 64 else Q(2*s.q))
        installed, ins, _ = run_trace(prefix+'-installed', initial, directory=directory,
                                      power=lambda tick, s: Q(0) if tick < 64 else Q(2*s.q),
                                      install_at=native[64])
        require(not it['switches'] and all(s.q == 1 for s in interrupted), 'R3 passive contact')
        require(all(energy(t) < energy(s) for s, t in zip(interrupted, interrupted[1:])), 'R3 passive energy')
        require(installed[64:] == native[64:], 'R3 installed future equivalence')
        require(nt['installations'] == 0 and ins['installations'] == 1,
                'R3 production history distinction', 'APPARATUS-FAIL')
        restored_events = [event for event in res['switches'] if event[0] > 64]
        observed = len(nt['switches']) >= 2 and len(restored_events) >= 2
        results.append({'initial_temperature': str(a), 'status': 'SUPPORT' if observed else 'INDETERMINATE',
                        'post_resumption_pair': 'observed' if observed else 'censored-at-512',
                        'traces': [nt, it, res, ins]})
    return {'status': 'SUPPORT' if all(r['status'] == 'SUPPORT' for r in results) else 'INDETERMINATE',
            'preparations': results,
            'scope': 'regulatory upkeep and external support; not material renewal or full membership'}


def r4(directory, frozen, active):
    powers = [Q(2*s.q) for s in frozen[:-1]]
    replay, rep, _ = run_trace('r4-replay-baseline', State(), directory=directory,
                              power=lambda tick, s: powers[tick])
    native_open, no, _ = run_trace('r4-native-open', State(q=0), directory=directory)
    replay_open, ro, _ = run_trace('r4-replay-open', State(q=0), directory=directory,
                                  power=lambda tick, s: powers[tick])
    require(replay == frozen, 'R4 replay baseline')
    require((native_open[1].h, replay_open[1].h) == (Q(1), Q(3, 2)), 'R4 replay contact response')
    first = next(i for i, (a, b) in enumerate(zip(native_open, replay_open)) if a.b != b.b)
    require(first == 3, 'R4 replay sensor response')
    relocated_traces = []
    for name, erosion, expected in (('frozen', Q(0), frozen), ('active', EPS, active)):
        remote, trace, _ = run_trace('r4-relocated-'+name, State(), erosion, directory=directory, relocated=True)
        require(remote == expected, 'R4 relocated native response')
        require_supplier_label('preserved-with-return', True, ['q', 'b'])
        relocated_traces.append(trace)
    one = State()
    two = replace(one, b=Q(2))
    require(step(two).r-step(one).r == Q(1, 64), 'R4 sensor load dependence')
    spec = importlib.util.spec_from_file_location('relation_photodiode', MACHINES/'photodiode/src/check_photodiode.py')
    photodiode = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(photodiode)
    photo = photodiode.examine()
    require(photo['independent_supplier_matched_histories'] == 64 and not photo['detector_to_sensor_effect'],
            'R4 photodiode control', 'APPARATUS-FAIL')
    return {'status': 'SUPPORT', 'traces': [rep, no, ro, *relocated_traces],
            'fixed_replay': supplier_result(False, []), 'first_sensor_mismatch': first,
            'relocation': supplier_result(True, ['q', 'b']), 'receiver_reads': ['q', 'b'],
            'photodiode': supplier_result(True, []), 'photodiode_histories': 64,
            'thermal_supplier_independence': 'refuted-for-fixed-supplier-state-and-declared-response-family',
            'sensor_load_witness': [witness(one), witness(two)],
            'fixed_power_amplitude': {'value': 2, 'receiver_reads': [], 'role': 'declared-external-support'}}


def r5(directory):
    frozen, ft, _ = run_trace('r5-frozen', State(), directory=directory)
    active, at, _ = run_trace('r5-active', State(), EPS, directory=directory)
    observed, ot, count = run_trace('r5-observer-only', State(), directory=directory, observer=True)
    require(observed == frozen and count == 7, 'R5 inert record')
    require(sum(e[1] == 'open' for e in ft['switches']) == 7
            and sum(e[1] == 'open' for e in at['switches']) == 7, 'R5 opening counts')
    require(active[-1].w == Q(7, 64), 'R5 final wear')
    require(all(t.w-s.w == EPS*int(s.q > t.q) for s, t in zip(active, active[1:])), 'R5 wear production')
    first = next(i for i, (a, b) in enumerate(zip(frozen, active)) if a.q != b.q)
    require(first == 140, 'R5 effective history timing')
    probe = State(Q(2), Q(255, 128), Q(255, 128), 1, EPS)
    restored = replace(probe, w=Q(0))
    require((step(probe, EPS).q, step(restored, EPS).q) == (0, 1), 'R5 material intervention')
    material = Trace('r5-material-edit', probe, EPS, directory)
    try:
        material.install(restored)
        material.advance()
        mt = material.finish()
    finally:
        if material.file and not material.file.closed:
            material.file.close()
    return frozen, active, {'status': 'SUPPORT', 'traces': [ft, at, ot, mt],
                            'observer_openings': count, 'first_contact_difference': first,
                            'material_witness': [witness(probe, EPS), witness(restored, EPS)]}


def mv(matrix, values):
    return tuple(sum(a*b for a, b in zip(row, values)) for row in matrix)


def next_event(s, erosion=Q(0), horizon=512):
    """Independent fixed-mode affine event predictor, not a native simulator."""
    if s.q == 0 and (s.w > 1 or (s.w == 1 and min(s.h, s.r, s.b) > 0)):
        return {'status': 'excluded', 'proof': 'nonnegative-thermal-domain-and-positive-sensor-at-w=1'}
    y = (s.h, s.r, s.b)
    for k in range(1, horizon+1):
        y = tuple(a+b*s.q for a, b in zip(mv(A, y), U))
        z = y[2]+s.w
        if (s.q == 1 and z >= 2) or (s.q == 0 and z <= 1):
            return {'status': 'event', 'updates': k,
                    'state': State(*y, 1-s.q, s.w+erosion*s.q)}
    return {'status': 'censored', 'horizon': horizon}


def r6(directory, frozen, active):
    a, b = State(), State(h=Q(2))
    require(guard_coordinate(a) == guard_coordinate(b) and step(a).q == step(b).q,
            'R6 common projected source')
    require(guard_coordinate(step(b))-guard_coordinate(step(a)) == Q(1, 64), 'R6 projection collision')
    require(next_event(State(), horizon=1)['status'] == 'censored', 'R6 censoring control', 'APPARATUS-FAIL')
    event_maps = []
    for name, erosion, history in (('frozen', Q(0), frozen), ('active', EPS, active)):
        tick, s, events = 0, history[0], []
        while tick < 512:
            result = next_event(s, erosion, 512-tick)
            if result['status'] != 'event':
                require(result['status'] == 'censored', 'R6 premature exclusion')
                break
            tick += result['updates']
            s = result['state']
            require(s == history[tick], 'R6 event endpoint mismatch', 'APPARATUS-FAIL')
            events.append([tick, 'open' if s.q == 0 else 'close'])
        expected = [[i, 'open' if t.q == 0 else 'close'] for i, (p, t) in
                    enumerate(zip(history, history[1:]), 1) if p.q != t.q]
        require(events == expected, 'R6 composed event mismatch', 'APPARATUS-FAIL')
        event_maps.append({'mode': name, 'events': events, 'tail': result['status']})
    # Exact contraction and equilibria are proof checks, not empirical thresholds.
    row_sums = (Q(1),)*3
    for _ in range(3):
        row_sums = mv(A, row_sums)
    require(row_sums == (Q(8023, 8192), Q(119999, 131072), Q(8023, 8192))
            and max(row_sums) < 1, 'R6 contraction proof', 'APPARATUS-FAIL')
    equilibrium = (Q(6), Q(4), Q(4))
    require(tuple(a+b for a, b in zip(mv(A, equilibrium), U)) == equilibrium,
            'R6 closed equilibrium', 'APPARATUS-FAIL')
    trace = Trace('r6-wear-boundary', State(), EPS, directory)
    try:
        for tick in range(1, 6297):
            s = trace.advance()
            if s.w == 1:
                break
        require(tick == 6296 and s.w == 1 and s.q == 0 and min(s.h, s.r, s.b) > 0,
                'R6 long-run endpoint')
        require(sum(e[1] == 'open' for e in trace.events) == 64
                and sum(e[1] == 'close' for e in trace.events) == 63, 'R6 long-run event counts')
        exclusion = next_event(s, EPS)
        require(exclusion['status'] == 'excluded', 'R6 exclusion proof')
        long = trace.finish()
    finally:
        if trace.file and not trace.file.closed:
            trace.file.close()
    return {'status': 'SUPPORT', 'projection_witness': [witness(a), witness(b)],
            'event_maps': event_maps, 'traces': [long], 'stopping_update': tick,
            'openings': 64, 'closings': 63, 'next_event': exclusion,
            'A_cubed_row_sums': [str(v) for v in row_sums],
            'scope': 'loss of modeled cycling, not UEF cessation'}


def source_hashes():
    paths = [ENGINE, Path(__file__).resolve(), PACKAGE/'src/test_relation_evidence.py',
             PROTOCOL, MACHINES/'photodiode/src/check_photodiode.py']
    return {str(p.relative_to(MACHINES)): file_hash(p) for p in paths}


def execute(directory=None):
    sources = source_hashes()
    require(file_hash(ENGINE) == EXPECTED_ENGINE, 'Native source changed; review protocol', 'APPARATUS-FAIL')
    apparatus = qualify()
    print('PASS apparatus: exact oracles, intervention adapters and adverse controls', flush=True)
    results = {'R1': r1(directory), 'R2': r2(), 'R3': r3(directory)}
    frozen, active, results['R5'] = r5(directory)
    results['R4'] = r4(directory, frozen, active)
    print('Checked R1–R5: return, compatibility, upkeep, suppliers and inheritance', flush=True)
    results['R6'] = r6(directory, frozen, active)
    require(source_hashes() == sources, 'Sources changed during execution', 'APPARATUS-FAIL')
    return {'format': 'thermostat-relations/1', 'complete': True, 'sources': sources,
            'apparatus': apparatus, 'relations': dict(sorted(results.items())),
            'inference_limit': 'Bounded model relations only; full UEF qualification, physical transfer and subject continuity unassessed.'}


def trace_inventory(report):
    traces = []
    for relation in report['relations'].values():
        traces.extend(relation.get('traces', []))
        for prep in relation.get('preparations', []):
            traces.extend(prep.get('traces', []))
    return {trace['trace']: trace['sha256'] for trace in traces}


def verify(directory):
    report = json.loads((directory/'results.json').read_text())
    require(report.get('complete') is True and report.get('format') == 'thermostat-relations/1',
            'Incomplete or unknown evidence bundle', 'APPARATUS-FAIL')
    require(report['sources'] == source_hashes(), 'Source/protocol fingerprints differ', 'APPARATUS-FAIL')
    inventory = trace_inventory(report)
    require({p.name for p in directory.iterdir()} == set(inventory) | {'results.json', 'protocol.md'},
            'Missing or unexpected bundle files', 'APPARATUS-FAIL')
    require(file_hash(directory/'protocol.md') == file_hash(PROTOCOL), 'Saved protocol changed', 'APPARATUS-FAIL')
    for name, expected in inventory.items():
        require(Path(name).name == name and file_hash(directory/name) == expected,
                'Trace hash mismatch: '+name, 'APPARATUS-FAIL')
    actual = execute()
    require(actual == report, 'Replayed findings or trace hashes differ', 'APPARATUS-FAIL')
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--output-dir', type=Path)
    mode.add_argument('--verify', type=Path)
    args = parser.parse_args()
    created = None
    try:
        if args.verify:
            report = verify(args.verify)
        else:
            if args.output_dir:
                args.output_dir.mkdir(parents=True, exist_ok=False)
                created = args.output_dir
                (created/'protocol.md').write_bytes(PROTOCOL.read_bytes())
            report = execute(created)
            if created:
                require(file_hash(created/'protocol.md') == file_hash(PROTOCOL),
                        'Protocol changed during bundle creation', 'APPARATUS-FAIL')
                (created/'results.json').write_text(json.dumps(report, indent=2, sort_keys=True)+'\n')
        for name, relation in report['relations'].items():
            print(name + ': ' + relation['status'])
        print('PASS R6: exact event composition; 64 openings / 63 closings; stopping update 6296')
        print(report['inference_limit'])
        if args.verify:
            print('PASS read-only bundle verification and native replay')
        elif created:
            print('Evidence:', created/'results.json')
        return 0
    except (Failure, OSError, ValueError, KeyError, TypeError) as error:
        result = error.result if isinstance(error, Failure) else 'APPARATUS-FAIL'
        if created:
            (created/'failure.json').write_text(json.dumps({'complete': False, 'result': result,
                                                           'error': str(error)}, indent=2)+'\n')
        print(result + ': ' + str(error), file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
