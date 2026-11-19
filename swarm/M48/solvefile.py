"""M48: lint an msolve input file written by other code, solve it with msolve (qslib.run_msolve) and/or Singular std
(text converted by ms2sing.py, solver independent of qslib's runner/parser: K40).  Prints one JSON line.
usage: swarm/sw run M48 swarm/M48/solvefile.py <file.ms> [msolve|singular|both] [timeout]
Last updated 2026-11-19 05:15 by M48 (Claude Opus 5.5)"""
import json, os, subprocess, sys, time
sys.path.insert(0, 'swarm/M48')
from qslib import msolve
src = sys.argv[1]; how = sys.argv[2] if len(sys.argv) > 2 else 'both'; tmo = float(sys.argv[3]) if len(sys.argv) > 3 else 900
res = dict(file=src)
r = subprocess.run([sys.executable, '-m', 'qslib.msolve', 'lint', src], capture_output=True, text=True)
res['lint'] = (r.stdout.strip().splitlines() or [''])[-1][:200]
if how in ('msolve', 'both'):
    run = msolve.run_msolve(src, timeout=tmo, mode='g2', threads=2)
    a = run.answer
    res['msolve'] = ('NO ANSWER ' + str(a.reason)) if not a.ok else ('unit' if a.is_unit else 'basis vdim %s' % a.vdim())
    res['msolve_s'] = round(run.seconds, 1)
    if os.path.exists(src + '.out') and a.ok and not a.is_unit:
        res['basis_head'] = [str(b)[:80] for b in a.basis[:12]]
if how in ('singular', 'both'):
    sing = src[:-3] + '.sing'
    subprocess.run([sys.executable, 'swarm/M48/ms2sing.py', src, sing, 'std'], check=True)
    txt = open(sing).read().replace('print(G);\n', 'print("VDIM"); print(vdim(G));\nprint("LEAD"); print(lead(G));\n')
    open(sing, 'w').write(txt)
    t1 = time.time()
    r = subprocess.run(['timeout', str(int(tmo)), 'Singular', '-q'], stdin=open(sing), capture_output=True, text=True)
    out = r.stdout.replace(' ', '')
    res['singular'] = 'unit' if 'SIZE\n1\nVDIM\n0\nLEAD\n1\n' in out else out[-300:]
    res['singular_s'] = round(time.time() - t1, 1)
    os.remove(sing)
print('SOLVE', json.dumps(res), flush=True)
