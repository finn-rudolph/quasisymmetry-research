from even_exp_pure import build
from pure_resultant import norm
for diag in (False,True):
    names,rows,unit=build(7,0,diag)
    print('diagonal' if diag else 'shear',names,flush=True)
    for m,k,y,f in rows:
        print(m,k,y,'degrees',f.degrees(),flush=True)
        for v in ('v','s'):
            if v not in names:continue
            a=f.derivative(v)
            if a and not any(a.degrees()[i] for i,z in enumerate(names) if z in ('v','s')):
                print('linear',v,str(a.factor())[:230],flush=True)
        if m<=4:print('low',str(norm(f,0).factor())[:1300],flush=True)
print('PASS')
