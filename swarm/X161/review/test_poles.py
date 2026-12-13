"""Independent exact tests on four combinations from the Cartesian disk.

The auxiliary variable z is separate from the disk coordinates. Every
series variable is free until the corresponding coefficient is solved.
"""
import traceback
from functools import lru_cache
from flint import fmpq as Q, fmpq_mpoly_ctx
import disk

aux = ('z J G E d0 B A A0 F R S alpha small '
       'W1 W2 X1 X2 T1 T2 T U1 U2 V1 V2 u v eps').split()
names = aux+disk.names
ctx = fmpq_mpoly_ctx.get(names)
g = dict(zip(names,ctx.gens()))
z,J,G,E,d0,B,A,A0,F,R,S,alpha,small,W1,W2,X1,X2,T1,T2,T,U1,U2,V1,V2,u,v,eps = ctx.gens()[:len(aux)]
n,h,k,L = (g[a] for a in ('n','h','k','L'))
one,zero = ctx.constant(1),ctx.constant(0)
rules = []
def red(f):
    for d in rules+[n*h-1,J**2+1]:
        f %= d
    return f
def sub(f,**vals):
    return red(f.compose(*(vals.get(a,g[a]) for a in names)))
def coeff(f,var,i):
    for j in range(1,i+1):
        f = f.derivative(var)/j
    return f.subs({var:0})
def jet(f):
    return z*f.derivative('z')
def lift(f):
    return f.compose(*(g[a] for a in disk.names))
def monomials(f):
    for exp,t in f.to_dict().items():
        yield t,{s:j for s,j in zip(names,exp) if j}
def get_profiles():
    return dict(pp=2+2*E-2*g['b20']-d0,b02=g['b20']+E)

def steep(N):
    # q=p-jY. Retain the coefficient k^(2+5*alpha) in one symbolic step.
    rules.clear()
    signed = sub(N,**{'T'+str(i):J*(g['T'+str(i)]-g['P'+str(i)]) for i in range(6)})
    # Both affine inequalities are necessary for each surviving monomial.
    face = zero
    for t,ex in monomials(signed):
        w = ex.get('X',0)
        a = ex.get('k',0)-ex.get('L',0)
        for i in range(6):
            w += (i+1)*ex.get(f'P{i}',0)+(i-1)*ex.get(f'T{i}',0)
            a += 2*ex.get(f'T{i}',0)
        assert w<=5 and w+a<=7
        if (a,w)==(2,5):
            face += t*prod(g[s]**j for s,j in ex.items())
    vals = dict(**get_profiles(),X=alpha,k=one,L=one)
    pp,qq = 1+alpha, small
    for i in range(6):
        vals[f'P{i}'],vals[f'T{i}'] = pp,qq
        pp,qq = pp*alpha*(i+1),qq*(2+(i-1)*alpha)
    top = sub(face,**vals)
    moving = top-sub(top,**{s:zero for s in 'a b c d a3 b3 c3 d3'.split()})
    assert moving == -J*h*g['a']*alpha**2*(alpha-2)*(alpha+1)*(alpha+2)/5
    residual = sub(top,alpha=one*2,d0=one*39/4,small=one*5/96)
    assert residual == -Q(23328,5)
    print('steep N moving',moving,'residual',residual)
def prod(items):
    out = one
    for f in items:
        out = red(out*f)
    return out

def pull(poly,weight,bound,env,depth,scale=Q(1)):
    # The assigned weight bounds every term before any jet substitution.
    @lru_cache(None)
    def block(seq):
        if not seq:
            return one
        return red(block(seq[1:])*env.get(seq[0],g[seq[0]]))
    total = zero
    for t,ex in monomials(poly):
        loss = bound-sum(j*weight.get(s,0) for s,j in ex.items())
        assert loss>=0
        if loss>depth:
            continue
        kexp = ex.get('k',0)-ex.get('L',0)
        assert kexp%2==0
        seq = tuple(s for s,j in ex.items() for _ in range(j))
        total += t*scale**(-kexp//2)*z**loss*block(seq)
    block.cache_clear()
    return red(total)
def solve(eqs,key,name):
    f = eqs[key]
    pivot = f.derivative(name)
    assert pivot
    for a in [one,n,h,n**2,h**2,J,T]:
        c = red(a*pivot)
        if c and c.is_constant():
            val = red(g[name]-a*f/c)
            assert not val.derivative(name)
            for label,q in eqs.items():
                if q.derivative(name):
                    eqs[label] = sub(q,**{name:val})
            assert not eqs[key]
            return val
    raise AssertionError((key,name,pivot))

def linear(rows,y2):
    rules[:]=[z**3]
    wt = dict(k=1,L=-1,X=1)
    X = 1+X1*z+X2*z*z
    V = 1+V1*z+V2*z*z
    U = U1*z+U2*z*z
    vals = dict(X=X,k=one,L=one,**get_profiles())
    a,b,c,d = (g[s] for s in 'abcd')
    # Direct expansion in the elapsed arclength.
    ell = -z+V1*z*z/2
    for co,si,m in [('a','b',1),('c','d',2)]:
        cs,sn = 1-(m*n*z)**2/2,m*n*ell
        vals[co],vals[si] = cs*g[co]-sn*g[si],cs*g[si]+sn*g[co]
    pp,yy = X+V,U
    for i in range(6):
        wt[f'P{i}']=wt[f'T{i}']=i+1
        vals[f'P{i}'],vals[f'T{i}']=pp,yy
        pp,yy = [red(V*((i+1)*w-jet(w))) for w in (pp,yy)]
    B11=g['b11']
    top=8+80*y2
    replacements=dict(pp=2+2*E-2*g['b20']-top,b02=g['b20']+E,
                      c21=-(12*E-top+2)*B11/4)
    # First impose the profile conditions in the whole polynomials.
    eq = {s:pull(sub(rows[s],**replacements),wt,w,vals,2,y2)
          for s,w in zip('QCMN',(4,5,4,7))}
    eq['R']=red(V*(X-jet(X))-X*X-n*n*z*z)
    f = {s+str(i):coeff(y,'z',i) for s,y in eq.items() for i in range(3)}
    solve(f,'M0','c30')
    for i in ('1','2'):
        for key,var in zip('RQC','VXU'):
            solve(f,key+i,var+i)
    m1 = red((f['N1']+4*f['M1']/(15*y2))*h)
    assert m1 and m1==B11*m1.derivative('b11') and m1.derivative('b11').is_constant()
    f = {k:sub(y,b11=zero) for k,y in f.items()}
    f['first']=red(n*n*f['M1'].derivative('a'))
    assert red(f['first']*a)==red(n*n*f['M1'])
    solve(f,'first','c12')
    f['second']=red(n*f['M2'].derivative('b'))
    moving = red(n*(f['M2']-sub(f['M2'],a=zero,b=zero,c=zero,d=zero)))
    assert moving==f['second']*b+4*d and f['second'].derivative('E')==4
    fixed = solve(f,'second','E')
    rest = red(h*h*(f['N2']+2*f['M2']/(5*y2)))
    print('linear',y2,'first',m1,'E',fixed,'remainder',rest)
    assert rest==(Q(1056,25) if y2<0 else Q(242186048,87875))

def build():
    return {s:lift(f) for s,f in disk.combinations(disk.disk()).items()}

if __name__=='__main__':
    try:
        data = build()
        steep(data['N'])
        for y2 in [Q(-1,9),Q(5,583)]:
            linear(data,y2)
        print('PASS')
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
