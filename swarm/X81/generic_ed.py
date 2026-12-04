"""Characteristic-zero generic exclusion from an exact modular rank minor and a rational projective tangent."""
from fractions import Fraction as Q
from real_exponent import build,macaulay
p=40009
points=[
    ('full angular','3,1,2,1,1,1'),
    ('rotational Jordan','3,1,2,0,1,1'),
    ('full angular, pure shear','3,1,2,1,1,0'),
    ('round angular','1,0,2,2,1,1'),
    ('untilted nonround rotation','2,0,2,0,1,1'),
]
for name,data in points:
    ell,b,g,L,w,u=map(Q,data.split(','))
    nm,wt,rows=build(10,p,ell,b,g,L,w,u=u)
    print(name,'point',data,'free',nm,'weights',wt,flush=True)
    if nm not in (['h3','p3','p4'],['h3','p3','h4']):
        print('different lower-data chart',flush=True);continue
    aq=u*(ell-1)+2*w*b
    H=u*w/(u*u+w*w)
    dh,ds=aq,4*H
    if not dh and not ds:dh=1
    if nm[-1]=='h4':ds=Q(0)
    assert dh or ds
    def residue(z):return int(z.numerator)*pow(int(z.denominator),-1,p)%p
    for m,f in rows:
        j=m-2;dd=f.to_dict()
        assert not dd.get((0,j,0),0)
        assert not ((residue(dh)*int(dd.get((1,j-1,0),0))+
            residue(ds)*int(dd.get((0,j-2,1),0)))%p)
    if macaulay(rows,wt,p,9,defect=2):print('GENERIC UNIT: two explicit upper-rank conditions',flush=True)
    else:print('UNFINISHED for this point',flush=True)
print('CHECKS COMPLETED')
