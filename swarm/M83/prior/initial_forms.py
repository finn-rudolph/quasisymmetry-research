# Last updated 2026-11-23 18:20 by the prior-art checker of M83 (Claude Opus 5.5)
"""M83 prior-art test, step 3: the limit points at infinity of the sheets that escape at a drop point t0 of a line,
and whether the stage-10 rows exclude them at generator level. With t = t0 + eps and x_i = eps^(-w_i) y_i (w = the
pole orders of the escaping sheets read by recon.py), every row's eps-initial form in y is computed; the escaping
sheets tend to common zeros of the stage-9 initial forms in the torus; a stage-10 row whose initial form is nonzero
at such a zero excludes stage-10 jets on sheets escaping in that direction (to first order). Singular, mod p.
usage: initial_forms.py SYS9.json SYS10.json P t0 w_a2v,w_a3v,w_s1v,w_nr2,w_nr3,w_zt SCRATCH"""
import sys, os, json, subprocess
from flint import nmod_poly
S9, S10 = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
P, t0 = int(sys.argv[3]), int(sys.argv[4]); w = [int(x) for x in sys.argv[5].split(',')]; scr = sys.argv[6]
names = S9['vars']; assert names == S10['vars'] == ['a2v', 'a3v', 's1v', 'nr2', 'nr3', 'zt']
binom = {}
def shifted(terms):
    """terms [k, e, c] in t -> dict over (a, e) with t = t0 + eps"""
    d = {}
    for k, e, c in terms:
        k = int(k); c = int(c) % P
        # (t0 + eps)^k = sum_a C(k,a) t0^(k-a) eps^a
        cb = 1
        for a in range(k + 1):
            v = c * cb % P * pow(t0, k - a, P) % P
            key = (a, tuple(e)); d[key] = (d.get(key, 0) + v) % P
            cb = cb * (k - a) // (a + 1)
    return {k: v for k, v in d.items() if v}
def initial(terms):
    d = shifted(terms)
    if not d:
        return None, None
    ex = {key: key[0] - sum(wi * ei for wi, ei in zip(w, key[1])) for key in d}
    mn = min(ex.values())
    ini = {}
    for key, v in d.items():
        if ex[key] == mn:
            ini[key[1]] = (ini.get(key[1], 0) + v) % P
    ini = {k: v for k, v in ini.items() if v}
    return mn, ini
def pstr(ini):
    s = ['%d%s' % (v, ''.join('*%s^%d' % (n, a) for n, a in zip(names, e) if a)) for e, v in ini.items()]
    return '+'.join(s) if s else '0'
I9, I10 = [], []
for p_ in S9['polys']:
    mn, ini = initial(p_['terms']); I9.append((p_['label'], mn, ini))
for p_ in S10['polys']:
    mn, ini = initial(p_['terms']); I10.append((p_['label'], mn, ini))
torus = '*'.join(n for n, wi in zip(names, w) if wi != 0) or '1'
body = ('LIB "elim.lib";\nproc SAT(ideal I, poly f) { def S = sat(I, f); if (typeof(S) == "list") { ideal R = S[1]; } else { ideal R = S; } return(std(R)); }\n'
        'ring r = %d, (%s), dp;\noption(redSB);\n' % (P, ','.join(names)) +
        'ideal J9 = %s;\n' % ',\n'.join(pstr(i) for _, _, i in I9 if i) +
        'ideal T = SAT(std(J9), %s);\nprint("stage-9 initial forms in the torus: dim " + string(dim(T)) + " vdim " + string(vdim(T)));\n' % torus +
        'ideal J10 = %s;\n' % ',\n'.join(pstr(i) for _, _, i in I10 if i) +
        'ideal T10 = SAT(std(J10), %s);\nprint("stage-10 initial forms (all rows) in the torus: dim " + string(dim(T10)) + " vdim " + string(vdim(T10)));\n' % torus +
        'ideal T9b = std(T + J10);\nprint("stage-9 torus zeros + stage-10 initial forms: dim " + string(dim(T9b)) + " vdim " + string(vdim(T9b)));\n'
        'if (dim(T) == 0) { print("stage-9 torus zeros (lex):"); ring rl = %d, (%s), lp; ideal T = fetch(r, T); option(redSB); ideal L = std(T); print(L); }\nquit;\n' % (P, ','.join(names)))
f = os.path.join(scr, 'ini_%d_%s.sing' % (t0, '_'.join(map(str, w))))
open(f, 'w').write(body)
print('t0 = %d, weights %s (a2v, a3v, s1v, nr2, nr3, zt); eps-orders of the initial forms: stage 9 %s; stage 10 %s'
      % (t0, w, [m for _, m, _ in I9], [m for _, m, _ in I10]))
r = subprocess.run('ulimit -v 3000000; Singular -q < %s' % f, shell=True, capture_output=True, text=True, timeout=1200)
print(r.stdout[-3000:], r.stderr[-500:])
