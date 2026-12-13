"""Projected positive series when the first scaled coefficient tends to infinity."""
from first_p import First
from flint import fmpq


def check(N=4):
    q=First('u')
    q.section(False,'N')
    t0,A,Y0,z=q.g['x'],q.g['a'],q.g['y'],q.g['c']
    vs='y a s b v'.split()
    vals={k:q.zero for k in vs}
    vals['v']=t0
    forms={k:q.FF[k] for k in vs}
    forms['omega']=q.R0.derivative(q.idx['z'])
    om=[]
    def coeff(g,i):
        return divmod(q.map(g,**vals),z**(i+1))[1]//z**i
    for i in range(1,N+1):
        for k,p in zip(vs,(2,2,-2,0,0)):
            rem=coeff(forms[k],i)
            if 2*i!=p:
                v=rem/(2*i-p)
            else:
                assert not rem
                v=Y0 if k=='y' else A
            vals[k]+=v*z**i
        for k in vs:
            assert not coeff(forms[k],i)-2*i*(vals[k]//z**i)
        row=coeff(forms['omega'],i)
        om.append(row)
        if row:print(i,'omega',row.factor(),flush=True)
    assert not om[0]
    assert om[1]==-t0*(4*A+Y0)*(12*A-Y0)/48
    r3,r4=[q.map(f,y=12*A) for f in om[2:]]
    print('at y=12a, order 3',r3.factor())
    m=divmod(r4,3*t0**2+1)[1]
    print('also 3*x^2=-1, order 4',m)
    assert r3==6*t0*A**3*(3*t0**2+1)
    assert m and not divmod(m,t0*A**4)[1]


if __name__=='__main__':check()
