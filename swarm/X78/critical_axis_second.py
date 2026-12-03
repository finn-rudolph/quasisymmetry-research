"""Twice divide genuine syzygies by the curvature parameter at the axial crossing."""
import argparse
from fractions import Fraction
from collections import defaultdict
import sympy as sp
from critical_second import Two
from critical_syzygy import BASE
from qslib import singular


PROFILE=((),(('omF',1),),(('hF',1),('omG',1)),(('hF',1),),(('hFF',1),))
DEFICITS=(0,0,1,2,2)


def expression(p,m,profile=(),w=None):
    coeff=defaultdict(Fraction)
    weights=set()
    for e,q in p.terms():
        params=tuple((k,v) for k,v in zip(m.r.names()[8:],e[8:]) if v)
        assert params in PROFILE
        if params!=profile: continue
        weight=e[0]-e[1]+e[2]-e[3]+e[4]-e[7]
        weights.add(weight)
        coeff[e[2]-e[3],e[4],e[5],e[6],e[7]]+=Fraction(int(q.numerator),int(q.denominator))
    if not coeff:return '0',w
    assert len(weights)==1,weights
    if w is None:w=weights.pop()
    else: assert weights=={w},(w,weights)
    def textmon(ex):
        names=('r','X','U','V','z')
        return '*'.join((f'(1/{name}^{-e})' if e<0 else f'{name}^{e}') for e,name in zip(ex,names) if e) or '1'
    return '+'.join(f'({v})*{textmon(e)}' for e,v in coeff.items() if v),w


def basis_for(rows,m,branch,nf=False):
    body='ring B=(0,r),(U,V,z,X),dp; short=0;\n'
    p0=[]; p1=[[] for _ in PROFILE]; ws=[]
    for name,(p,q,h) in rows.items():
        P,w=expression(p,m)
        p0.append(P);ws.append(w)
        for j,prof in enumerate(PROFILE):
            Q,_=expression(q,m,prof,w+2-DEFICITS[j])
            p1[j].append(Q)
    n=len(rows); npr=len(PROFILE)
    body+='ideal P='+','.join(p0)+'; matrix S=matrix(syz(P));\n'
    body+='ideal ctl=ideal(matrix(P)*S);\n'+singular.emit('check1','size(ctl)')+'\n'
    body+=f'matrix Umat[{npr}][{n*npr}+ncols(S)]; int k;\n'
    body+='module G0=std(module(matrix(P)));\n'
    for j,v in enumerate(p1):
        body+=f'ideal Q{j}='+','.join(v)+f'; matrix A{j}=matrix(Q{j})*S; matrix N{j}=reduce(module(A{j}),G0);\n'
        body+=f'matrix H{j}=lift(module(matrix(P)),module(A{j}-N{j})); ideal ctl{j}=ideal(matrix(P)*H{j}-A{j}+N{j});\n'
        body+=singular.emit('lift'+str(j),'size(ctl'+str(j)+')')+'\n'
        body+=singular.emit('NF'+str(j),'size(ideal(N'+str(j)+'))')+'\n'
        body+=f'for(k=1;k<={n};k++){{Umat[{j+1},{j*n}+k]=P[k];}}\n'
        body+=f'for(k=1;k<=ncols(S);k++){{Umat[{j+1},{n*npr}+k]=N{j}[1,k];}}\n'
    if nf:
        out=singular.run(body,timeout=25,max_rss_gb=1)
        print(out.summary(),out.values,flush=True)
        if not out.ok: print(out.error_lines[:8]);raise SystemExit(3)
        return [],ws
    body+='matrix T=matrix(syz(module(Umat))); ideal ctl2=ideal(Umat*T);\n'+singular.emit('check2','size(ctl2)')+'\n'
    if branch=='axial': coords=['(1+r)/(8*r)','0','(1+r)/(64*r^2)','-6*r']
    else: coords=['0','(1+r)/8','0','-6']
    body+='ring C=(0,r),(y),dp; short=0; map ev=B,'+','.join(coords)+';\n'
    body+='matrix KK=ev(S); matrix TT=ev(T); ideal H=ideal(ev(Umat));\n'
    body+=singular.emit('root','size(H)')+'\n'
    body+=singular.emit('Scols','ncols(KK)')+'\n'+singular.emit('Tcols','ncols(TT)')+'\n'
    body+=f'matrix M[{(npr+1)*n}][ncols(TT)]; int i,j,k; for(i=1;i<={n*npr};i++){{for(j=1;j<=ncols(TT);j++){{M[i,j]=TT[i,j];}}}}\n'
    body+=f'for(i=1;i<={n};i++){{for(j=1;j<=ncols(TT);j++){{for(k=1;k<=ncols(KK);k++){{M[i+{npr*n},j]=M[i+{npr*n},j]+KK[i,k]*TT[{npr*n}+k,j];}}}}}}\n'
    for j in range(npr):
        body+=f'matrix MH{j}=ev(H{j}); for(i=1;i<={n};i++){{for(j=1;j<=ncols(TT);j++){{for(k=1;k<=ncols(KK);k++){{M[i+{n*j},j]=M[i+{n*j},j]-MH{j}[i,k]*TT[{n*npr}+k,j];}}}}}}\n'
    body+='for(i=1;i<=nrows(M);i++){for(j=1;j<=ncols(M);j++){if(M[i,j]!=0){print("VAL "+string(i)+" "+string(j)+" "+string(M[i,j]));}}}\n'
    out=singular.run(body,timeout=170,max_rss_gb=2)
    print(out.summary(),out.values,flush=True)
    if not out.ok: print(out.error_lines[:10]);raise SystemExit(3)
    assert all(out.values[k]=='0' for k in ('check1','check2','root',*[f'lift{j}' for j in range(npr)]))
    r=sp.Symbol('r')
    L=sp.zeros(int(out.values['Tcols']),(npr+1)*n)
    for s in out.output.splitlines():
        if s.startswith('VAL '):
            _,i,j,v=s.split(' ',3)
            L[int(j)-1,int(i)-1]=sp.sympify(v.replace('^','**'),locals={'r':r})
    DM,pivs=L.to_DM().rref(); RR=DM.to_Matrix()
    print('evaluated divided identities rank',len(pivs),flush=True)
    return [list(RR.row(i)) for i in range(len(pivs))],ws


def equations(names,branch,nf=False):
    m=Two()
    rows=m.second(names)
    forms,W=basis_for(rows,m,branch,nf)
    if nf:return []
    c,r=sp.symbols('c r')
    d=c*r
    if branch=='axial': x=-6*d; u=(1+r)/(8*r); v=0; z=(1+r)/(64*c*r**2)
    else: x=-6*c; u=0; v=(1+r)/8; z=0
    syms=[sp.Symbol(k) for k in m.r.names()]
    vals=[c,1/c,d,1/d,x,u,v,z,*syms[8:]]
    def ev(f):
        x=0
        for e,v in f.terms():
            y=sp.Rational(int(v.numerator),int(v.denominator))
            for h,k in zip(vals,e):
                if k:y*=h**k
            x+=y
        return sp.factor(x)
    q1=[ev(row[1])/c**(w+2) for w,row in zip(W,rows.values())]
    q2=[ev(row[2])/c**(w+4) for w,row in zip(W,rows.values())]
    o,h,og,hff=sp.symbols("omF hF omG hFF")
    terms=[v*k for k in (1,o,h*og/c,h/c**2,hff/c**2) for v in q1]+q2
    obs=[]
    for j,v in enumerate(forms):
        pol=sp.factor(sum(u*f for u,f in zip(v,terms) if u))
        if pol:
            print('equation',j,str(pol)[:470],flush=True)
            obs.append(pol)
    print('nonzero equations',len(obs),flush=True)
    return obs


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('branch',choices=['axial','reflected'])
    ap.add_argument('--rows',nargs='+',default=['H30','W30','W31','H40','H41','H42'])
    ap.add_argument('--audit-nf',action='store_true')
    args=ap.parse_args()
    equations(args.rows,args.branch,args.audit_nf)
