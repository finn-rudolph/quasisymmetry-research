"""Lowering the H weights of both unused equations in 28, on free jets."""
import traceback
import sys
sys.path.insert(0,"swarm/X162")
from cartesian import raw,reduced,red,g,ring,names,D,osc,zero,n,k,ki,p
from flint import fmpq as Q

def wgt(m):
    return int(m[2]-m[3]+sum(m[j] for j,a in enumerate(names) if a.startswith("T")))

def layer(f,w=None):
    if not f:return 0,zero
    data=f.to_dict()
    if w is None:w=max(map(wgt,data))
    return w,ring.from_dict({m:c for m,c in data.items() if wgt(m)==w})

def dec(f):
    names0=[(name,j) for name,j in zip(names,f.degrees()) if j>0]
    return " ".join(name+("^"+str(j) if j>1 else "") for name,j in names0)

def build():
    tab=reduced(raw(),width=6)
    return tab

def jets(tab,key,num):
    jets=[tab[key]]
    for i in range(num):
        jets.append(D(jets[-1]))
    return jets

def strip(f,qs,at=None,debug=False):
    """Eliminate all high U-derivatives in the top growth."""
    w,A=layer(f,at)
    if not A:return f
    for i,q in reversed(list(enumerate(qs,1))):
        name='P'+str(i)
        wt,T=layer(q)
        assert T.derivative(name)==2*k**2/3
        assert wt==2
        while (e:=A.degrees()[names.index(name)])>0:
            mult=A
            for j in range(e):
                mult=mult.derivative(name)/(j+1)
            mult=red(mult*ki**2*Q(3,2)*g[name]**(e-1))
            if debug:
                print("remove",name,len(mult),str(mult)[:220])
            f=red(f-mult*q)
            A=red(A-mult*T)
    return f

def fixwt(f,w):
    out={}
    for m,c in f.to_dict().items():
        assert m[2]==m[3]==0
        e=w-wgt(m)
        out[(*m[:2],max(e,0),max(-e,0),*m[4:])]=c
    return ring.from_dict(out)

def div(A,B):
    wa,Ac=layer(A)
    wb,Bc=layer(B)
    assert Ac==A and Bc==B
    z={"k":1,"ki":1}
    q,r=divmod(A.subs(z),B.subs(z))
    R=fixwt(r,wa)
    v=fixwt(q,wa-wb)
    assert red(B*v+R)==A
    return v,R

def strips(f,cs,w=None,debug=False):
    w,A=layer(f,w)
    if not A:return f
    for i,c in reversed(list(enumerate(cs,2))):
        name='T'+str(i)
        wt,T=layer(c)
        assert T.derivative(name)==-k**2/4-4*g["T0"]**2
        assert wt==3
        while (e:=A.degrees()[names.index(name)])>0:
            mult=A
            for j in range(e):
                mult=mult.derivative(name)/(j+1)
            mult,r=div(mult,T.derivative(name))
            if r:
                if debug:print("NOT DIVISIBLE",name,len(r),str(r)[:300])
                return f
            mult*=g[name]**(e-1)
            if debug:
                print("remove",name,len(mult),str(mult)[:220])
            f=red(f-mult*c)
            A=red(A-mult*T)
    return f

def prepare(tab):
    qs=jets(tab,"Q",3)
    cs=[]
    for i in range(3):
        q=tab["C"] if i==0 else D(cs[-1])
        cs.append(strip(q,qs))
    return qs,cs

def lower(tab,debug=False):
    qs,cs=prepare(tab)
    for name in "AB":
        f=tab[name]
        for w in (6,5):
            f=strip(f,qs,at=w,debug=debug)
            if layer(f,w)[1]:f=strips(f,cs,w,debug=debug)
            assert not layer(f,w)[1]
        assert layer(f)[0]==4
        tab[name]=f
    return tab

def test():
    tab=build()
    lower(tab)
    for name in "AB":
        d={}
        for m,v in tab[name].to_dict().items():
            scope="".join(a*int(m[names.index(a)]) for a in osc)
            w=4-wgt(m)
            d[scope]=min(d.get(scope,w),w)
        print(name,len(tab[name]),d)
        assert not d[""] and d["a"]==d["b"]==1 and d["d"]==d["c"]==2
        assert all(w>=4 for z,w in d.items() if z not in {"","a","b","c","d"})
        for i in range(3):
            f=layer(tab[name],4-i)[1]
            print("  loss",i,"size",len(f),dec(f))
    print("PASS. Both extra rows have weight four after subtraction on free jets.")

if __name__=="__main__":
    try:
        test()
    except Exception:
        traceback.print_exc()
        print("FAIL. Leading weight exploration unfinished.")
        sys.exit(3)
