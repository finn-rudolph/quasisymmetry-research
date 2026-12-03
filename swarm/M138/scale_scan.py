"""M138: on a line through the origin (core pickle with the single parameter t), substitute unknown_i -> t^a_i
unknown_i, divide every generator by the largest power of t dividing it (valid on t != 0), and compute the
elimination ideal J' of the kappa-homogenised result by msolve (elim.py's construction, Kummer weights).  Prints the
pure degree and the image multiplicity (least t-power in J'^sat) for each scaling a.
usage: scale_scan.py CORE.pkl OUTDIR A1,A2,..:A1,..  [--timeout 120]"""
import sys, pickle, argparse, re, json, subprocess, os
from pathlib import Path
ap = argparse.ArgumentParser(); ap.add_argument('core'); ap.add_argument('outdir'); ap.add_argument('scalings')
ap.add_argument('--timeout', type=float, default=120); ap.add_argument('--w', default='s1v=3,nr2=2,nr3=4,ni2=3,ni3=5')
a = ap.parse_args()
C = pickle.load(open(a.core, 'rb')); P = C['p']; names = C['names']; params = C['params']
assert params == ['t']
it = names.index('t'); unk = [x for x in names if x != 't']
out = Path(a.outdir); out.mkdir(parents=True, exist_ok=True)
for sc in a.scalings.split(':'):
    A = [int(x) for x in sc.split(',')]
    assert len(A) == len(unk)
    sh = {names.index(x): A[i] for i, x in enumerate(unk)}
    polys, es = [], []
    for poly in C['polys']:
        d = {}
        for e, c in poly.items():
            if c % P == 0: continue
            e2 = list(e); e2[it] += sum(e[j] * s for j, s in sh.items())
            d[tuple(e2)] = c % P
        e0 = min(e[it] for e in d)
        es.append(e0)
        polys.append({tuple(x - (e0 if i == it else 0) for i, x in enumerate(e)): c for e, c in d.items()})
    D = dict(C); D['polys'] = polys
    pk = out / ('scaled_%s.pkl' % sc.replace(',', ''))
    pickle.dump(D, open(pk, 'wb'))
    r = subprocess.run([sys.executable, str(Path(__file__).parent / 'elim.py'), str(pk), str(out), '--threads', '4',
                        '--timeout', str(a.timeout), '--maxgb', '1.8', '--w', a.w], capture_output=True, text=True)
    o = r.stdout
    pd = re.search(r'PURE DEGREE (\d+)', o)
    sm = re.search(r'BASIS \(g2.*?; ([\d.]+ s); peak ([\d.]+ GB)', o)
    mult = None
    js = out / (pk.stem + '_e5_drl0.json')
    if pd and js.exists():
        B = json.load(open(js))['basis']
        # image multiplicity: least t-exponent over basis elements that are monomials t^a k^b
        ms = []
        for g in B:
            if '+' not in g.strip().lstrip('-').replace('- ', '+') and g.count('*') <= 2:
                m = re.search(r't\^(\d+)', g); ms.append(int(m.group(1)) if m else (1 if re.search(r'\bt\b', g) else 0))
        mult = min(ms) if ms else None
    print('a=%s  divided e sum %d  PURE DEGREE %s  monomial min t-power %s  (%s)' % (sc, sum(es), pd.group(1) if pd else 'none', mult,
          sm.group(1) + ', ' + sm.group(2) if sm else o.strip().splitlines()[-1][:120]), flush=True)
    pk.unlink()
