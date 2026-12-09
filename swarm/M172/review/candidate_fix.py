#!/usr/bin/env python3
"""M172 referee: a candidate fix for the three residual gaps, applied to COPIES of the working-tree checkers.

(a) `divide` by a monomial: each variable must be a unit by polynomial (`self.units(nonzero)`, as `pivot`, `define`
    and `normalize` already use), not merely a key of `nonzero` (closes divide_key_probe).
(b) `define`: the variable must not occur in the statement, i.e. in the root equations, the root hypotheses or any
    `target` of the certificate (closes define_target_probe; also protects the amplitudes and rho of M155's
    first-exponent charts, which are in the root equations).
(c) `inverse_weights` (dilation, normalize): the weight rule w(i_h) = -wt(h) applies to an inverse symbol that occurs
    in an equation OR in a hypothesis polynomial (closes dilation_probe; X93's Lean checker requires it for all).

Usage: python candidate_fix.py OUTDIR  -> OUTDIR/check_M152.py, OUTDIR/check_M155.py (patched copies), and prints the
diff of each. Then run the copies on the certificates and the probes (run_candidate.py).
"""
import difflib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
A_OLD = '                        need(v in nonzero, f"[{label}] divide by {v}, which is not declared nonzero")\n'
A_NEW = ('                        need(v in self.units(nonzero), f"[{label}] divide by {v}, which is not declared '
         'nonzero (as a polynomial)")\n')
B_OLD = '                need(f"def:{x}" not in eqs, f"[{label}] define: def:{x} exists")\n'
B_NEW = B_OLD + ('                need(x not in self.statement_vars, f"[{label}] define: {x} occurs in the root '
                 'system or a target")\n')
C_OLD = '        self.run_steps(self.cert["steps"], eqs, nonzero, "root")\n'
C_NEW = ('        def targets(o):\n'
         '            if isinstance(o, dict):\n'
         '                return ([o["target"]] if isinstance(o.get("target"), str) else []) + '
         '[t for v in o.values() for t in targets(v)]\n'
         '            return [t for v in o for t in targets(v)] if isinstance(o, list) else []\n'
         '        sv = {v for t in targets(self.cert["steps"]) for v in re.findall(r"[A-Za-z_][A-Za-z_0-9]*", t)}\n'
         '        for f in list(eqs.values()) + [h for h, _ in nonzero.values()]:\n'
         '            sv |= {v for v, e in zip(self.vars, f.degrees()) if e > 0}\n'
         '        self.statement_vars = sv\n' + C_OLD)
D_OLD = '            if any(f.degrees()[j] > 0 for f in eqs.values()):\n'
D_NEW = '            if any(f.degrees()[j] > 0 for f in list(eqs.values()) + [g for g, _ in nonzero.values()]):\n'
for lane in ("M152", "M155"):
    src = (ROOT / f"swarm/{lane}/check.py").read_text()
    new = src
    for old, rep in ((A_OLD, A_NEW), (B_OLD, B_NEW), (C_OLD, C_NEW), (D_OLD, D_NEW)):
        assert new.count(old) == 1, (lane, old)
        new = new.replace(old, rep)
    if "\nimport re\n" not in new:
        new = new.replace("\nimport json\n", "\nimport json\nimport re\n", 1)
    assert "\nimport re\n" in new
    (out / f"check_{lane}.py").write_text(new)
    sys.stdout.writelines(difflib.unified_diff(src.splitlines(True), new.splitlines(True),
                                               f"swarm/{lane}/check.py", f"check_{lane}.py (candidate)"))
