import level4
from level4 import *
d = compute(3, verbose=False)
for nm in ('w11','e03','e12'):
    p = d[nm]
    for v in ('Q4','Qb4','Q3','Qb3'):
        if v in p.vars():
            print(nm, 'coefficient of', v, ':', p.coeff(v,1) if p.degree_in(v)==1 else ('deg', p.degree_in(v)))
    print()
C3 = d['C3']
for v in ('Q2','Qb2'):
    print('C3 coefficient of', v, ':', C3.coeff(v,1))
