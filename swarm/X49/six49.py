# Last updated 2026-11-27 14:15 by X49
"""The finite exceptional centres of the level-six projection."""
import argparse
from pathlib import Path

from qslib import singular
from raw49 import NORMAL,P,load_raw
from lower49 import level
from scaled49 import load_partial


def rows_and_columns(C,G,fs,branch):
    n=[name for name in G if 0<level(name)<6]+["g1"]
    if branch=="z8":
        fs=[f for f in fs if f]
        face=[f.subs({"h":0,"s":0}) for f in fs]
        derivatives=[(f.derivative("h").subs({"h":0,"s":0}),
                      f.derivative("s").subs({"h":0,"s":0})) for f in fs]
        return face,derivatives,n
    normals=[name for name in NORMAL if level(name)<6]
    floor={name:C.constant(0) for name in normals}|{
        "s":C.constant(0),"k3v0":-G["g1"]/12-G["h"]**3/3}
    args=[floor.get(name,g) for name,g in G.items()]
    floor0=floor|{"h":C.constant(0)}
    at0=[floor0.get(name,g) for name,g in G.items()]
    face=[]; derivatives=[]
    directions=["s"]+normals
    scale={"s":C.constant(1)}|{name:G[name] for name in normals}
    for f in fs:
        first=sum((f.derivative(name).compose(*args)*scale[name]
                   for name in directions),C.constant(0))
        assert not f.compose(*args)
        second=C.constant(0)
        for i,a in enumerate(directions):
            da=f.derivative(a)
            for j,b in enumerate(directions[:i+1]):
                if not da:
                    continue
                dd=da.derivative(b)
                if dd:
                    second+=dd.compose(*at0)*scale[a]*scale[b]/(2 if i==j else 1)
        f0=first.subs({"h":0})
        fh=first.derivative("h").subs({"h":0})
        if f0 or fh or second:
            face.append(f0)
            derivatives.append((fh,second))
    return face,derivatives,n


def check(C,G,face,derivatives,n,branch,prime,kernels=False):
    names=n+["ig"]
    sc=[singular.ring(prime,names,name="r0"),
        singular.ideal(face,char=prime) if prime else singular.ideal(face),
        "ideal J=I,ig*g1-1"+(",8*k3v3-1" if branch=="z8" else "")+"; option(redSB); ideal B=std(J);",
        singular.emit("dim","dim(B)"),singular.emit("length","vdim(B)"),
        singular.emit("size","size(B)"),
        'ideal E=eliminate(B,'+'*'.join(n0 for n0 in names if n0!="g1")+');',
        singular.emit("g1_projection","string(E)")]
    if not kernels:
        sc += [singular.ring(prime,tuple(n0 for n0 in names if n0!="g1")+("g1",),order="lp",name="rLex"),
               'ideal A=fglm(r0,B);'+singular.emit("lex","string(A)")+'']
    ans=singular.run("\n".join(sc),timeout=75,max_rss_gb=2.6,cores="4-7")
    vals=ans.values if ans.ok else {}
    print(branch,prime,ans.summary(),{k:v for k,v in vals.items() if k!="lex"} if ans.ok else ans.reason,flush=True)
    if not ans.ok:
        raise SystemExit(3)
    if "lex" in vals:
        name=Path(f"swarm/X49/scratch/six_{branch}_{prime}_lex.txt")
        name.write_text(vals["lex"]+"\n")
        from hashlib import sha256
        print("lex output SHA-256",sha256(name.read_bytes()).hexdigest(),flush=True)
    if not kernels:
        return
    assert prime==P
    c=["h","s"]+n
    # Over the finite centre, test kernels of the Jacobian including both parameters.
    # 'ig' is an inverse and can be recovered from g1, so omit its column.
    Kvars=[f"d{i}" for i in range(len(c))]
    from flint import fmpq_mpoly_ctx
    R=fmpq_mpoly_ctx.get(tuple(names+Kvars))
    z=R.constant(0)
    dest={name:R.gen(i) for i,name in enumerate(names+Kvars)}
    decorate=[dest.get(name,z) for name in G]
    assert not set(c)-set(G)
    jac=[]
    for f,(dh,ds) in zip(face,derivatives):
        p=z
        for var, d in zip(Kvars,(dh,ds)+tuple(f.derivative(n0) for n0 in n)):
            p+=d.compose(*decorate,ctx=R)*dest[var]
        if p:
            jac.append(p)
    scripts=[singular.ring(prime,names+Kvars,name="r1"),
             'ideal M=imap(r0,B);', singular.ideal(jac,char=prime),
             'ideal N=M,I;']
    for i,key in enumerate(Kvars):
        scripts+=[f"ideal T{i}=std(N,{key}-1);",
                  singular.emit(c[i],f"dim(T{i})")]
    chk=singular.run("\n".join(sc+scripts),timeout=100,max_rss_gb=2.6,cores="4-7")
    print("full jet Jacobian",chk.summary(),chk.values if chk.ok else chk.reason,flush=True)
    if not chk.ok:
        raise SystemExit(3)


if __name__=="__main__":
    a=argparse.ArgumentParser()
    a.add_argument("branch",choices=("z0","z8"))
    a.add_argument("--q",action="store_true")
    a.add_argument("--kernels",action="store_true")
    args=a.parse_args()
    C,G,_=load_raw()
    F=load_partial(C,G,6)
    f,ds,n=rows_and_columns(C,G,F,args.branch)
    check(C,G,f,ds,n,args.branch,0 if args.q else P,args.kernels)
