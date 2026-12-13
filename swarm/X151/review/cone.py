"""Verify B from the curl rows. Work first in Q(n,t)[p] with denominators Z.
Compare every P4 coefficient and the P5 obstruction with the inputs of cone_cert.
"""
from curl import export, profiles, fmpq_mpoly_ctx
import sympy as s
def calc():
    names,rows=export(0)
    N='ni n p t Z W D E'.split()+profiles
    ring=fmpq_mpoly_ctx.get(N)
    a=dict(zip(N,ring.gens()))
    ni,n,p,t,Z,W,D,E,u=(a[k] for k in 'ni n p t Z W D E pp'.split())
    g=t*(t*t-4*n*n)*ni/8
    # W is 1/Z. Reduce to linear polynomials in p only at the end.
    F=p*p/2+3*t*t/8+n*n/2
    x=p*(4+(t*t-4*n*n)*W)/8
    def red(f):
        for q in [p*p-Z+t*t,Z*W-1,ni*n-1]:f=divmod(f,q)[1]
        return f
    dx=F*(x.derivative(N.index('p'))-2*p*W*W*x.derivative(N.index('W')))
    assert not red(dx-x*x-n*n*(1-g*g*W*W)-2*n*t*g*W)
    assert not red(p*F-Z*(p-x))
    a.update(nu=n,x=x,b20=(3-2*D-E-3*u)/6,b02=(-D-2*E-3*u)/6)
    jet=p
    for i in range(8):
        a['T'+str(i)]=t if not i else ring.constant(0)
        a['P'+str(i)]=jet
        jet=jet.derivative(N.index('p'))*F
    result={}
    for name in ('Q2','C32','Q3','C42'):
        row=rows[name]
        m=row.degrees()[names.index('k')]//2
        tmp={}
        for mon,c in row.to_dict().items():
            d=mon[names.index('k')]-mon[names.index('ki')]
            assert d%2==0 and d//2<=m
            y=tuple(0 if k in ('k','ki') else j for k,j in zip(names,mon))
            tmp.setdefault(d//2,{})[y]=c
        total=ring.constant(0)
        for j,z in tmp.items():
            y=row.context().from_dict(z)
            assert all(u<=0 or k in a for k,u in zip(names,y.degrees()))
            f=y.compose(*[a.get(k,ring.constant(0)) for k in names],ctx=ring)
            total+=red(g**(m-j)*(Z**j if j>=0 else W**(-j))*f)
        tmp={}
        for mon,c in red(total).to_dict().items():
            j=2*(mon[N.index('Z')]-mon[N.index('W')])+mon[N.index('p')]
            if name=='C42' and j<8:continue
            y=tuple(0 if k in ('Z','W','p') else j for k,j in zip(N,mon))
            tmp.setdefault(j,{})[y]=c
        result[name]={j:ring.from_dict(z) for j,z in tmp.items()}
    import cone_cert as B
    ref=B.cone(4)
    env=dict(D=B.D,E=B.E,I2=B.I,pp=B.u,b11=B.B,c30=B.c,c12=B.d,j2=B.j,I4=B.J,ni=1/B.n)
    for name,pieces in result.items():
        assert set(pieces)=={j for j in ref[name] if name!='C42' or j>=8}
        for j,y in pieces.items():
            f=s.sympify(str(y).replace('^','**'),locals=env)
            assert not s.expand(f-ref[name][j]),(name,j,str(s.expand(f-ref[name][j]))[:180])
        print(name,sorted(pieces),'all equal',flush=True)
    print('Riccati, speed and scaled rows verified')
if __name__=='__main__':calc()
