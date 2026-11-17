"""EXACT over Q on a slice of (AX0): X29's exporter over Q (prime 0) at the second jet (0, h, 1, h, 2s - h) with g_1 fixed,
stage L.  Singular computes T = lift(I, J) with J = (1) if s != 0 (part (i)) and J = (alpha_y, alpha_z, [x] varsigma,
d_x^3 u_y, d_x^3 u_z) if s = 0 (part (ii)); 'verify' checks  sum_i T[i,j] E_i == J_j  with python-flint (fmpq_mpoly),
independently of Singular.
Usage:  swarm/sw run M34 swarm/M34/ax0_cert.py export 9 <h> <s> <g1> swarm/M34/runs/cert_X
        taskset -c 10-12 timeout 900 Singular -q swarm/M34/runs/cert_X.sing > swarm/M34/runs/cert_X.out
        swarm/sw run M34 swarm/M34/ax0_cert.py verify 9 <h> <s> <g1> swarm/M34/runs/cert_X
"""
import sys, json, re
sys.set_int_max_str_digits(0)
from fractions import Fraction
sys.path.insert(0, 'swarm/X29'); sys.path.insert(0, 'swarm/X13'); sys.path.insert(0, 'swarm/M22')
from inv_model import InvariantModel                    # noqa: E402
from model import constant_eliminate                    # noqa: E402
from line_model import line_condition, u2_coords, ucol  # noqa: E402
from wline_model import dyG_series                      # noqa: E402
from slice_cert import qstr                             # noqa: E402


def model(L, h, s, g1):
    pars = ['0', str(h), '1', str(h), str(2 * s - h)]
    Mo = InvariantModel(L, pars, prime=0)
    C = Mo.ctx; S = Mo.S
    slots = [j for j in range(S.nunk) if S.collev[j] <= 3 and not Mo.cm[j]]
    stash = {}
    def put(name, f):
        j = slots.pop(); Mo.X[j] = f; stash[name] = j
    for lev in range(3, L + 1):
        last = (lev == L and lev >= 4)
        Mo.step(lev, last)
        if last:
            break
        new = []
        if lev == 3:
            assert not dyG_series(Mo, 0)[0]
            u2 = u2_coords(Mo)
            put('ay', u2['ux_110']); put('az', u2['ux_101']); put('s1', line_condition(Mo, 3))
        if lev == 4:
            put('uy3', Mo.X[ucol(Mo, 4, 1, (3, 0, 0))]); put('uz3', Mo.X[ucol(Mo, 4, 2, (3, 0, 0))])
            new.append(dyG_series(Mo, 1)[1] - C.constant(Mo.scalar(g1)))
        if new:
            Mo.eqs.extend(new)
            Mo.eqs, Mo.X, _ = constant_eliminate(Mo.eqs, Mo.X, C, [], Mo.invert, Mo.pairs)
    T = {k: Mo.X[j] for k, j in stash.items()}
    return Mo, [e for e in Mo.eqs if e], T


def main():
    mode, L = sys.argv[1], int(sys.argv[2])
    h, s, g1 = Fraction(sys.argv[3]), Fraction(sys.argv[4]), Fraction(sys.argv[5])
    stem = sys.argv[6]
    Mo, eqs, T = model(L, h, s, g1)
    C = Mo.ctx; names = list(Mo.names)
    if s != 0:
        tg = [C.constant(1)]; tnames = ['1']
    else:
        tnames = [k for k in ('ay', 'az', 's1', 'uy3', 'uz3') if T[k]]
        tg = [T[k] for k in tnames]
    active = sorted(set(j for e in eqs + tg for j, d in enumerate(e.degrees()) if d > 0))
    vs = [names[j] for j in active] or ['dummy']
    if mode == 'export':
        txt = ('ring r=0,(%s),dp;\nideal I=%s;\nideal J=%s;\nmatrix T=lift(I,J);\n'
               'print("NROWS");nrows(T);print("NCOLS");ncols(T);\nint i;int j;\n'
               'for(j=1;j<=ncols(T);j++){for(i=1;i<=nrows(T);i++){print("ENTRY");i;j;print(string(T[i,j]));}}\nquit;\n'
               % (','.join(vs), ',\n'.join(qstr(e, names) for e in eqs), ','.join(qstr(g, names) for g in tg)))
        open(stem + '.sing', 'w').write(txt)
        print('written', stem + '.sing', 'variables', vs, 'equations', len(eqs), 'targets', tnames)
        return
    from flint import fmpq
    import os
    if os.path.exists(stem + '.idx'):          # a subset of the generators (cert_subset.py)
        idx = [int(x) for x in open(stem + '.idx').read().split()]
        eqs = [eqs[i] for i in idx]
        print('using the generators', idx)
    out = open(stem + '.out').read().split('\n')
    Tm = {}
    k = 0
    while k < len(out):
        if out[k].strip() == 'ENTRY':
            Tm[(int(out[k + 1]), int(out[k + 2]))] = out[k + 3].strip(); k += 4
        else:
            k += 1
    env = {n: C.gen(names.index(n)) for n in vs if n != 'dummy'}
    def parse(sx):
        if sx in ('0', ''):
            return C.constant(0)
        s2 = re.sub(r'(?<![\w.])(\d+)/(\d+)', r'Q(\1,\2)', sx)
        s2 = re.sub(r'(?<![\w.,(^])(\d+)(?![\d,)])', r'Q(\1,1)', s2)
        return eval(s2.replace('^', '**'), {'Q': lambda a, b: C.constant(fmpq(a, b)), **env})
    ok = True
    for j, g in enumerate(tg, start=1):
        acc = C.constant(0); nz = 0; size = 0
        for i, e in enumerate(eqs, start=1):
            cc = Tm.get((i, j), '0')
            if cc not in ('0', ''):
                acc += parse(cc) * e; nz += 1; size += len(cc)
        good = (acc - g) == 0
        ok &= bool(good)
        print('target %-4s: %d generators used, multipliers %d characters, identity over Q: %s' % (tnames[j - 1], nz, size, bool(good)))
    print('(h, s, g1) = (%s, %s, %s), stage %d: CERTIFICATE %s' % (h, s, g1, L, 'PASSED' if ok else 'FAILED'))


if __name__ == '__main__':
    main()
