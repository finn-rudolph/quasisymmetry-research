"""First obstruction on any ramified arc through the critical component crossing.

Take exact polynomial syzygies BEFORE evaluating at the residue point. The
only valuation division is by t. No choice of a first ordinary normal jet
or a ramification exponent is involved.
"""
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import argparse
from critical_lift import Lift
from critical_speed import ROWS
from qslib import singular
import sympy as sp

BASE=('H30','H31','H32','H33','W30','W31','H40','H41','H42','H43','H44')
SIX=('W40','W41','W42','H50','H51','H52','H53','H54','H55')

def source(rows,branch='diagonal',sample=False):
    p0=[];weights=[]
    for name,(p,q) in rows.items():
        ws={e[0]-e[1]+e[2]-e[3]-e[7] for e,co in p.terms()}
        assert len(ws)<=1,(name,ws)
        w=next(iter(ws)) if ws else 0
        weights.append(w)
        groups=defaultdict(Fraction)
        for e,co in p.terms():
            assert e[4]==0 and not any(e[8:])
            groups[e[2]-e[3],*e[5:8]]+=Fraction(int(co.numerator),int(co.denominator))
        poly='+'.join('('+str(v)+')*r^('+str(k[0])+')*U^'+str(k[1])+'*V^'+str(k[2])+'*z^'+str(k[3])
                      for k,v in groups.items() if v)
        p0.append(poly or '0')
    # Use inverses in the coefficient field, not negative monomial exponents.
    import re
    p0=[re.sub(r'r\^\(\-(\d+)\)',r'(1/r^\1)',f) for f in p0]
    body='ring B=(0,r,f),(U,V,z),dp; short=0;\n'
    body+='ideal I='+','.join(p0)+'; matrix T=matrix(syz(I));\n'
    body+='matrix ctl=matrix(I)*T; ideal ck=ideal(ctl);\n'
    body+=singular.emit('check','size(ck)')+'\n'
    # A second independent variable f=g/c parametrizes the generic component.
    if branch=='diagonal':coords=['1/8','1/8','0']
    elif branch=='axial':coords=['(1+r)/(8*r)','0','(1+r)/(64*r^2)']
    elif branch=='reflected':coords=['0','(1+r)/8','0']
    elif branch=='zero':coords=['1/(8*r)','r/8','(1-r)/(64*r^2)']
    else:coords=['(1+f)/(8*r)','(r-f)/8','(1+f)*(1-r+f)/(64*r^2)']
    body+='ring C=(0,r,f),(v0),dp; short=0; map ep=B,'+','.join(coords)+'; matrix K=ep(T); ideal P=ep(I);\n'
    body+=singular.emit('root','size(P)')+'\n'
    body+=singular.emit('nr','nrows(K)')+'\n'+singular.emit('nc','ncols(K)')+'\n'
    body+='int i,j; for(i=1;i<=nrows(K);i++){for(j=1;j<=ncols(K);j++){if(K[i,j]!=0){print("VAL "+string(i)+" "+string(j)+" "+string(K[i,j]));}}}\n'
    return body,weights

def compute(branch,six=False,derivs=0,psi=False):
    m=Lift();rows=m.evaluate(BASE+(SIX if six else ()))
    if psi:
        from critical_psi import psi_rows
        rows['Psi']=psi_rows(m,1)
    last=dict(rows)
    for _ in range(derivs):
        last={n+'D':(m.field(p,0),m.red(m.field(p,1)+m.field(q,0))) for n,(p,q) in last.items()}
        rows.update(last)
    body,weights=source(rows,branch)
    out=singular.run(body,timeout=140,max_rss_gb=2)
    print(out.summary(),flush=True)
    if not out.ok:print(out.error_lines[:5]);raise SystemExit(3)
    assert out.values['root']==out.values['check']=='0',out.values
    r,f=sp.symbols('r f')
    mat=sp.zeros(int(out.values['nc']),int(out.values['nr']))
    for line in out.output.splitlines():
        if line.startswith('VAL '):
            _,i,j,s=line.split(' ',3)
            mat[int(j)-1,int(i)-1]=sp.sympify(s.replace('^','**'),locals={'r':r,'f':f})
    reduced,pivots=mat.to_DM().rref()
    echelon=reduced.to_Matrix()
    syzes=[list(echelon.row(i)) for i in range(len(pivots))]
    print('syzygy evaluations',mat.shape,'rank',len(syzes),'rows',list(rows),flush=True)
    return m,rows,weights,syzes

def first(branch,six=False,derivs=0,psitest=False):
    m,rows,weights,syzes=compute(branch,six,derivs,psitest)
    c,r,g,x=sp.symbols('c r g x')
    syms={k:sp.Symbol(k) for k in m.r.names()}
    # r=d/c. g is the residue first integral (in particular g=d-c on the diagonal).
    if branch=='diagonal':C=g/(r-1);F=r-1
    elif branch=='axial':C=g/r;F=r
    elif branch=='reflected':C=-g;F=-1
    elif branch=='zero':C=c;F=0
    else:C=c;F=g/c
    D=r*C
    V=(r-F)/8;U=(1+F)/(8*r);Z=U*(1-8*V)/(8*D)
    subs={**syms,'c':C,'C':1/C,'d':D,'D':1/D,'x':x,'U':U,'V':V,'Z':Z}
    qs=[]
    for w,(p,q) in zip(weights,rows.values()):
        # Numerical coefficients are exact and the Laurent support is sparse.
        acc=0
        for e,cf in q.terms():
            term=sp.Rational(int(cf.numerator),int(cf.denominator))
            for k,n in zip(m.r.names(),e):
                if n:term*=subs[k]**n
            acc+=term
        qs.append(sp.factor(acc/C**w))
    obs=[]
    for i,syz in enumerate(syzes):
        total=sp.factor(sum(s.subs(sp.Symbol('f'),F)*q for s,q in zip(syz,qs) if s))
        if total!=0:
            obs.append(total)
            print('equation',i,'=',total if len(str(total))<850 else str(total)[:210]+' ...',flush=True)
    print('nonzero equations',len(obs),flush=True)
    return obs

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('branch',choices=['diagonal','axial','reflected','generic','zero'])
    ap.add_argument('--six',action='store_true');ap.add_argument('--psi',action='store_true')
    ap.add_argument('--derivs',type=int,default=0)
    aa=ap.parse_args()
    first(aa.branch,aa.six,aa.derivs,aa.psi)
