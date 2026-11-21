"""M62 side observation, in Singular (converter tosing.py, no flint): in qexp's symbolic exports the stage-6 row
D[1,1,0] and the stage-7 row D[0,3,0] are polynomial multiples of the stage-5 row D[0,0,1]?  Exact division in
Q[h0, g0, s0][jets] (Singular `division`, remainder printed), quotient printed.

usage: struct_rows.py <workdir> <qexp dump .json> [...]
"""
import sys, os, subprocess, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tosing as TS     # noqa: E402

wd = sys.argv[1]
for path in sys.argv[2:]:
    names, conds, D = TS.qexp_json(path)
    rows = {lab: TS.poly_text(d, names) for st, lab, d in conds}
    print('%s sha256 %s: %d conditions' % (path, TS.sha(path), len(conds)))
    want = [l for l in ('D[0,0,1]', 'D[1,1,0]', 'D[0,3,0]') if l in rows]
    if 'D[0,0,1]' not in rows:
        print('  no D[0,0,1]'); continue
    ids = set().union(*[TS.idents(rows[l]) for l in want]) | {'h0', 'g0', 's0'}
    jets = sorted(ids - {'h0', 'g0', 's0'})
    S = 'ring R = 0, (%s, h0, g0, s0), dp;\nshort = 0;\n' % ','.join(jets)
    S += 'poly D001 = %s;\n' % rows['D[0,0,1]']
    for l in want[1:]:
        S += 'poly F = %s;\nlist L = division(F, D001);\n' % rows[l]
        S += '"ROW %s remainder_zero " + string(L[2][1] == 0) + " quotient " + string(L[1][1,1]);\n' % l
        S += 'kill F; kill L;\n'
    S += '"DONE";\nquit;\n'
    sf = os.path.join(wd, 'struct_%s.sing' % os.path.basename(path).replace('.json', ''))
    open(sf, 'w').write(S)
    out = subprocess.run(['Singular', '-q', '--no-warn', '--no-rc', sf], stdout=subprocess.PIPE, stderr=subprocess.STDOUT).stdout.decode()
    errs = [l for l in out.splitlines() if '? ' in l]
    for l in out.splitlines():
        if l.startswith('ROW'):
            print('  ' + l)
    print('  errors: %d, DONE: %s' % (len(errs), 'DONE' in out.splitlines()))
