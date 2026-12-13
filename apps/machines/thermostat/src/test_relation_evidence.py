#!/usr/bin/env python3
"""Adverse checks for event exclusion, evidence integrity and provenance."""
import copy
from fractions import Fraction as Q
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import check_relations as r


class RelationEvidenceTests(unittest.TestCase):
    def test_exclusion_requires_proof_and_censoring_stays_distinct(self):
        self.assertEqual(r.next_event(r.State(), horizon=1)['status'], 'censored')
        self.assertEqual(r.next_event(r.State(q=0, w=Q(1)))['status'], 'excluded')
        # Zero sensor/thermal state at equality can close; positivity matters.
        zero = r.State(Q(0), Q(0), Q(0), 0, Q(1))
        event = r.next_event(zero, horizon=1)
        self.assertEqual(event['status'], 'event')
        self.assertEqual(event['state'], r.step(zero))
        self.assertEqual(r.next_event(r.replace(zero, w=Q(2)))['status'], 'excluded')

    def test_replay_relocation_and_independent_supplier_are_distinct(self):
        self.assertEqual(r.supplier_result(False, []), 'response-not-preserved')
        self.assertEqual(r.supplier_result(True, ['q', 'b']), 'preserved-with-return')
        self.assertEqual(r.supplier_result(True, []), 'independent-at-declared-cut')
        with self.assertRaises(r.Failure):
            r.require_supplier_label('independent-at-declared-cut', True, ['q'])
        with self.assertRaises(r.Failure):
            r.require_supplier_label('preserved-with-return', False, [])

    def fixture(self, root):
        trace = r.Trace('fixture', r.State(), Q(0), root)
        trace.advance()
        report = {'format': 'thermostat-relations/1', 'complete': True,
                  'sources': r.source_hashes(), 'relations': {'fixture': {'traces': [trace.finish()]}}}
        (root/'protocol.md').write_bytes(r.PROTOCOL.read_bytes())
        self.save(root, report)
        return report

    @staticmethod
    def save(root, report):
        (root/'results.json').write_text(json.dumps(report))

    def test_read_only_verification_and_corruption_rejection(self):
        # A small replay oracle isolates verifier integrity; the Make research
        # verification separately reruns all six actual relations, including R6.
        with tempfile.TemporaryDirectory(prefix='thermostat-evidence-') as temp:
            root = Path(temp)
            expected = self.fixture(root)
            original = {p.name: p.read_bytes() for p in root.iterdir()}
            with patch.object(r, 'execute', return_value=expected):
                self.assertEqual(r.verify(root), expected)
            self.assertEqual(original, {p.name: p.read_bytes() for p in root.iterdir()})
            with self.assertRaises(FileExistsError):
                r.Trace('fixture', r.State(), Q(0), root)

            trace_path = root/'fixture.jsonl'
            trace_path.write_bytes(original['fixture.jsonl'] + b'{}\n')
            with self.assertRaises(r.Failure):
                r.verify(root)
            # Rehashing forged primary evidence still cannot pass native replay.
            forged = copy.deepcopy(expected)
            forged['relations']['fixture']['traces'][0]['sha256'] = r.file_hash(trace_path)
            self.save(root, forged)
            with patch.object(r, 'execute', return_value=expected), self.assertRaises(r.Failure):
                r.verify(root)

            trace_path.write_bytes(original['fixture.jsonl'])
            self.save(root, expected)
            for field, value in (('complete', False), ('sources', {})):
                bad = copy.deepcopy(expected)
                bad[field] = value
                self.save(root, bad)
                with self.assertRaises(r.Failure):
                    r.verify(root)
            self.save(root, expected)
            (root/'protocol.md').write_text('changed protocol\n')
            with self.assertRaises(r.Failure):
                r.verify(root)

    def test_installed_endpoint_keeps_its_production_history(self):
        a = r.Trace('native', r.State(), Q(0))
        b = r.Trace('installed', r.State(), Q(0))
        a.advance()
        b.install(a.state)
        native, installed = a.finish(), b.finish()
        self.assertEqual(native['final_state_sha256'], installed['final_state_sha256'])
        self.assertNotEqual(native['sha256'], installed['sha256'])
        r.require_native_provenance(native)
        with self.assertRaises(r.Failure):
            r.require_native_provenance(installed)


if __name__ == '__main__':
    unittest.main()
