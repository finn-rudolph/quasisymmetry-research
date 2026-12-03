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
    print(out.summary(),flush=True)
    if not out.ok: print(out.error_lines[:10]);raise SystemExit(3)
    print(out.values,flush=True)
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
    C,ic,D,id_,x,U,V,Z,b=m.r.gens()[:9]
    sub=list(m.r.gens())
    if branch=='axial': sub[4:8]=[-6*D,(C+D)*id_/8,m.zero,(C+D)*id_**2/64]
    else: sub[4:8]=[-6*C,m.zero,(C+D)*ic/8,m.zero]
    # c and r=d/c are algebraically independent over the fixed profiles after
    # the first syzygies set x=-6d or -6c. Keep the profile monomials sparse.
    from sympy.polys.fields import field
    K,rr=field("r",sp.QQ)
    names=m.r.names()[8:]
    def atom(f,w,j):
        bkt=defaultdict(lambda:K.zero)
        for e,v in m.red(f.compose(*sub)).terms():
            de=int(e[2]-e[3])
            key=(int(e[0]-e[1]+de-w-2*j),tuple(map(int,e[8:])))
            bkt[key]+=K.domain.convert(sp.Rational(int(v.numerator),int(v.denominator)))*rr**de
        return dict(bkt)
    q1=[atom(q[1],w,1) for w,q in zip(W,rows.values())]
    q2=[atom(q[2],w,2) for w,q in zip(W,rows.values())]
    terms=[]
    for prof,delta in zip(PROFILE,DEFICITS):
        shift=[dict(prof).get(k,0) for k in names]
        for z in q1:terms.append({(de-delta,tuple(k+j for k,j in zip(ex,shift))):v for (de,ex),v in z.items()})
    terms.extend(q2)
    syms=[sp.Symbol(k) for k in names]
    obs=[]
    for j,vec in enumerate(forms):
        col=defaultdict(lambda:K.zero)
        for x,co in zip(vec,terms):
            if x==0:continue
            val=K.from_expr(x)
            for ex,y in co.items():col[ex]+=val*y
        col={k:v for k,v in col.items() if v}
        if not col:continue
        print('syzygy',j,'nonzero (position-weight,profile) coefficients',len(col),flush=True)
        for d in sorted({k[0] for k in col}):
            sup=[(ex,v) for (dd,ex),v in col.items() if dd==d]
            den=K.ring.one
            for ex,v in sup:den=den.lcm(v.denom)
            bypow=defaultdict(lambda:sp.Integer(0))
            for ex,v in sup:
                coeff=v.numer*den.exquo(v.denom)
                mon=sp.prod(z**n for z,n in zip(syms,ex))
                for (e,),x in coeff.terms(): bypow[e]+=K.domain.to_sympy(x)*mon
            for e,h in sorted(bypow.items()):
                pol=sp.factor(h)
                if pol and pol not in obs:
                    obs.append(pol)
                    print('profile equation',j,'c power',d,'r power',e,'=',str(pol)[:300],flush=True)
    print('nonzero profile equations',len(obs),flush=True)
    return obs


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('branch',choices=['axial','reflected'])
    ap.add_argument('--rows',nargs='+',default=['H30','W30','W31','H40','H41','H42'])
    ap.add_argument('--audit-nf',action='store_true')
    args=ap.parse_args()
    equations(args.rows,args.branch,args.audit_nf)
