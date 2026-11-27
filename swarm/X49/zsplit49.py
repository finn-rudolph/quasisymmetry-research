# Last updated 2026-11-27 12:25 by X49
"""Split the bounded z-unit face using the shared x coefficient."""
import argparse
from functools import reduce

from flint import fmpq_mpoly_ctx
from qslib import msolve,singular

from edge49 import CORE,P
from edgeforms import build


def parts():
    _,C,rows=build(CORE)
    x,z,w,h,s,g=C.gens()
    F=[f.subs({"g":0}) for f in rows]
    A=[f.derivative("x") for f in F]
    B=[f-x*a for f,a in zip(F,A)]
    Q=reduce(lambda a,b:a.gcd(b),A)/h**2*48
    assert not any(f.derivative("x") or f.derivative("g") for f in B+[Q])
    q=Q.derivative("w")
    assert q == -16*h*h*(3*h*h+3*h*s+2*z)
    return C,F,B,Q,q


def zval(a,wfactor,wvalue):
    d=a.degrees()[2]
    C=a.context()
    out=C.constant(0)
    for i in range(d+1):
        terms={m[:2]+(0,)+m[3:]:c for m,c in a.terms() if m[2]==i}
        out+=C.from_dict(terms)*wfactor**(d-i)*wvalue**i
    return out


def format_polys(F,names):
    ix=[list(F[0].context().names()).index(n) for n in names]
    return [{tuple(m[k] for k in ix):int(c.p)*pow(int(c.q),-1,P)%P for m,c in f.terms()} for f in F if f]


def run(onwall):
    C,F,B,Q,q=parts()
    _,z,w,h,s,_=C.gens()
    R=fmpq_mpoly_ctx.get(("w","z","h","s","iv"))
    W,Z,H,S,I=R.gens()
    if onwall:
        val=-3*h*(h+s)/2
        b=[f.compose(C.constant(0),val,w,h,s,C.constant(0)) for f in B+[Q]]
        adapted=[R.from_dict({(m[2],m[1],m[3],m[4],0):c for m,c in f.terms()}) for f in b if f]
        adapted.append(I*H*S*(H+S)-1)
    else:
        w0=q*w-Q
        b=[zval(f,q,w0) for f in B]
        for i,f in enumerate(b):
            if not f:
                continue
            d=f.term_content().monoms()[0]
            b[i]=f/(z**d[1]*h**d[3]*s**d[4])
        adapted=[R.from_dict({(m[2],m[1],m[3],m[4],0):c for m,c in f.terms()}) for f in b if f]
        adapted.append(I*Z*H*S*(3*H*H+3*H*S+2*Z)-1)
    names=("w","h","s","iv") if onwall else ("z","h","s","iv")
    print("Q=0", "on" if onwall else "off", "w-pivot wall; row sizes",list(map(len,adapted)),flush=True)
    Pm=format_polys(adapted,names)
    path=f"swarm/X49/scratch/Qzero_{int(onwall)}.ms"
    data=msolve.write_input(path,Pm,P,names,keep_unused=True)
    ans=msolve.run_msolve(path,mode="g2",linalg=2,threads=4,timeout=80,max_rss_gb=2.6,max_pairs=300)
    print(data.sha256,ans.summary(),flush=True)
    if not ans.answer.ok:
        raise SystemExit(3)
    nonunit=not ans.answer.is_unit
    sc=[singular.ring(P,names),singular.ideal(adapted,char=P),
        "option(redSB); ideal B=std(I);",singular.emit("dim","dim(B)"),
        singular.emit("size","size(B)"),singular.emit("length","vdim(B)")]
    if nonunit:
        sc += [singular.emit("short","string(B[1])"),
               singular.emit("h_projection",f"string(eliminate(B,{names[0]}*s*iv))")]
    check=singular.run("\n".join(sc),timeout=50,cores="4-7",max_rss_gb=2.5)
    print(check.summary(),check.values if check.ok else check.reason,flush=True)
    if not check.ok:
        raise SystemExit(3)



def off_q(source):
    pin = msolve.parse_input(open(source).read())
    names = ("Y","z","h","s","iv")
    assert tuple(pin.variables)==names and pin.char==P
    assert sum(any(m[4] for m in f) for f in pin.polys)==1
    Pm = [f for f in pin.polys if not any(m[4] for m in f)]
    _,_,_,Q,_ = parts()
    data = {}
    for (x,z,w,h,s,g),c in Q.terms():
        assert not (x or g)
        m = (4*w,2*(z+1),h+4*(1-w)+1,s+(1-w)+1,4)
        data[m] = (3**(1-w)*int(c.p)*pow(int(c.q),-1,P))%P
    data[(0,)*5] = -1
    Pm.append(data)
    path = "swarm/X49/scratch/ZUNIT-offQ.ms"
    info = msolve.write_input(path,Pm,P,names,keep_unused=True)
    ans = msolve.run_msolve(path,mode="g2",linalg=2,threads=4,timeout=100,max_rss_gb=2.6,max_pairs=300)
    print("Projected off Q",info.sha256,ans.summary(),flush=True)
    if not ans.answer.ok:
        raise SystemExit(3)
    if not ans.answer.is_unit:
        print("Nonunit leading ideal",ans.answer.leading_monomials()[:8],flush=True)


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--wall",action="store_true")
    ap.add_argument("--off-q")
    a=ap.parse_args()
    if a.off_q:
        off_q(a.off_q)
    else:
        run(a.wall)
