# Last updated 2026-11-22 15:30 by X41 (Codex)
"""Independent e50 check of X41's saved normal Jacobian at symmetric points.

No qexp code is called. e50 independently builds Cartesian T,D and eliminates
c-jets with constant pivots; we compare cumulative row spaces after differentiation.
Rank is computed by a small independent modular Gaussian eliminator (not flint).

Usage: swarm/sw run X41 swarm/X41/independent_check.py [--L 10] [--p 65521]
         [--h 1 --g 6] [--point a2,a3,...] [--dump NAME]
With no --point: generic background (1,2,...) and, at (1,6), p=65521, the four
rational resonances from prior/runs/sig_L10_st10_s0_1_6_p65521_dec.txt (a7=0).
The default does not establish any statement away from these finite-field points.
"""
import argparse, gzip, hashlib, json, sys, time
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / 'swarm' / 'M50'))
from e50 import Exporter, eliminate_cjets


def modq(value, p):
    x = Fraction(str(value))
    return x.numerator % p * pow(x.denominator % p, -1, p) % p


def rank(A, p):
    """Independent ordinary Gaussian elimination; never mutates its argument."""
    B = [list(r) for r in A]
    if not B:
        return 0
    k = 0
    for j in range(len(B[0])):
        pivot = next((i for i in range(k, len(B)) if B[i][j] % p), None)
        if pivot is None:
            continue
        B[k], B[pivot] = B[pivot], B[k]
        inv = pow(B[k][j] % p, -1, p)
        B[k] = [(v * inv) % p for v in B[k]]
        for i in range(k + 1, len(B)):
            fac = B[i][j] % p
            if fac:
                B[i] = [(v - fac * u) % p for v, u in zip(B[i], B[k])]
        k += 1
        if k == len(B):
            break
    return k


def qrows_at(data, aval, h, g, p):
    names, cols = data['names'], data['cols']
    values = dict(aval, h0=modq(h, p), g0=modq(g, p))
    out = []
    for st, lab, row in data['rows']:
        vals = []
        for c in cols:
            val = 0
            for estr, coeff in row.get(c, {}).items():
                term = modq(coeff, p)
                for name, power in zip(names, map(int, estr.split(','))):
                    if power:
                        assert name in values, (name, lab)
                        term = term * pow(values[name], power, p) % p
                val = (val + term) % p
            vals.append(val)
        out.append((st, lab, vals))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--L', type=int, default=10)
    ap.add_argument('--p', type=int, default=65521)
    ap.add_argument('--h', default='1')
    ap.add_argument('--g', default='6')
    ap.add_argument('--point', action='append')
    ap.add_argument('--dump', default=None)
    args = ap.parse_args()
    p, L = args.p, args.L
    path = HERE / 'prior' / 'runs' / f'J_L{L}.json.gz'
    data = json.loads(gzip.decompress(path.read_bytes()))
    print('saved J sha256', hashlib.sha256(path.read_bytes()).hexdigest(), flush=True)
    print('e50 sha256', hashlib.sha256((ROOT/'swarm'/'M50'/'e50.py').read_bytes()).hexdigest(), flush=True)
    print('check script sha256', hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), flush=True)
    h, g = Fraction(args.h), Fraction(args.g)
    avars, cols = data['avars'], data['cols']
    if args.point:
        points = [(f'user{i}', [Fraction(x) for x in row.split(',')]) for i, row in enumerate(args.point)]
    else:
        points = [('generic', list(range(1, len(avars)+1)))]
        if p == 65521 and h == 1 and g == 6:
            points += [('resonance'+str(i+1), row) for i, row in enumerate([
                [-6735, -12553, 29840, 11604, -1345],
                [-21551, -10667, 8399, -2943, -2597],
                [-6181, 26043, -8677, 1739, -26764],
                [26337, -4605, -134, 3472, 17880]])]
    t0 = time.time()
    E = Exporter(L, line=((h, g, 0), (0, 0, 1)), p=p, verbose=False)
    raw = E.raw()
    print('e50 Cartesian raw built', round(time.time()-t0, 2), 'seconds', flush=True)
    mine, elimlog = eliminate_cjets(E, raw, verbose=False)
    print('independent c-jet pivots', elimlog, flush=True)
    print('e50 eliminated', round(time.time()-t0, 2), 'seconds', flush=True)
    n = L - 3
    for st in sorted(mine):
        for lab, f in mine[st]:
            rel = n * E.gen['t'] * f.derivative(E.ix[f's{n-1}v']) - E.const(2*h) * f.derivative(E.ix[f'a{n}v']) - E.gen['t'] * f.derivative(E.ix[f'ni{n}'])
            assert not rel, ('top-tail identity failed', st, lab)
    print('Exact polynomial top-tail flow identity VERIFIED over F_p', flush=True)
    normals = ['t' if n == 's0' else n for n in cols]
    normal_idx = {E.ix[n] for n in E.names if n == 't' or n.startswith('s') or n.startswith('nr') or n.startswith('ni')}
    # Extract the exact normal-linear terms before evaluating a. All normal
    # variables that the saved J omits must have identically zero columns.
    linear = []
    for st in sorted(mine):
        for lab, f in mine[st]:
            row = {n: {} for n in normals}
            constant = {}
            for mon, co in f.to_dict().items():
                nd = sum(mon[i] for i in normal_idx)
                if nd > 1:
                    continue
                if nd == 0:
                    constant[mon] = int(co)
                    continue
                idx = next(i for i in normal_idx if mon[i])
                n = E.names[idx]
                assert n in row, ('unexpected normal column', n, lab)
                row[n][mon] = int(co)
            assert not constant, ('nonzero symmetric background', st, lab)
            linear.append((st, lab, row))
    records = []
    for label, given in points:
        aval = {n: modq(given[i], p) if i < len(given) else 0 for i, n in enumerate(avars)}
        qrows = qrows_at(data, aval, h, g, p)
        erows = []
        for st, lab, polyrow in linear:
            vals = []
            for n in normals:
                value = 0
                for mon, co in polyrow[n].items():
                    term = co
                    for j, power in enumerate(mon):
                        if power and j not in normal_idx:
                            assert E.names[j] in aval, ('unexpected coefficient', E.names[j])
                            term = term * pow(aval[E.names[j]], power, p) % p
                    value = (value+term) % p
                vals.append(value)
            erows.append((st, lab, vals))
        print('POINT', label, 'p', p, 'h,g', str(h), str(g), 'a', list(aval.values()), flush=True)
        for st in range(5, L+1):
            Q = [r for w, lab, r in qrows if w <= st]
            M = [r for w, lab, r in erows if w <= st]
            ranks = (rank(Q, p), rank(M, p), rank(Q+M, p))
            assert len(set(ranks)) == 1, (label, st, 'row spaces DIFFER', ranks)
            print(' stage', st, 'ranks(qexp,e50,joint)', ranks, 'AGREE', flush=True)
        Q = [r for w, lab, r in qrows]
        M = [r for w, lab, r in erows]
        without_s0 = [[v for i, v in enumerate(r) if cols[i] != 's0'] for r in M]
        print(' final rank without s0', rank(without_s0, p), 'of', len(cols)-1, flush=True)
        if rank(M,p) == len(cols)-1 and rank(without_s0,p) == len(cols)-1:
            from flint import nmod_mat
            mat = nmod_mat(len(M),len(cols),[int(z) for row in M for z in row],p)
            ker, nullity = mat.nullspace()
            assert nullity == 1
            inv = pow(int(ker[cols.index('s0'),0]),-1,p)
            vd = {n:int(ker[j,0])*inv%p for j,n in enumerate(normals)}
            b=[]; deriv=[]
            for st in sorted(mine):
                for lab,f in mine[st]:
                    qq=0; da=[0]*len(avars)
                    for mon,co in f.to_dict().items():
                        nd=sum(mon[j] for j in normal_idx)
                        if nd not in (1,2):continue
                        term=int(co)
                        for j in normal_idx:
                            if mon[j]:term=term*pow(vd.get(E.names[j],0),mon[j],p)%p
                        if nd==2:
                            for nm in avars:
                                term=term*pow(aval[nm],mon[E.ix[nm]],p)%p
                            qq=(qq+term)%p
                        else:
                            for k,nm in enumerate(avars):
                                degree=mon[E.ix[nm]]
                                if not degree:continue
                                tval=term*degree%p
                                for other in avars:
                                    exponent=mon[E.ix[other]]-(other==nm)
                                    tval=tval*pow(aval[other],exponent,p)%p
                                da[k]=(da[k]+tval)%p
                    b.append(qq);deriv.append(da)
            augmented=[row+da for row,da in zip(M,deriv)]
            qaug=[row+[q] for row,q in zip(augmented,b)]
            ranks2=(rank(M,p),rank(augmented,p),rank(qaug,p))
            print(' independent quadratic ranks J,J+Da,J+Da+Q',ranks2,flush=True)
            assert ranks2 == (18,23,24), ('quadratic mismatch',label,ranks2)
        # A deliberately added unit s0 equation must be detected at a resonant
        # point: its kernel has v_s0 != 0. At generic points use stage 5.
        base = M if rank(M, p) < len(cols) and rank(without_s0, p) == len(cols)-1 else [r for w, lab, r in erows if w <= 5]
        fault = [int(c == 's0') for c in cols]
        assert rank(base+[fault], p) > rank(base, p), ('negative control insensitive', label)
        print(' negative control extra s0 equation REJECTED', flush=True)
        records.append({'label':label, 'a':aval, 'qrows':qrows, 'erows':erows})
    if args.dump:
        dest = HERE / 'runs' / args.dump
        assert dest.parent.resolve() == (HERE/'runs').resolve()
        dest.write_text(json.dumps({'p':p,'L':L,'h':str(h),'g':str(g),'cols':cols,'records':records}, indent=2,default=int)+'\n')
        print('dump sha256', hashlib.sha256(dest.read_bytes()).hexdigest(), flush=True)
    print('ALL CUMULATIVE ROW SPACES AGREE; seconds', round(time.time()-t0, 2), flush=True)

if __name__ == '__main__':
    main()
