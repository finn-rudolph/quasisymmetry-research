"""Weight filtering in the X153 transfer. Test the exact regular deformation."""
from vrows import *
def prepared(a,f):
    g=a.g
    # Shift I4 by a lower-weight term before scaling.
    table=group(a,f.subs(dict(b02=0,j2=0,c03=0)),I4=1)
    assert max(table,default=0)<=1
    I4=g['I4']
    if 1 in table:
        z=(table[1]//I4)*g['pp']*(2*g['b20']-3)*g['ni']/8
        table[1]=a.red(table[1]+z)
    return sum(table.values(),a.zero)
def test():
    a,Y,F=base=make(4)
    a,out=source(4,True,base)
    g=a.g
    E=g['pp']*(3-2*g['b20'])/4
    d4=g['j4']
    F.update({n:Y[n] for n in ('C32','Q3')})
    for name,y in F.items():
        t=prepared(a,y)
        s=group(a,t,**wts())
        w={'Q':4,'C':5,'M':4,'N':7,'C32':5,'Q3':4}[name]
        print(name,sorted((k,len(v)) for k,v in s.items()))
        assert min(s)==w and all((i-w)%4==0 for i in s)
        f=a.red(out[name]-s[w].subs(dict(nu=1,ni=1)))
        print('diff',len(f),f if len(f)<45 else '')
        corr=dict(Q3=6*a.k**2*d4,M=6*a.k**2*d4,
                  N=-12*a.k**4*g['x']*d4/5-2*a.k**2*g['x']*E/15)
        assert f==corr.get(name,0)
    print('FAMILY_PASS')
if __name__=='__main__':test()
