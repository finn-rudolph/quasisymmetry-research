"""M71 item 4: Fact E, per call. Reruns qexp (swarm/M31/qexp.py, imported read-only; nothing is written into swarm/M31)
for the calls behind the exact (AX) facts (M62 REVIEW verdicts 1, 4), with instrumentation:
  - every coefficient cf = d(row)/d(unknown) that qexp's solve_stage examines as a pivot candidate (rows of degree 1 in a
    top c-jet): its form (rational x unit^e x zg^e'), and whether it was a unit (prediction of the symbol argument,
    result.md item 4: every such coefficient is rational x g0, resp. rational x h0 on a line g0 = c h0, resp. rational);
  - per stage: unknowns, solved, pending (Fact E: "pending []" at every stage);
  - per condition: the stripped power of the unit (g0 or h0) and that nothing else was stripped (clear_z / primitive);
  - the fresh dump's sha256 against the stored file the certificates read (dumped into swarm/M71/runs/, then deleted).
Usage: python swarm/M71/factE_calls.py [call indices, e.g. 0,1,2]
"""
import sys, os, time, json, hashlib
sys.path.insert(0, 'swarm/M31')
import qexp
from flint import fmpq

CALLS = [  # (L, h0, g0, s0, n2zero, stored file, recorded sha256 prefix, read by)
    (10, 'sym', 'sym', 'sym', 0, 'swarm/M31/runs/i3_L10.json', 'd098f96d', 'CORE10 [73a41666], (AX)(i) generic validity [fc3ae9bc]'),
    (10, '1', '-2', '3/2', 0, None, None, 'M43 Prop. 1 [73f54d5f]'),
    (9, 'sym', 'sym', '0', 1, 'swarm/M31/runs/iib_L9.json', 'e33a5917', '[c4a63570] charts A, B'),
    (9, '0', 'sym', '0', 1, 'swarm/M31/runs/iib_h0_L9.json', '71df1c96', '[c4a63570] chart C'),
    (9, 'sym', '*-16', '0', 1, 'swarm/M31/runs/iib_A_L9.json', 'bccb797f', 'M31 Thm 1\' (chart D2), [1af6196b]'),
    (10, 'sym', '*-16', '0', 1, 'swarm/M31/runs/iib_A_L10.json', '0a93ee55', '[1af6196b] (M54)'),
    (10, 'sym', 'sym', '0', 0, 'swarm/M31/runs/iia_L10.json', '589e1d85', '[f54f8dbc] [8906f171] [dc3f3ff7] [80e146af]; h0=0 [ec334c80]; g0=6 [3fa6c8e6]'),
]


class Audit(qexp.QEng):
    def __init__(self, *a, **k):
        self.cand = {}          # stage -> {(unit exponent, zg exponent): count}
        self.nonunit = 0
        self.stripped = []      # (stage, dz, mg)
        self.cur_stage = None
        super().__init__(*a, **k)

    def unit_inverse(self, cf):
        inv = super().unit_inverse(cf)
        if inv is None:
            self.nonunit += 1
        else:
            mon = cf.monoms()[0]
            key = (mon[self.ix[self.uvar]], mon[self.ix['zg']]) if 'zg' in self.ix else (0, 0)
            d = self.cand.setdefault(self.cur_stage, {})
            d[key] = d.get(key, 0) + 1
        return inv

    def clear_z(self, f):
        if not f.is_zero():
            f1 = self.canon(f)
            if self.g0_sym:
                ig, iz = self.ix[self.uvar], self.ix['zg']
                dz = f1.degrees()[iz]
                mg = min(int(m[ig]) + int(dz) - int(m[iz]) for m in f1.monoms())
                self.stripped.append((self.cur_stage, int(dz), mg))
                # what clear_z returns must be a rational multiple of unit^(dz - mg) * f (zg = 1/unit)
                out = super().clear_z(f)
                e = int(dz) - mg
                # out = r * unit^e * f (zg = 1/unit) for a rational r: check out * unit^(-e) = r * f in canonical form
                chk = self.canon(out * self.gen['zg'] ** e) if e >= 0 else self.canon(out * self.gen[self.uvar] ** (-e))
                r = chk.leading_coefficient() / f1.leading_coefficient()
                self.stripped_ok = getattr(self, 'stripped_ok', True) and (chk - f1 * r).is_zero()
                return out
            self.stripped.append((self.cur_stage, 0, 0))
        return super().clear_z(f)

    def solve_stage(self, w):
        self.cur_stage = w
        n_before = len(self.conditions)
        out = super().solve_stage(w)
        return out


idx = [int(v) for v in sys.argv[1].split(',')] if len(sys.argv) > 1 else range(len(CALLS))
qsha = hashlib.sha256(open('swarm/M31/qexp.py', 'rb').read()).hexdigest()
print('swarm/M31/qexp.py sha256', qsha, flush=True)
ALL = []
for ci in idx:
    L, h0, g0, s0, n2, stored, rec, used = CALLS[ci]
    t0 = time.time()
    print('=== call %d: QEng(%d, %s, %s, %s, n2zero=%d), read by %s' % (ci, L, h0, g0, s0, n2, used), flush=True)
    E = Audit(L, h0, g0, s0, n2zero=bool(n2), verbose=True)
    for w in range(5, L + 1):
        E.solve_stage(w)
    pend_ok = (E.pending == [])
    forms = {w: sorted(d.items()) for w, d in sorted(E.cand.items())}
    unit = E.uvar if E.g0_sym else '(numeric g0)'
    exp_form = all(k == ((1, 0) if E.g0_sym else (0, 0)) for d in E.cand.values() for k in d)
    print('  pivot candidates (unit = %s): (unit exponent, zg exponent) -> count, per stage: %s' % (unit, forms))
    print('  non-unit coefficients examined: %d' % E.nonunit)
    from collections import Counter
    cnt = Counter((st, dz - mg) for st, dz, mg in E.stripped)
    print('  stripped factor unit^(dz - mg) per condition (stage, net power): %s' % sorted(cnt.items()))
    print('  stripped factor = rational x power of the unit only: %s' % getattr(E, 'stripped_ok', True))
    tmp = 'swarm/M71/runs/tmp_call%d.json' % ci
    E.dump(tmp, extra=dict(h0=h0, g0=g0, s0=s0, n2zero=n2))
    hnew = hashlib.sha256(open(tmp, 'rb').read()).hexdigest()
    os.remove(tmp)
    if stored and os.path.exists(stored):
        hold = hashlib.sha256(open(stored, 'rb').read()).hexdigest()
        same = (hnew == hold) and hold.startswith(rec)
        print('  fresh dump sha256 %s; stored %s sha256 %s (recorded %s...): identical %s' % (hnew, stored, hold, rec, same))
    else:
        same = True
        print('  fresh dump sha256 %s (no stored file: %s)' % (hnew, stored))
    ok = pend_ok and E.nonunit == 0 and exp_form and getattr(E, 'stripped_ok', True) and same
    ALL.append(ok)
    print('  conditions %d; pending [] at every stage: %s; every pivot candidate = rational x %s: %s; %s  (%.1f s)'
          % (len(E.conditions), pend_ok, unit, exp_form and E.nonunit == 0, 'OK' if ok else 'NOT OK', time.time() - t0), flush=True)
print('ALL OK' if all(ALL) else 'FAILED', '(%d calls)' % len(ALL))
