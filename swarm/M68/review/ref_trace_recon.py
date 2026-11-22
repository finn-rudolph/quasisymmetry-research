"""Referee of M68, T4: independent reconstruction of the trace on M68's random line from its stored samples
(line_trace_p65521.json; the samples are M68's msolve values, the reconstruction is not M68's Pade code).
Unknowns: numerator N (degree dn) and monic denominator D (degree dd); linear system N(t_i) - v_i D(t_i) = 0 at the
first dn + dd + 1 samples (nmod_mat solve), checked at ALL other samples.  Then: distinct poles (degree of the radical
of D), F_p-rational poles, pole orders.  Controls: (dn, dd) = (685, 680) and (687, 682) (too small: inconsistent on the
held-out samples; too large: singular system).
usage: python ref_trace_recon.py line_trace_p65521.json"""
import sys, json
import flint
d = json.load(open(sys.argv[1]))
p = d['p']
vals = [(t, v) for t, v, _ in d['values'] if v is not None]
print('samples with a value: %d of %d; p %d' % (len(vals), len(d['values']), p))
def recon(dn, dd):
    m = dn + dd + 1
    rows = []
    for t, v in vals[:m]:
        pw = [pow(t, k, p) for k in range(max(dn, dd) + 1)]
        rows.append([pw[k] for k in range(dn + 1)] + [(-v * pw[k]) % p for k in range(dd)])
    A = flint.nmod_mat(rows, p)
    b = flint.nmod_mat([[v * pow(t, dd, p) % p] for t, v in vals[:m]], p)
    try:
        x = A.solve(b)
    except ZeroDivisionError:
        return None, 'singular'
    xs = [int(x[i, 0]) for i in range(m)]
    N = flint.nmod_poly(xs[:dn + 1], p)
    D = flint.nmod_poly(xs[dn + 1:] + [1], p)
    bad = sum(1 for t, v in vals[m:] if (int(N(t)) - v * int(D(t))) % p != 0)
    return (N, D), 'held-out samples %d, failing %d' % (len(vals) - m, bad)
for dn, dd in ((686, 681), (685, 680), (687, 682)):
    r, msg = recon(dn, dd)
    print('(deg N, deg D) = (%d, %d): %s' % (dn, dd, msg), flush=True)
    if (dn, dd) == (686, 681) and r:
        N, D = r
        g = N.gcd(D)
        print('  gcd(N, D) degree %d (0: reduced fraction)' % g.degree())
        Dp = D.derivative()
        rad = D // D.gcd(Dp)
        print('  distinct poles (degree of the radical of D): %d' % rad.degree())
        fac = D.factor()[1]
        lin = sorted((-int(f.coeffs()[0])) % p for f, e in fac if f.degree() == 1)
        print('  F_p-rational poles: %d: %s' % (len(lin), lin))
        print('  factor degrees (degree, multiplicity): %s' % sorted(((f.degree(), e) for f, e in fac), reverse=True))
        print('  M68 den_roots equal: %s' % (sorted(d['trace']['den_roots']) == lin))
