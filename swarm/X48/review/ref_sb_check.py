# Last updated 2026-11-27 13:52 by the referee of X48 (Claude Opus 5.5)
"""Referee's check that the contracted msolve bases used by X48's finite-algebra checkers are standard bases.
Takes a Singular script written by i105_k0_algebra.py or i105_a1_algebra.py, replaces the asserted attribute
attrib(projected,"isSB",1) by a recomputation std(projected), prints the recomputed vdim and the reduction of the
old generators, then runs the rest of the lane's script unchanged on the recomputed basis.
Usage: swarm/sw run X48 ref_sb_check.py <script.sing> <out.sing>"""
import sys
from qslib import singular
src = "\n".join(l for l in open(sys.argv[1]).read().splitlines() if "QSLIB_END" not in l and l.strip() != "quit;")
old = 'attrib(projected,"isSB",1);'
assert src.count(old) == 1
new = ('ideal pj=projected; option(redSB); projected=std(pj);\n'
       'print("SB check: recomputed length"); print(vdim(projected));\n'
       'print("SB check: old generators not reducing to zero"); print(size(reduce(pj,projected)));\n'
       'print("SB check: recomputed generators not reducing to zero modulo the old"); '
       'attrib(pj,"isSB",1); print(size(reduce(projected,pj)));\n')
script = src.replace(old, new)
r = singular.run(script, timeout=900, script_path=sys.argv[2])
print(r.ok, r.reason)
print(r.output.strip())
if not r.ok:
    raise SystemExit(3)
