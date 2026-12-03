"""Specialize the differentiated mixed quartic on the two axial intersections."""
import ast
from pathlib import Path
import sympy as s
from critical_lift import Lift
from critical_psi import six_series,psi_rows
from critical_syzygy import BASE,source
from qslib import singular


def run():
    m=Lift();rows=m.evaluate(BASE); S=six_series(m,1); P,Q=S['W42']
    L=(m.red(-2*m.field(P,0)),m.red(-2*(m.field(P,1)+m.field(Q,0))+m.dt*(6*S['W40'][0]+15*P)-6*(m.g['d']-m.g['c'])*S['W41'][0]))
    M=tuple(-3*y for y in S['W41'])
    Sigma=psi_rows(m,1)
    assert all(not m.red(f-m.g['b']*l-(m.g['x']**2-m.g['hF'])*h) for f,l,h in zip(Sigma,L,M))
    rows.update(L=L,M=M)
    src,weights=source(rows)
    checked=Path(__file__).with_name('critical_psi_multipliers.txt').read_text().splitlines()
    assert ast.literal_eval(checked[1][5:])==list(BASE)
    assert ast.literal_eval(checked[2].split(') ',1)[1])==weights
    coeff={}
    for line in checked[3:]:
        _,i,j,eq=line.split(' ',3); coeff[int(i)-1,int(j)-1]=eq
    cmd=src.split('matrix T=matrix(syz(I));')[0]
    for j in range(2):
        tot='+'.join(f'I[{i+1}]*({v})' for (i,n),v in coeff.items() if n==j)
        cmd+=f'poly z{j}=I[{len(BASE)+j+1}]-({tot});\n'+singular.emit('checked'+str(j),'size(z'+str(j)+')')+'\n'
    res=singular.run(cmd,timeout=60,max_rss_gb=1)
    print(res.summary(),res.values,flush=True)
    if not res.ok:print(res.error_lines); raise SystemExit(3)
    assert all(res.values[k]=='0' for k in ('checked0','checked1'))
    c,ic,d,id_,x,U,V,Z,b=m.r.gens()[:9]
    r,h=s.symbols('r h')
    pu,pv,pz=s.symbols('U V z')
    for branch in ['axial','reflected']:
        sub=list(m.r.gens())
        if branch=='axial':
            sub[4:8]=[-6*d,(c+d)*id_/8,m.zero,(c+d)*id_**2/64]
            uc,vc,zc=(1+r)/(8*r),0,(1+r)/(64*r**2)
            C,D=h/r,h
        else:
            sub[4:8]=[-6*c,m.zero,(c+d)*ic/8,m.zero]
            uc,vc,zc=0,(1+r)/8,0
            C,D=h,r*h
        syms=[s.Symbol(k) for k in m.r.names()]
        subr=[C,1/C,D,1/D,0,0,0,0,*syms[8:]]
        def conv(f):
            res=0
            for e,v in m.red(f.compose(*sub)).terms():
                q=s.Rational(int(v.numerator),int(v.denominator))
                for v,n in zip(subr,e):
                    if n:q*=v**n
                res+=q
            return res
        qs=[s.factor(conv(v[1])/C**w) for w,v in zip(weights,rows.values())]
        rem=qs[-2:]
        for (i,j),v in coeff.items():
            e=s.sympify(v.replace('^','**'),locals={'r':r,'U':pu,'V':pv,'z':pz})
            sf=s.factor(e.subs({pu:uc,pv:vc,pz:zc}))
            rem[j]-=sf*qs[i]
        l,h0=(s.factor(rem[j]*C**weights[-2+j]) for j in range(2))
        ans=s.factor(s.Symbol('b')*l+(36*h**2-s.Symbol('hF'))*h0)
        print(branch,'L',l,'M',h0,'Sigma',ans,flush=True)


if __name__=='__main__':run()
