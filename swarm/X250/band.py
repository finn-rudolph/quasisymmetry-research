"""Companion 23. Keep three degrees per coefficient after y5, ar, wi.

Run with swarm/sw run X250 swarm/X250/band.py from the root.
Set the optional final argument to 4 for the two-degree control.
Uses X209's read-only lower stages and implements the arithmetic for
HalfDirect in the conic algebra with bounded discarded degrees.
"""
import sys
import traceback
from fractions import Fraction
from math import inf
from types import SimpleNamespace

from half import b, project, mon, literal
from quartic_verify_half import ReadOnly, fifth

add, scale, mul, diff = b.padd, b.pscale, b.pmul, b.Dpoly


def wt(m):
    return b.digit(m,0)-b.digit(m,1)+b.digit(m,6)


def pack(w,h,mu):
    return mu + mon(6)*h + abs(w-h)*mon(0 if w>=h else 1)


class Jet:
    def __init__(self,p,err=-inf,reduced=False):
        q = p if reduced else {pack(*k):c for k,c in project(p,floor=err+1,verbose=False).items()}
        self.top = max([err]+[wt(m) for m in q])
        self.err = max(err,self.top-width)
        self.p = {m:c for m,c in q.items() if wt(m)>self.err}
        assert len({wt(m)%2 for m in self.p})<=1

    def __bool__(self):
        # Keep a pure error term in the transverse table.
        return self.top!=-inf


def plus(x,y,c=1):
    if x=={}:
        return times(y,c)
    return Jet(add(x.p,y.p,c),max(x.err,y.err),True)


def times(x,c):
    if x=={}:
        return x
    return Jet(scale(x.p,c),x.err,True)


def prod(x,y):
    return Jet(mul(x.p,y.p),max(x.err+y.top,x.top+y.err))


def der(tab):
    # The conic derivation preserves the degree bound on the unknown tail.
    b.padd,b.pmul = add,mul
    try:
        return tab[0],{k:Jet(diff(x.p),x.err) for k,x in tab[1].items()}
    finally:
        b.padd,b.pmul = plus,prod


def entry(i,j,tab):
    return tab[0],{(0,0):tab[1][i,j]}


def convert(tab):
    return tab[0],{k:Jet(x) for k,x in tab[1].items()}


def run():
    # Same starting expressions as gen/quartic_verify_half.py.
    c = ReadOnly(2)
    x,pu,pv = c.fourth(*c.small())
    I = fifth(2)
    e = b.hcO(5,b.addO(b.shiftUO(pu),b.shiftVO(pv)))
    y = (x[0],x[1],b.subO(x[2],b.mulO(b.B,b.cstO(5,b.const(1)),e)))
    ar,wi = b.XlO(5,I,y),b.WO(5,I,y)
    target = project(literal('JetC52','jetC52'))
    l,w,t = [tuple(map(convert,z)) for z in (ar,wi,y)]
    attrs = ('density','longitudinal','k','k2i','speed','tau','angular','radial')
    a = SimpleNamespace(**{k:convert(getattr(I,k)) for k in attrs})

    # Use the table producer's shape operations with truncated scalar entries.
    old = b.padd,b.pscale,b.pmul,b.DR,b.ONE,b.mulR
    try:
        b.padd,b.pscale,b.pmul,b.DR,b.ONE,b.mulR = plus,times,prod,der,convert(b.ONE),b.mulO
        lon = b.subO(b.dotO(5,w,l),b.mulO(5,a.density,a.longitudinal))
        z = (b.addO(t[0],b.mulO(b.B,a.k2i,b.hcO(5,lon))),t[1],t[2])
        jac = b.subO(b.detO(4,b.XuO(z),b.XvO(z),l),a.density)
        bf = (z[0],b.subO(z[1],b.mulO(b.B,a.k,b.intVO(120,b.hcO(4,jac)))),z[2])
        v = b.WO(5,a,bf)
        r = b.subO(entry(3,2,b.PvOf(5,a,v,bf)),entry(2,3,b.PuOf(5,a,v,bf)))
    finally:
        b.padd,b.pscale,b.pmul,b.DR,b.ONE,b.mulR = old

    ans = r[1][0,0]
    print('width, top, error bound, terms',width,ans.top,ans.err,len(ans.p))
    assert (ans.top,ans.err,len(ans.p))=={6:(6,2,139),4:(6,4,9)}[width]
    actual = project(scale(ans.p,Fraction(51840,r[0])))
    assert actual=={m:c for m,c in target.items() if m[0]>ans.err}


if __name__=='__main__':
    try:
        width = int(sys.argv[1]) if len(sys.argv)>1 else 6
        run()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
