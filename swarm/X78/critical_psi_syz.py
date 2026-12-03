"""Reduce the two homogeneous parts of the differentiated tensor row against level five."""
import argparse
import sympy as sp
from critical_lift import Lift
from critical_psi import six_series,psi_rows
from critical_syzygy import BASE,source
from qslib import singular


def run(derivs=0,branch='diagonal',identity=False):
    m=Lift()
    base=m.evaluate(BASE)
    S=six_series(m,1)
    P,Q=S['W42']
    # Sigma=b L+(x²−hF+b²t²)M through order two. These L,M data suffice through t.
    L=(m.red(-2*m.field(P,0)),m.red(-2*(m.field(P,1)+m.field(Q,0))
       +m.dt*(6*S['W40'][0]+15*P)-6*(m.g['d']-m.g['c'])*S['W41'][0]))
    M=tuple(-3*f for f in S['W41'])
    sig=psi_rows(m,1)
    assert all(not m.red(z-m.g['b']*l-(m.g['x']**2-m.g['hF'])*f) for z,l,f in zip(sig,L,M))
    last=dict(base)
    for _ in range(derivs):
        last={k+'D':(m.field(p,0),m.red(m.field(q,0)+m.field(p,1))) for k,(p,q) in last.items()}
        base.update(last)
    union={**base,'L':L,'M':M}
    src,weights=source(union,branch)
    first,tail=src.split('matrix T=matrix(syz(I));')
    nb=len(base)
    gen=first+'ideal base=I[1..'+str(nb)+']; ideal other=I['+str(nb+1)+'..'+str(nb+2)+']; ideal GI=std(base);\n'
    gen+='short=0; ideal nf=reduce(other,GI);\n'
    gen+=singular.emit('size','size(nf)')+'\n'
    gen+='int i;for(i=1;i<=ncols(other);i++){print("NF "+string(i)+" "+string(reduce(other[i],GI)));};\n'
    gen+='matrix T=lift(base,other); matrix ctl=matrix(base)*T-matrix(other); ideal check=ideal(ctl);\n'
    gen+=singular.emit('verify','size(check)')+'\n'
    if identity:
        gen+='int a,b;for(a=1;a<=nrows(T);a++){for(b=1;b<=ncols(T);b++){if(T[a,b]!=0){print("MULT "+string(a)+" "+string(b)+" "+string(T[a,b]));}}}\n'
    coords={'axial':'(1+r)/(8*r),0,(1+r)/(64*r^2)','reflected':'0,(1+r)/8,0','diagonal':'1/8,1/8,0','generic':'(1+f)/(8*r),(r-f)/8,(1+f)*(1-r+f)/(64*r^2)'}[branch]
    gen+='ring C=(0,r,f),(v0),dp; short=0; map ep=B,'+coords+'; matrix K=ep(T);\n'
    gen+='int i,j;for(i=1;i<=nrows(K);i++){for(j=1;j<=ncols(K);j++){if(K[i,j]!=0){print("VAL "+string(i)+" "+string(j)+" "+string(K[i,j]));}}}\n'
    out=singular.run(gen,timeout=120,max_rss_gb=2)
    print(out.summary(),out.values,flush=True)
    print('\n'.join(l[:650] for l in out.output.splitlines() if l.startswith('NF ')),flush=True)
    if not out.ok:
        print(out.error_lines,flush=True);return
    if out.values['verify']!='0':
        return
    if identity:
        entries=[l for l in out.output.splitlines() if l.startswith('MULT ')]
        print('lift matrix nonzero entries',len(entries),'characters',sum(map(len,entries)),flush=True)
        from pathlib import Path
        filename=Path(__file__).resolve().parent/'critical_psi_multipliers.txt'
        filename.write_text('Ring Q(r)[U,V,z], r=d/c, z=cZ. Matrix column 1 gives L0, column 2 gives M0.\nRows '+str(list(base))+'\nWeights (all base rows, then L,M) '+str(weights)+'\n'+'\n'.join(entries)+'\n')
    sym={k:sp.Symbol(k) for k in m.r.names()}
    c,r,g,x=sp.symbols('c r g x')
    if branch=='diagonal':
        C=g/(r-1); F=r-1
    elif branch=='axial':
        C=g/r;F=r
    elif branch=='reflected':
        C=-g;F=-1
    else:
        C=c;F=g/c
    D=r*C
    U=(1+F)/(8*r);V=(r-F)/8;Z=U*(1-8*V)/(8*D)
    subs={**sym,'c':C,'C':1/C,'d':D,'D':1/D,'U':U,'V':V,'Z':Z}
    rhs=[]
    for w,(p,q) in zip(weights,union.values()):
        eq=0
        for e,v in q.terms():
            term=sp.Rational(int(v.numerator),int(v.denominator))
            for k,n in zip(m.r.names(),e):
                if n:term*=subs[k]**n
            eq+=term
        rhs.append(sp.factor(eq/C**w))
    rem=rhs[-2:]
    for line in out.output.splitlines():
        if line.startswith('VAL '):
            _,i,j,s=line.split(' ',3)
            a=sp.sympify(s.replace('^','**'),locals={'r':r,'f':F})
            rem[int(j)-1]-=a*rhs[int(i)-1]
    restored=[sp.factor(rem[i]*C**weights[-2+i]) for i in range(2)]
    sigma=sp.factor(sym['b']*restored[0]+(x*x-sym['hF'])*restored[1])
    for label,expr in zip(('L','M','Sigma'),[*restored,sigma]):
        text=str(expr)
        print(label,'first defect',text if len(text)<1200 else text[:300]+'... '+str(len(text))+' chars',flush=True)

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--derivs',type=int,default=0)
    ap.add_argument('--branch',choices=['diagonal','generic','axial','reflected'],default='diagonal')
    ap.add_argument('--identity',action='store_true')
    args=ap.parse_args();run(args.derivs,args.branch,args.identity)
