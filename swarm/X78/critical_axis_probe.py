"""Two transverse divisions at sampled scalar positions and profile parameters."""
import argparse
from random import Random
from flint import nmod_mpoly_ctx
from critical_second import Two
from critical_syzygy import BASE
from qslib import singular


def run(args):
    p=args.prime;rng=Random(args.seed); m=Two(); pars={k:rng.randrange(1,p) for k in m.r.names()[8:]}
    c,d=(rng.randrange(1,p) for _ in range(2)); iv=lambda x:pow(x%p,-1,p)
    A=nmod_mpoly_ctx.get(('U','V','z','x'),modulus=p)
    U,V,Z,X=A.gens()
    defs={'c':c,'C':iv(c),'d':d,'D':iv(d),**pars}
    root=((c+d)*iv(8*d)%p,0,(c+d)*iv(64*d*d)%p,(-6*d)%p)
    def pol(f):
        acc={};idxs=(5,6,7,4)
        for e,cf in f.terms():
            v=int(cf.numerator)*iv(int(cf.denominator))%p
            for k,j in zip(m.r.names(),e):
                if j and k in defs:v=v*pow(defs[k],j,p)%p
            key=tuple(e[i] for i in idxs)
            acc[key]=(acc.get(key,0)+v)%p
        return A.from_dict(acc)
    rows=m.second(args.rows)
    if args.psi:
        from critical_psi import psi_rows
        rows['Psi']=psi_rows(m,2)
    last=rows.copy()
    for j in range(args.derivs):
        sub={}
        for name,(a,b,c0) in last.items():
            E2=sum((a.derivative(i)*v for i,v in m.e2.items()),m.zero)
            sub[name+'D']=(m.field(a,0),m.red(m.field(a,1)+m.field(b,0)),m.red(E2+m.field(b,1)+m.field(c0,0)+m.dt*b))
        rows.update(sub);last=sub
    pp,qq,hh=(list(map(pol,(q[j] for q in rows.values()))) for j in range(3))
    print('prime',p,'seed',args.seed,'c,d',c,d,'rows',list(rows),flush=True)
    body=singular.ring(p,A.names(),name='B')+'\n'
    for nm,polys in (('P',pp),('Q',qq)):
        body+=singular.ideal(polys,variables=A.names(),char=p,name=nm)+'\n'
    n=len(rows)
    body+='matrix S=matrix(syz(P)); matrix A=matrix(Q)*S; module MG=std(module(matrix(P))); matrix NF=reduce(module(A),MG);\n'
    body+='matrix H=lift(module(matrix(P)),module(A-NF)); ideal check=ideal(matrix(P)*H-A+NF);\n'+singular.emit('lift','size(check)')+'\n'
    body+=f'matrix M[1][{n}+ncols(S)]; int k; for(k=1;k<={n};k++){{M[1,k]=P[k];}} for(k=1;k<=ncols(S);k++){{M[1,{n}+k]=NF[1,k];}} matrix T=matrix(syz(module(M))); ideal ctl=ideal(M*T);\n'
    body+=singular.emit('syz_ok','size(ctl)')+'\n'
    body+=f'ring C={p},(y),dp; map ev=B,'+','.join(map(str,root))+';\n'
    body+='matrix K=ev(S); matrix L=ev(H); matrix Y=ev(T); matrix F=ev(Q); matrix H2[1]['+str(n)+']='+','.join(str(int(f(*root))) for f in hh)+'; matrix S1=H2*K-F*L;\n'
    body+=f'matrix zz[1][{n}+ncols(K)];int i; for(i=1;i<={n};i++){{zz[1,i]=F[1,i];}} for(i=1;i<=ncols(K);i++){{zz[1,{n}+i]=S1[1,i];}}\n'
    body+='ideal values=ideal(zz*Y); ideal checkroot=ideal(ev(M));\n'+singular.emit('root','size(checkroot)')+'\n'+singular.emit('n','size(values)')+'\n'
    out=singular.run(body,timeout=65,max_rss_gb=2)
    print(out.summary(),flush=True)
    if not out.ok:print(out.error_lines[:10]);raise SystemExit(3)
    print(out.values,flush=True);assert all(out.values[k]=='0' for k in ('lift','syz_ok','root'))


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--prime',type=int,default=65521)
    ap.add_argument('--seed',type=int,default=7811)
    ap.add_argument('--derivs',type=int,default=0)
    ap.add_argument('--psi',action='store_true')
    ap.add_argument('--rows',nargs='+',default=list(BASE))
    run(ap.parse_args())
