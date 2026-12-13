"""Continued fractions of the float64 coplanar angles theta/pi from scan.txt (12 digits).
Smallest denominator q of any rational within 1e-11 of each value: a closed axis there needs >= q cells."""
from fractions import Fraction
vals = {'Gamma_0 A=1.5695 (M23)': 0.714180271343, 'Gamma_0 A=2.8830 (M23)': 0.344274787209,
        'Gamma_0 A=4.7763 (new)': 0.404980158026, 'Gamma_0 A=1.0232 (new)': 0.971064839319}
for k, v in vals.items():
    f = Fraction(v).limit_denominator(10**12)
    # smallest q with |v - p/q| < 1e-11
    q = 1
    while True:
        p = round(v*q)
        if abs(v-p/q) < 1e-11:
            break
        q += 1
        if q > 3*10**5:
            break
    a, x = [], v
    for _ in range(8):
        a.append(int(x)); x = x-int(x)
        if x < 1e-12: break
        x = 1/x
    print(f'{k}: theta/pi={v}  cf={a}  smallest q within 1e-11: {">3e5" if q>3*10**5 else q}')
