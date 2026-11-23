# Last updated 2026-11-23 18:20 by the prior-art checker of M83 (Claude Opus 5.5)
"""M83 prior-art test, step 5: M46's Lemma E with L0 = 0, at the boundary where escaping sheets land, mod p.
At the parameter point t = t0 of a line, in the weighted chart at infinity x_i = y_i tau^(-w_i), x_k = tau^(-1)
(k = the chart coordinate, weight 1), every row f becomes F = tau^(D_w(f)) f (total transform). With I = (F_j of the
stage-10 rows) and c = rad(I + (tau)) (the reduced boundary of the generator-level closure), L0 = 0 at a boundary
point iff I = c there; the set where L0 > 0 is V(I : c) n V(c), restricted to the torus of y (sheets escaping with
exactly the weights w land in the torus). Empty => (Lemma E, L0 = 0) no stage-10 solution approaches this part of
the boundary, for nearby parameters of any characteristic, given that c is flat over the base (not checked here).
usage: lengthE.py SYS10.json P t0 w_a2v,w_a3v,w_s1v,w_nr2,w_nr3,w_zt chartvar SCRATCH [SYS9.json]"""
import sys, os, json, subprocess
S = json.load(open(sys.argv[1])); P, t0 = int(sys.argv[2]), int(sys.argv[3])
w = [int(x) for x in sys.argv[4].split(',')]; kv = sys.argv[5]; scr = sys.argv[6]
S9 = json.load(open(sys.argv[7])) if len(sys.argv) > 7 else None
names = S['vars']; assert names == ['a2v', 'a3v', 's1v', 'nr2', 'nr3', 'zt']
k = names.index(kv); assert w[k] == 1
ynames = ['tau'] + ['y_' + n for i, n in enumerate(names) if i != k]
def transform(terms):
    d = {}
    for kk, e, c in terms:
        v = int(c) % P * pow(t0, int(kk), P) % P
        if v:
            d[tuple(e)] = (d.get(tuple(e), 0) + v) % P
    d = {e: v for e, v in d.items() if v}
    if not d:
        return None
    D = max(sum(wi * ei for wi, ei in zip(w, e)) for e in d)
    out = []
    for e, v in d.items():
        te = D - sum(wi * ei for wi, ei in zip(w, e))     # tau power: x_i = y_i tau^(-w_i), x_k = tau^(-1)
        mono = ('*tau^%d' % te if te else '') + ''.join('*y_%s^%d' % (n, ei) for i, (n, ei) in enumerate(zip(names, e)) if i != k and ei)
        out.append('%d%s' % (v, mono))
    return '+'.join(out)
F10 = [transform(p_['terms']) for p_ in S['polys']]
F10 = [f for f in F10 if f]
torus = '*'.join('y_' + n for i, n in enumerate(names) if i != k)
body = ('LIB "primdec.lib";\nLIB "elim.lib";\nproc SAT(ideal I, poly f) { def S = sat(I, f); if (typeof(S) == "list") { ideal R = S[1]; } else { ideal R = S; } return(std(R)); }\n'
        'ring r = %d, (%s), dp;\noption(redSB);\nideal I = %s;\nI = std(I);\n' % (P, ','.join(ynames), ',\n'.join(F10)) +
        'ideal Bd = std(I + ideal(tau));\nprint("boundary of the stage-10 generators in this chart: dim " + string(dim(Bd)));\n'
        'ideal BdT = SAT(Bd, %s);\nprint("  in the torus: dim " + string(dim(BdT)));\n' % torus +
        'ideal c = std(radical(Bd));\nideal Q = std(quotient(I, c));\nideal Ex = std(Q + c);\nideal ExT = SAT(Ex, %s);\n' % torus +
        'print("where L0 > 0 (V(I:c) n V(c)): dim " + string(dim(Ex)) + "; in the torus: dim " + string(dim(ExT)) + " vdim " + string(vdim(ExT)));\n'
        'print("off the boundary, near it: tau in I? " + string(reduce(tau, I) == 0));\nquit;\n')
f = os.path.join(scr, 'lenE_%d_%s_%s.sing' % (t0, '_'.join(map(str, w)), kv))
open(f, 'w').write(body)
print('t0 = %d, weights %s, chart %s = 1/tau; %d stage-10 rows' % (t0, w, kv, len(F10)), flush=True)
r = subprocess.run('ulimit -v 3000000; Singular -q < %s' % f, shell=True, capture_output=True, text=True, timeout=900)
print(r.stdout[-3000:], r.stderr[-600:])
