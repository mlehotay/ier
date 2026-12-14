#!/usr/bin/env python3
"""Compare Lean thermostat endpoints with the unchanged Python v3 engine.

The generated Lean equalities are kernel-checked with `decide`. This is bounded
translation evidence, not an all-state equivalence proof or UEF attribution.
Run through `make check-thermostat-parity` so the import artifact is available.
"""

import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import os
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile


SOURCE_SHA256 = "243787217382b262811cac848fb8cb9c1b9949bcdcd45b71294333b924a84bb4"


def rat(value):
    value = Q(value)
    return f"({value.numerator} / {value.denominator})"


def state(value):
    return "⟨" + ", ".join([
        rat(value.h), rat(value.r), rat(value.b),
        "true" if value.q else "false", rat(value.w),
    ]) + "⟩"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lean", default="lean")
    args = parser.parse_args()
    source = Path(__file__).resolve().parents[1] / "machines/thermostat/src/thermostat_regulator_v3.py"
    actual = hashlib.sha256(source.read_bytes()).hexdigest()
    if actual != SOURCE_SHA256:
        raise SystemExit(f"Thermostat source changed: expected {SOURCE_SHA256}, got {actual}; review translation before updating the pin.")
    spec = importlib.util.spec_from_file_location("thermostat_parity_engine", source)
    engine = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = engine
    # Importing the Python engine should not write caches into the public export.
    sys.dont_write_bytecode = True
    spec.loader.exec_module(engine)
    S = engine.State
    probes = [S(), S(Q(4), Q(1), Q(2)), S(Q(0), Q(2), Q(1)),
              S(Q(1), Q(0), Q(2)), S(Q(0), Q(0), Q(0), 0, Q(2))]
    probes += [S(z, z, z, q, w) for q in (0, 1)
               for w in (Q(0), Q(1, 2), Q(1), Q(2))
               for z in (Q(0), Q(1, 2), Q(1), Q(3, 2), Q(2))]
    # Additional ordering and effective-history preparations, outside that grid.
    controls = [S(Q(1), Q(3), Q(7, 4)),
                S(Q(2), Q(127, 64), Q(127, 64)),
                S(Q(2), Q(255, 128), Q(255, 128)),
                S(Q(2), Q(255, 128), Q(255, 128), 1, Q(1, 64))]
    checks = []
    for erosion in (Q(0), Q(1, 64)):
        for before in probes + controls:
            after = engine.step(before, erosion)
            checks.append(f"example : step {rat(erosion)} {state(before)} = {state(after)} := by decide")
    for before in (S(), S(q=0)):
        after = before
        for count in range(1, 4):
            after = engine.step(after)
            checks.append(f"example : run 0 {count} {state(before)} = {state(after)} := by decide")
    text = ("import thermostat\nset_option warningAsError true\n"
            "set_option maxRecDepth 8192\nset_option maxHeartbeats 8000000\n"
            "open IER.Thermostat\n" + "\n".join(checks) + "\n")
    with tempfile.TemporaryDirectory(prefix="thermostat-lean-parity-") as directory:
        proof = Path(directory) / "Parity.lean"
        proof.write_text(text, encoding="utf-8")
        subprocess.run([*shlex.split(args.lean), str(proof)], check=True, env=os.environ)
    print(f"PASS: {len(checks)} Python/Lean endpoint comparisons (90 oracle probes, 8 ordering/wear controls, 6 short trajectories).")
    print(f"Python source SHA-256: {actual}")


if __name__ == "__main__":
    main()
