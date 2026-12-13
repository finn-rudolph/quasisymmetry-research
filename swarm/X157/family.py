"""Weight filtering in the X153 transfer. Test the exact regular deformation."""
from vrows import *
def prepared(a,f,scale=0):
    g=a.g
    # Shift I4 by lower-weight term; strip after expanding on I4.
    table=group(a,f.subs(dict(b02=0,j2=0,c03=0)),I4=1)
    assert max(table,default=0)<=1
    I4=g['I4']
    if 1 in table:
        z=(table[1]//I4)*g['pp']*(2*g['b20']-3)*g['ni']/8
        table[1]=a.red(table[1]+z)
    return sum(table.values(),a.zero)
def test(top=3):
    a,Y,F=base=make(top)
    a,out=source(top=top,base=base)
    for name,y in F.items():
        t=prepared(a,y)
        s=group(a,t,**wts())
        w={'Q':4,'C':5,'M':4,'N':7}[name]
        print(name,sorted((k,len(v)) for k,v in s.items()))
        f=a.red(out[name]-s[w].subs(dict(nu=1,ni=1)))
        print('diff',len(f),f if len(f)<45 else '')
        g=a.g
        f=group(a,y.derivative(a.idx['j2'])*g['nu']-y.derivative(a.idx['c30'])*5/12-y.derivative(a.idx['c12'])*3/4,**wts())
        for k,v in sorted(f.items()):print('d rho',k,len(v),v if len(v)<16 else '')
if __name__=='__main__':test(*map(int,sys.argv[1:]))
