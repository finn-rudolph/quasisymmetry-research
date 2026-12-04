"""T4: round axis (strain_test.md, round_ray.md): dim V_n >= n + 17 + delta_n for n >= 6 at a round axis;
delta_n of the two-row test; Solov'ev c = 4 expected delta_(L-1) = 2, 1, 0 at L = 7, 8, 9."""
import sys, json, time
from fractions import Fraction as Fr
sys.path.insert(0, 'swarm/X79/review/core')
from vjet import Ring, dims, axis_strain_delta
from t2_formula1 import B_solovev, B_axis
p = int(sys.argv[1]) if len(sys.argv) > 1 else 40009
nmax = int(sys.argv[2]) if len(sys.argv) > 2 else 12
rnd = dict(R0=1, F=[0, 0, Fr(3, 2), Fr(-2, 7), Fr(5, 3), Fr(1, 4), Fr(-3, 5), 2, Fr(1, 3), Fr(-1, 2), Fr(2, 3), Fr(-1, 7), 1],
           G=[0, 0, Fr(2, 5), Fr(-1, 3), Fr(4, 7), 1, Fr(-2, 3), Fr(1, 6), Fr(3, 7), Fr(-2, 9), 1],
           I=[1, Fr(2, 3), Fr(-1, 5), Fr(1, 7), 3, Fr(-1, 2)], P=[0, -24 - Fr(2, 3), Fr(3, 4), Fr(-5, 6), Fr(2, 9), Fr(1, 5)])
gen = dict(rnd); gen['G'] = [0, Fr(1, 3)] + rnd['G'][2:]; gen['P'] = [0, -20] + rnd['P'][2:]
for name in ('solovev c=4 (round)', 'random round', 'solovev c=2', 'generic'):
    for n in range(4, nmax + 1):
        t = time.time()
        R = Ring(n + 1, p)
        if name.startswith('solovev'):
            B = B_solovev(R, 1, 4 if 'c=4' in name else 2, 1, 1, '1', '0')
        else:
            B = B_axis(R, **(rnd if name == 'random round' else gen))
        d = axis_strain_delta(B, R, n)
        dd = dims(B, R, n)
        d.update(case=name, p=p, dimW3=dd['dimW3'], L=n + 1, J_nullity=4 * (n + 1) - 1 + d['dimV'], reg=5 * (n + 1) + 13,
                 n17_plus_delta=n + 17 + d['delta'], sec=round(time.time() - t, 1))
        print(json.dumps(d), flush=True)
