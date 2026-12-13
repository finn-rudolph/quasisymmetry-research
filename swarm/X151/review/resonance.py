"""Direct check of the first fractional interactions in J using a polynomial parameter h."""
from curl import export, profiles, fmpq, fmpq_mpoly_ctx
def check(names,rows,b):
    g=fmpq(-1,4) if b==2 else fmpq(-1)
    R=fmpq_mpoly_ctx.get(['h','J','ni','nu','Xf','Vf','Uf','W','d']+profiles)
    e=dict(zip(R.names(),R.gens()))
    h,J,l,n,Xf,Vf,Uf,W,d=(e[v] for v in 'h J ni nu Xf Vf Uf W d'.split())
    w=5 if b==2 else 6
    def red(f):
        for rule in (h**(w+1),J*J+1,n*l-1):f=divmod(f,rule)[1]
        return f
    P=fmpq(5,6)
    if b==2:
        X=1+2*h*h+Xf*h**5
        U=1+P*h*h+h**3+Uf*h**5
        V=P*h*h+h**3/2+Vf*h**5
        e['j2']=R.constant(0)
        e['b20']=(-162*P*g*g-111*P*g-3*P-72*W*g-72*W+59*g*g+70*g+35)/72
        d=R.constant((g+fmpq(1,2))*P-(19*g+1)/2)
    else:
        X=R.constant(1)
        U=1+5*h**3+Uf*h**6
        V=6*h**3+Vf*h**6
    e.update(x=J*n*X,b11=R.constant(0),c03=e['c21'],I2=W*l)
    e['b02']=e['b20']-fmpq(1,2)-3*g
    e['pp']=2-4*e['b20']+2*e['b02']-d
    e['c30']=e['c12']+(58*g*g+8*g+1)/6
    Pj=J*n*V
    Tj=g*l*U
    for i in range(8):
        e['P'+str(i)]=Pj
        e['T'+str(i)]=Tj # here multiplied by h^b
        Pj=red(-J*n*(V-X)*h*Pj.derivative(0)/b)
        Tj=red(-J*n*(V-X)*(h*Tj.derivative(0)/b-Tj))
    def coefficient(f,p):
        return R.from_dict({(0,)+m[1:]:val for m,val in red(f).to_dict().items() if m[0]==p})
    Ric=-(V-X)*h*X.derivative(0)/b-X*X+1-n**4*h**(4*b)/g**2+2*h**b*U
    eq={'Ric':coefficient(Ric,w)}
    for name,z0 in zip('QCMN' if b==2 else 'QCM',(2,3,2,4)):
        tot=R.constant(0)
        for mon,c in rows[name].to_dict().items():
            power=mon[names.index('k')]-mon[names.index('ki')]
            assert power%2==0
            j=b*(z0-power-sum(d for d,v in zip(mon,names) if v.startswith('T')))
            assert j>=0
            if j>w:continue
            tmp=h**j*c*((l*l*g)**(power//2) if power>0 else (n*n/g)**(-power//2))
            for v,a in zip(names,mon):
                if a and v not in ('k','ki'):tmp=red(tmp*e[v]**a)
            tot+=tmp
        assert not coefficient(tot,3),(name,coefficient(tot,3))
        eq[name]=coefficient(tot,w)
    print('denominator',b, 'equations',eq,flush=True)
    def impose(nm,val):
        for k,v in eq.items():eq[k]=red(v.compose(*[val if var==nm else z for var,z in zip(R.names(),R.gens())]))
    if b==5:
        impose('Vf',(2*Uf-255)/5)
        assert not eq['Q'] and len(eq['C'].derivative(R.names().index('Uf')))==1
        impose('Uf',R.constant(fmpq(-585,4)))
        assert not eq['C'] and eq['M']==224
    else:
        impose('Xf',R.constant(-2))
        impose('Uf',R.constant(fmpq(-9,4)))
        impose('Vf',(288*W+19)/72)
        assert all(not eq[v] for v in ('Ric','Q','C'))
        assert eq['M'] and eq['N']
        assert not divmod(eq['M'],144*W-59)[1] and not divmod(eq['N'],432*W+623)[1]
    print('residuals',eq,flush=True)
if __name__=='__main__':
    names,rows=export(0)
    for b in (5,2):check(names,rows,b)
