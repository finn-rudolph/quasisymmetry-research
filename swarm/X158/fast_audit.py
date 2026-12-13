"""Free Taylor coefficients through six, using the complex disk exporter.

Build all equations before eliminating any coefficient. Generate both
oscillators by the integral of 1/V, then truncate the exponential series.
"""
from pathlib import Path
from math import factorial
from functools import lru_cache
import sys
from flint import fmpq_mpoly_ctx, fmpq

here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'X160'/'review'))
from disk import equations


def check(disk,rows):
    # zX, z(p-X), zT have free coefficients A or X_i, V_i, U_i.
    names = 'z A n h I2 I4 pp pp2 a b c d a3 b3 c3 d3 E'.split()
    names += [s+str(i) for s in 'XVU' for i in range(1,7)]
    names += [f'{l}{r-i}{i}' for r,l in enumerate('bce',2) for i in range(r+1)]
    ctx = fmpq_mpoly_ctx.get(names)
    g = dict(zip(names,ctx.gens()))
    def get(s):
        return [g[x] for x in s.split()]
    zero,one = ctx.constant(0),ctx.constant(1)
    z,A,n,h,I2,pp,a,b,c,d,E = get('z A n h I2 pp a b c d E')
    mod = z**7
    def cut(p):
        return p%mod
    def poly(s):
        return sum(g[s+str(i)]*z**i for i in range(1,7))
    def euler(p):
        return z*p.derivative(0)
    X = poly('X') + (A-g['X1'])*z
    V = one + poly('V')
    U = poly('U')
    # Angle n*integral(dz/V), centered at z=0.
    inv = one
    for _ in range(3):
        inv = cut(inv*(2-cut(V*inv)))
    assert cut(V*inv)==one
    angle = cut(n*inv.integral(0))
    assert cut(V*euler(angle)-n*z)==zero
    env = dict(X=X)
    for label,W in (('P',X+V), ('T',U)):
        for i in range(9):
            env[label+str(i)] = W
            W = cut(V*((i+1)*W-euler(W)))
    for m,ca,si in [(1,'a','b'),(2,'c','d'),(1,'a3','b3'),(3,'c3','d3')]:
        cs,ss,power=zero,zero,one
        for i in range(7):
            term=(-1)**(i//2)*power/factorial(i)
            if i%2:
                ss+=term
            else:
                cs+=term
            power=cut(m*angle*power)
        env[ca]=cs*g[ca]+ss*g[si]
        env[si]=cs*g[si]-ss*g[ca]
        assert not cut(V*euler(env[ca])-z*m*n*env[si])
        assert not cut(V*euler(env[si])+z*m*n*env[ca])
    # Build the full polynomial of residuals in the free Taylor data.
    @lru_cache(None)
    def product(tup):
        if not tup:
            return one
        return cut(product(tup[:-1])*env[tup[-1]])
    def coeffs(f):
        v=[{} for _ in range(7)]
        for m,t in f.to_dict().items():
            v[m[0]][(0,)+m[1:]]=t
        return [ctx.from_dict(q) for q in v]
    ric=V*(X-euler(X))-X**2-n**2*z**2*(1-z**4/16)+n*z**3*U/2
    pol={'R':coeffs(cut(ric))}
    for lab,degree in zip('QCMN',(4,5,5,7)):
        result=zero
        for m,rat in rows[lab].to_dict().items():
            ex={k:i for k,i in zip(disk.names,m) if i}
            K=ex.pop('k',0)-ex.pop('L',0)
            assert not K%2
            loss=degree-K-ex.get('X',0)
            jets=[]
            amp=one*rat*fmpq(-4)**(K//2)
            for k,i in ex.items():
                if k in env:
                    jets.extend([k]*i)
                    if k[0] in 'PT':
                        loss-=(int(k[1:])+1)*i
                else:
                    amp*=g[k]**i
            assert loss>=0,(lab,ex,loss)
            if loss<=6:
                result+=amp*cut(product(tuple(jets))*z**loss)
        pol[lab]=coeffs(result)
        print('free',lab,[len(r) for r in pol[lab]],flush=True)
        assert not any(result.derivative(names.index(k)) for k in ('a3','b3','c3','d3'))
    for k in pol:
        assert not pol[k][0]
    product.cache_clear()
    solved={}
    rel=[n*h-1]
    def red(f):
        for p in rel:
            f%=p
        return f
    def eq(k,i):
        return red(pol[k][i].compose(*(solved.get(x,P) for x,P in g.items())))
    def assign(name,value):
        args=[value if x==name else p for x,p in g.items()]
        for key,old in list(solved.items()):
            solved[key]=red(old.compose(*args))
        solved[name]=red(value)
    def solve(k,i,name,inverse=None):
        val=eq(k,i)
        slope=val.derivative(names.index(name))
        if inverse is None:
            assert slope and slope.is_constant()
            inverse=one/slope.leading_coefficient()
        assert red(inverse*slope)==one,(k,i,name,slope)
        assign(name,red(g[name]-val*inverse))
        assert not eq(k,i) and not solved[name].derivative(names.index(name))
        print('pivot',k,i,name,slope,'terms',len(solved[name]),flush=True)
    solve('N',1,'V1')
    assert not solved['V1']
    solve('R',2,'X2')
    solve('C',2,'U2')
    assert solved['X2']==-n**2-A**2 and not solved['U2']
    b20,b02,b11,c30,c21,c12=get('b20 b02 b11 c30 c21 c12')
    d0=2-4*b20+2*b02-pp
    P=n**2*(d0/2+3*b20-3*b02-3*one/4)+3*n*A*b11+(d0/2+2)*A**2
    D=2*A**2+n**2
    # Compare forms before using any profile relation.
    assert eq('Q',2)==-8*P/3
    multiplier=(832*n*I2+192*pp+1344*b20-960*b02+4)/45
    assert eq('N',2)==multiplier*P-32*D/5
    print('Q2=-8P/3, N2=-32(2A^2+n^2)/5+P times',multiplier,flush=True)
    rel.insert(0,A*A+n*n/2)
    assert red(P-(n*n*(d0-12*(b02-b20)-7)/4+3*n*A*b11))==zero
    # Real profiles and A/n pure imaginary.
    assign('pp',2*(E-b20)-12*E-5)
    assign('b11',zero)
    assign('b02',E+b20)
    solve('R',3,'X3')
    solve('Q',3,'V3')
    solve('M',3,'c30',-h**2/30)
    val=solved['c30']
    print('third-order profile',val,flush=True)
    assert val==c12-7*A*h*c21/5-6*E**2/5-13*E/5-47*one/60
    assign('c21',zero)
    solve('C',3,'U1',2*h**2)
    solve('N',3,'V2',-3*A*h**2/16)
    for i in range(4,7):
        solve('R',i,'X'+str(i))
        solve('Q',i,'V'+str(i))
        if i>4:
            solve('C',i,'U'+str(i))
    test=eq('N',5)-8*(eq('M',6)+A*eq('M',5))/5
    u=red(test)
    assert not any(u.derivative(names.index(k)) for k in ('U3','U4'))
    moving=u-u.subs(dict(a=0,b=0,c=0,d=0))
    profile=n*I2+3*b20+4*c12
    x=profile/200-19*E**2/125+89*E/1000+161*one/2000
    y=2*x+89*one/600-3*E/50
    assert moving==n*n*a*x+n*A*b*y-(n*n*c+n*A*d)/50
    rr=3648*E**3+2744*E**2-(120*E+110)*profile-1902*E-1315
    assert eq('C',4)==-n*A*rr/10
    print('free coefficients cancel, moving part',moving)
    assert (rr+200*(120*E+110)*x).subs(dict(E=fmpq(89,36)))==one*398483/27
    print('Fast comparison checked from the free Taylor coefficients')


if __name__=='__main__':
    try:
        check(*equations())
    except Exception:
        import traceback
        traceback.print_exc()
        sys.exit(3)
