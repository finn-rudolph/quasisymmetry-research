from lin_full import *
import linear_ind as li
from sympy import Rational as rat
n,H,W,C,E,Z,S,F=sy.symbols("nu R W c12 A Z S F")
def ind(src):
    r,rows=src
    y=rat(-3711,57904)
    t2=rat(29,16)-4*y
    mat=li.matrix(r,{j:rows[j] for j in ['Q','C']},False,li.t)
    p=sy.factor(sy.rem(sy.rem(mat.det(),li.Y**2-y,li.Y),li.t**2-t2,li.t))
    print("indicial",p,flush=True)
    print(sy.Poly(p,li.R).ground_roots(),flush=True)
    return p
def initial(src=None,show=True):
    r=lin2(src,False)
    y2=r.step(2,0)
    i4=r.pivot(y2["M"],'I4')
    r.replace(dict(I4=i4))
    y2=r.plug(y2,dict(I4=i4))
    dd=r.pivot(y2["C43"],"A")
    assert not any(r.plug(y2,dict(A=dd)).values())
    r.replace(dict(A=dd))
    y3=r.step(3,0)
    # chiral e13 and c21
    ee=r.pivot(r.map(y3['C43'],S=r.zero),'e13')
    r.replace(dict(e13=ee))
    y3=r.plug(y3,dict(e13=ee))
    y4=r.step(4,0)
    print("guard",r.show(r.map(y3['M'],W=r.zero)),flush=True)
    assert len(r.map(y3['M'],W=r.zero))==1
    def norm(p,j=0,odd=False):
        if odd:
            assert r.map(p,S=r.zero)==0
            p=r.map(p,S=r.one)
        else:assert p.degrees()[r.idx['S']]<=0
        powers={}; nums=0
        for mon,a in p.to_dict().items():
            e=int(mon[r.idx['nu']]-mon[r.idx['ni']])+j
            b,d=divmod(e,4)
            powers[d]=powers.get(d,0)+1
            u=sy.Rational(int(a.p),int(a.q))*(W**2/Z)**b*n**d
            for k,x in zip(r.names,mon):
                if x and k not in ('nu','ni'):u*=sy.Symbol(k)**int(x)
            nums+=u
        assert len(powers)<=1
        return sy.factor(nums)
    print("delta",norm(dd),flush=True)
    h={}
    for j,y in [(3,y3),(4,y4)]:
        for k,p in y.items():
            if not p:continue
            if j==4 and k=='C43':
                a=r.map(p,S=r.zero)
                if p!=a:print("C43 odd",len(p-a),r.show(p-a))
                p=a
            f=norm(p,0,j==3)
            if n in f.free_symbols:
                p0,p1=f.as_numer_denom()
                ex=sy.degree(p0,n)-sy.degree(p1,n)
                f=norm(p,-int(ex),j==3)
            assert n not in f.free_symbols
            f=sy.factor(f)
            if f:
                a,b=f.as_numer_denom()
                while a.subs(W,0)==0:a=sy.cancel(a/W)
                f=sy.factor(a)
            h[j,k]=f
    m=h[3,'M']
    assert not m.subs(W,0)==0
    c0=sy.factor(C-m/m.diff(C))
    print('c12',c0,flush=True)
    for k,f in h.items():
        f=sy.factor(f.subs(C,c0))
        h[k]=f
        if f and show:print(k,len(str(f)),str(f)[:500],flush=True)
    p=h[3,'Q4']
    w0=sy.factor(W-p/p.diff(W))
    print("W",w0,flush=True)
    for k,f in h.items():
        f=sy.factor(f.subs(W,w0))
        h[k]=f
        if f and show:print("after",k,len(str(f)),str(f)[:540],flush=True)
    return r,h,dd,ee,c0,w0
if __name__=='__main__':
    src=load(3)
    ind(src)
    initial(src)
