# Last updated 2026-11-23 18:20 by the prior-art checker of M83 (Claude Opus 5.5)
"""M83 prior-art test: where do the escaping sheets of the (ii-a) stage-9 cover go?
Samples the 338-sheeted cover V9 (M52's chart N, ratio form, inverse row zt*nr2*guards - 1; the line system written by
swarm/M72/prior/chart72.py --chart N --ratio 1 --stage 9 --json) at random points t of a line mod p. At each point with
vdim 338: reduced DRL Groebner basis by msolve, normal forms in Singular, multiplication matrices of a2v, a3v, s1v, nr2,
nr3, zt and of a4v (core row c2: a4v = -B2/A2, A2 a guard monomial after the ratio substitution; its matrix from the
normal form of B2 through the staircase), then the first K coefficients of the characteristic polynomials of a set of
functions on V9 (python-flint). Ratio coordinates: s1v, nr3 of the chart; raw: s1v_raw = nr2*s1v, nr3_raw = nr2*nr3.
M83_MODE=low: instead, the LOW K coefficients (constant term upward, normalised by nothing) of the characteristic
polynomials of nr2, lam = 7 s1v_raw + 13 nr3_raw + 11 nr2, lam2 = 23 s1v_raw + 5 nr3_raw + 29 nr2, s1v_raw, nr3_raw and
mu = nr2 * a4v (zeros of these functions: sheets with nr2 -> 0, tending to L, ...).
usage: dest_sample.py SYS.json P a,b,c,d OUT.npz NPTS SEED NPROC K"""
import sys, os, json, subprocess, time, random, re
from multiprocessing import Pool
import numpy as np
from flint import nmod_mpoly_ctx, Ordering, nmod_mat
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
SYS, P, LINE, OUT, NPTS, SEED, NPROC, K = sys.argv[1], int(sys.argv[2]), [int(x) for x in sys.argv[3].split(',')], \
    sys.argv[4], int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]), int(sys.argv[8])
SCR = os.environ.get('M83_SCR', '/tmp')
N = 338
S = json.load(open(SYS)); names = S['vars']
assert names == ['a2v', 'a3v', 's1v', 'nr2', 'nr3', 'zt'], names
d = json.load(open(os.path.join(ROOT, 'swarm/M52/work/core_iia_L10_nr2_top_allow.json')))
cn = d['names']; ci = {n: i for i, n in enumerate(cn)}
ctx = nmod_mpoly_ctx.get(cn, P, Ordering.degrevlex); g = ctx.gens(); G = dict(zip(cn, g))
def conv(terms):
    dd = {}
    for m, c in terms:
        num, _, den = c.partition('/')
        dd[tuple(m)] = int(num) * pow(int(den) if den else 1, -1, P) % P
    return ctx.from_dict(dd)
img = list(g); img[ci['h0']] = LINE[0] + LINE[1] * G['h0']; img[ci['g0']] = LINE[2] + LINE[3] * G['h0']
img[ci['s1v']] = G['nr2'] * G['s1v']; img[ci['nr3']] = G['nr2'] * G['nr3']
c2 = conv(d['stage9']['polys'][2]).compose(*img)
while True:
    q, r = divmod(c2, G['nr2'])
    if not r.is_zero(): break
    c2 = q
A2 = c2.derivative(ci['a4v']); B2 = c2 - A2 * G['a4v']
assert B2.degrees()[ci['a4v']] == 0
assert all(e == 0 for n, e in zip(cn, A2.degrees()) if n != 'h0'), 'a4v pivot not a function of t only'
del d
jv = ['a2v', 'a3v', 's1v', 'nr2', 'nr3']
B2t = []
for e, c in zip(B2.monoms(), B2.coeffs()):
    assert all(e[ci[n]] == 0 for n in cn if n not in jv + ['h0'])
    B2t.append((int(e[ci['h0']]), [int(e[ci[n]]) for n in jv] + [0], int(c)))
A2t = [(int(e[ci['h0']]), int(c)) for e, c in zip(A2.monoms(), A2.coeffs())]
polys = [[(k, e, int(c)) for k, e, c in p_['terms']] for p_ in S['polys']]
inv = [p_ for p_ in S['polys'] if p_['label'] == 'inv'][0]
Gt = {}
for k, e, c in inv['terms']:
    if e[names.index('zt')] == 1:
        assert e[names.index('nr2')] == 1
        Gt[k] = (Gt.get(k, 0) + int(c)) % P

def ev(pairs, t0):
    return sum(c * pow(t0, k, P) for k, c in pairs) % P

def poly_str(terms, t0, sep='+'):
    dd = {}
    for k, e, c in terms:
        v = c % P * pow(t0, k, P) % P
        dd[tuple(e)] = (dd.get(tuple(e), 0) + v) % P
    s = ['%d%s' % (v, ''.join('*%s^%d' % (n, a) for n, a in zip(names, e) if a)) for e, v in dd.items() if v]
    return sep.join(s) if s else '0'

LOW = os.environ.get('M83_MODE') == 'low'
EL = ['nr2', 'lam', 'lam2', 's1raw', 'n3raw', 'mu'] if LOW else \
    ['ratio', 'ratio2', 'raw', 'raw2', 'raw0', 'invnr2', 's1r', 'nr3r', 'a2v', 'a3v', 'nr2', 'a4', 'invlam', 'invlam2']

def one_point(arg):
    t0, core = arg
    tag = os.path.join(SCR, 'pt_%d_%d' % (SEED, t0))
    open(tag + '.ms', 'w').write(','.join(names) + '\n%d\n' % P + ',\n'.join(poly_str(pp, t0) for pp in polys) + '\n')
    # msolve reserves more than 3 GB of virtual memory: cap its real memory at 3 GB by a cgroup instead of ulimit -v
    subprocess.run('systemd-run --user --scope -q -p MemoryMax=3G -p MemorySwapMax=0 taskset -c %d msolve -g 2 -t 1 -f %s.ms -o %s.gb'
                   % (core, tag, tag), shell=True, capture_output=True)
    gb = open(tag + '.gb').read()
    body = gb[gb.index('[') + 1: gb.rindex(']')]
    sing = ('ring r = %d, (%s), dp;\nideal G = %s;\nattrib(G, "isSB", 1);\nint v = vdim(G);\nprint("VDIM " + string(v));\n'
            'if (v == %d) {\n ideal B = kbase(G);\n int i; for (i = 1; i <= size(B); i++) { print("B " + string(leadexp(B[i]))); }\n'
            ' poly a4 = reduce(%s, G);\n matrix Ma = coeffs(ideal(a4), B); print("A4"); print(string(Ma));\n'
            ' list fs = a2v, a3v, s1v, nr2, nr3, zt;\n'
            ' for (i = 1; i <= 6; i++) { matrix M = coeffs(reduce(fs[i]*B, G), B); print("M " + string(i)); print(string(M)); kill M; }\n}\nquit;\n'
            % (P, ','.join(names), body, N, poly_str(B2t, t0)))
    open(tag + '.sing', 'w').write(sing)
    r = subprocess.run('ulimit -v 3000000; exec taskset -c %d Singular -q < %s.sing' % (core, tag), shell=True,
                       capture_output=True, text=True)
    for ext in ('.ms', '.gb', '.sing'):
        os.remove(tag + ext)
    lines = [l for l in r.stdout.split('\n') if not l.startswith('//')]
    v = int([l for l in lines if l.startswith('VDIM')][0].split()[1])
    if v != N:
        return t0, v, None
    Bexp = [tuple(int(x) for x in l[2:].split(',')) for l in lines if l.startswith('B ')]
    assert len(Bexp) == N
    def vec(s):
        return [int(x) % P for x in s.replace('\n', '').split(',')]
    ia = lines.index('A4'); a4vec = vec(lines[ia + 1])
    Ms = []
    for k in range(6):
        ik = lines.index('M %d' % (k + 1)); Ms.append(nmod_mat(N, N, vec(lines[ik + 1]), P))
    a2, a3, s1, n2, n3, zt = Ms
    # matrix of multiplication by the function B2 (normal form vector a4vec): column i = M_{b_i} a4vec, along the staircase
    pos = {b: i for i, b in enumerate(Bexp)}
    cols = [None] * N
    vv = nmod_mat(N, 1, a4vec, P)
    order = sorted(range(N), key=lambda i: sum(Bexp[i]))
    for i in order:
        b = Bexp[i]
        if sum(b) == 0:
            cols[i] = vv; continue
        for k in range(6):
            if b[k] > 0:
                bb = list(b); bb[k] -= 1; bb = tuple(bb)
                if bb in pos and cols[pos[bb]] is not None:
                    cols[i] = Ms[k] * cols[pos[bb]]; break
        assert cols[i] is not None
    Mb = nmod_mat(N, N, [int(cols[c][r_, 0]) for r_ in range(N) for c in range(N)], P)
    a4v = Mb * (-pow(ev(A2t, t0), -1, P) % P)
    # check: the B2 matrix commutes with a2v (sanity of the construction)
    assert Mb * a2 == a2 * Mb
    inv_n2 = zt * ev(Gt.items().__iter__() and [(k, c) for k, c in Gt.items()], t0)
    s1raw = n2 * s1; n3raw = n2 * n3
    lam = s1raw * 7 + n3raw * 13 + n2 * 11
    lam2 = s1raw * 23 + n3raw * 5 + n2 * 29
    if LOW:
        els = {'nr2': n2, 'lam': lam, 'lam2': lam2, 's1raw': s1raw, 'n3raw': n3raw, 'mu': n2 * a4v}
        out = {}
        for e in EL:
            cp = els[e].charpoly().coeffs()
            assert len(cp) == N + 1 and int(cp[-1]) == 1
            out[e] = [int(cp[k]) for k in range(K)]
        return t0, v, out
    els = {'ratio': a2 * 3 + a3 * 5 + s1 * 7 + n2 * 11 + n3 * 13 + inv_n2 * 17,
           'ratio2': a2 * 31 + a3 * 37 + s1 * 41 + n2 * 43 + n3 * 47 + inv_n2 * 53,
           'raw': a2 * 3 + a3 * 5 + s1raw * 7 + n2 * 11 + n3raw * 13 + a4v * 19,
           'raw2': a2 * 59 + a3 * 61 + s1raw * 67 + n2 * 71 + n3raw * 73 + a4v * 79,
           'raw0': a2 * 3 + a3 * 5 + s1raw * 7 + n2 * 11 + n3raw * 13,
           'invnr2': inv_n2, 's1r': s1, 'nr3r': n3, 'a2v': a2, 'a3v': a3, 'nr2': n2, 'a4': a4v,
           'invlam': lam.inv(), 'invlam2': lam2.inv()}
    out = {}
    for e in EL:
        cp = els[e].charpoly().coeffs()
        assert len(cp) == N + 1 and int(cp[-1]) == 1
        out[e] = [int(cp[N - k]) for k in range(1, K + 1)]
    return t0, v, out

if __name__ == '__main__':
    os.sched_setaffinity(0, {12, 13, 14, 15})
    rng = random.Random(SEED)
    pts = []
    while len(pts) < NPTS:
        t0 = rng.randrange(P)
        h0 = (LINE[0] + LINE[1] * t0) % P; g0 = (LINE[2] + LINE[3] * t0) % P
        if h0 == 0 or g0 == 0 or (8 * h0 + g0) % P == 0 or t0 in pts:
            continue
        pts.append(t0)
    extra = os.environ.get('M83_PTS')
    if extra:
        pts = [int(x) for x in extra.split(',')]
    t_start = time.time()
    res = []
    with Pool(NPROC) as pool:
        for i, r in enumerate(pool.imap_unordered(one_point, [(t0, 12 + i % 4) for i, t0 in enumerate(pts)])):
            res.append(r)
            if (i + 1) % 50 == 0:
                print('%d points, %.0f s' % (i + 1, time.time() - t_start), flush=True)
    good = [r for r in res if r[2] is not None]
    bad = {r[0]: r[1] for r in res if r[2] is None}
    np.savez(OUT, t=np.array([r[0] for r in good], dtype=np.int64),
             **{e: np.array([r[2][e] for r in good], dtype=np.int64) for e in EL},
             bad_t=np.array(list(bad.keys()), dtype=np.int64), bad_v=np.array(list(bad.values()), dtype=np.int64))
    print('points %d, vdim %d at %d, others %s; total %.0f s' % (len(pts), N, len(good), bad, time.time() - t_start))
