"""M43: find the real stage-9 solution that escapes as p -> drop plane: for each eps (files runs/esc_all_<eps>.json from
esc_num.py) compute the B-norm rho = max(|s1|^(1/2), |s2|^(1/4), |nr2|, |nr3|^(1/3), |ni2|^(1/2)) of every real solution
and its normalised point x_i / rho^B_i (a point of the B-unit sphere: the limit at infinity); print the top solutions
by rho for each eps.  usage: esc_match.py eps1 eps2 ..."""
import sys, os, json
import mpmath
HERE = os.path.dirname(os.path.abspath(__file__))
B = (2, 4, 1, 3, 2)
for e in sys.argv[1:]:
    d = json.load(open(os.path.join(HERE, 'runs', 'esc_all_%s.json' % e.replace('/', 'o'))))
    rows = []
    for so in d['sols']:
        x = [mpmath.mpf(v) for v in so]
        rho = max(abs(xi) ** (mpmath.mpf(1) / b) for xi, b in zip(x, B))
        rows.append((rho, [xi / rho ** b for xi, b in zip(x, B)]))
    rows.sort(key=lambda r: -r[0])
    print('eps', e, 'p', d['p'], 'n real', len(rows))
    g0 = mpmath.mpf(eval(d['p'][1]))
    for rho, nx in rows[:3]:
        x = [v * rho ** bw for v, bw in zip(nx, B)]
        s1, s2, nr2, nr3, ni2 = x
        print('   rho %s  normalised (s1,s2,nr2,nr3,ni2) %s' % (mpmath.nstr(rho, 6), [mpmath.nstr(v, 6) for v in nx]))
        print('      nr2-chart: sigma %s  a=S2 %s  b=I2-32/g0 %s  N3 %s  S1+I2 %s' % tuple(mpmath.nstr(v, 6) for v in (
            1 / nr2, s2 / nr2 ** 4, ni2 / nr2 ** 2 - 32 / g0, nr3 / nr2 ** 3, (s1 + ni2) / nr2 ** 2)))
