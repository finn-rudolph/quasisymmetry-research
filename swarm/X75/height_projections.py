"""Projection tests for the first three prolongations of Xi at fixed profiles.

Use X64's characteristic-zero universal polynomials. The partial degree is in
(a,u,v); the three excluded coordinates t,c,d are units on the phase chart.
Only coefficients near the highest partial degree of a resultant are assembled.
"""
from functools import lru_cache
from fractions import Fraction
from itertools import permutations, combinations
from math import comb
from pathlib import Path
import argparse
import json
import sys

from flint import fmpq_mpoly_ctx

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X64' / 'lane'))
from universal_r4 import universal
from r4_mod import Model, ROOT


MOVING = (1, 4, 5)


def degree_layers(poly, indices):
    layers = {}
    for ex, co in poly.terms():
        degree = sum(ex[i] for i in indices)
        layers.setdefault(degree, {})[ex] = co
    return {d: poly.context().from_dict(row) for d, row in layers.items()}


def sylvester_terms(f, g):
    """Signed products in the Sylvester determinant; f,g are low degree first."""
    m, n = len(f) - 1, len(g) - 1
    rows = []
    for row, count in ((f, n), (g, m)):
        for i in range(count):
            rows.append([None]*i + list(row) + [None]*(count-i-1))
    for perm in permutations(range(m+n)):
        terms = tuple(rows[i][j] for i, j in enumerate(perm))
        if None in terms:
            continue
        inversions = sum(perm[i]>perm[j] for j in range(m+n) for i in range(j))
        yield (-1)**inversions, terms


def leading_resultant(f, g, layers, ring):
    products = tuple(sylvester_terms(f, g))
    maxima = {idx: max(row) for idx, row in layers.items()}
    degree = max(sum(maxima[idx] for idx in term) for _, term in products)

    @lru_cache(None)
    def coefficient(term, d):
        if not term:
            return ring.constant(int(d == 0))
        bound = sum(maxima[idx] for idx in term)
        if d > bound or d < 0:
            return ring.constant(0)
        i, *rest = term
        return sum((p * coefficient(tuple(rest), d-e) for e, p in layers[i].items()
                    if e >= d-bound+maxima[i]), ring.constant(0))

    for d in range(degree, -1, -1):
        ans = sum((sign * coefficient(term, d) for sign, term in products), ring.constant(0))
        if ans:
            return d, ans
    raise ArithmeticError('zero resultant')


def line_top(rows, base, direction):
    """Total homogeneous top parts after the phase scaling and eta of weight 2."""
    ring = fmpq_mpoly_ctx.get(('s','eta'))
    s, eta = ring.gens()
    cache = {}
    def power(i, e):
        if (i,e) not in cache:
            cache[i,e] = (base[i] + s*direction[i])**e
        return cache[i,e]
    ans = []
    for row in rows:
        out = ring.constant(0)
        term_weights = []
        for j,p in enumerate(row):
            degree = max(sum(ex[:6]) for ex,_ in p.terms())
            term_weights.append(degree+2*j)
            for ex,co in p.terms():
                if sum(ex[:6]) != degree:
                    continue
                assert not any(ex[6:-1])
                term = eta**j*co
                for i in range(6):
                    term *= power(i,ex[i])
                out += term
        assert len(set(term_weights)) == 1
        assert out.degrees()[1] == len(row)-1
        ans.append(out)
    return ans


def separate_coefficients(poly):
    """Retain coefficients free of every lower constant and evaluate delta=1."""
    ring = fmpq_mpoly_ctx.get(('t','c','d'))
    coeffs = {}
    bad = set()
    for ex,co in poly.terms():
        key = tuple(ex[i] for i in MOVING)
        if any(ex[6:-1]):
            bad.add(key)
            continue
        spatial = (ex[0],ex[2],ex[3])
        store = coeffs.setdefault(key,{})
        store[spatial] = co + store.get(spatial, 0)
    return {key: ring.from_dict(d) for key,d in coeffs.items() if key not in bad}


def at_point_top(f, point):
    deg = max(sum(ex[:6]) for ex,_ in f.terms())
    ans = Fraction(0)
    for ex,co in f.terms():
        if sum(ex[:6]) != deg:
            continue
        assert not any(ex[6:-1])
        term = Fraction(int(co.p),int(co.q))
        for i,value in enumerate(point):
            term *= value**int(ex[i])
        ans += term
    return ans


def main():
    ring, rows = universal()
    state_degrees=[max(sum(ex[:6])+j for j,f in enumerate(row) for ex,co in f.terms()) for row in rows]
    print('universal total state degrees',state_degrees,flush=True)
    assert state_degrees==[14,18,22]
    indexed = [[(i,j) for j in range(len(r))] for i,r in enumerate(rows)]
    layers = {(i,j): degree_layers(p, MOVING) for i,r in enumerate(rows) for j,p in enumerate(r)}
    gcd = None
    degrees = []
    for i,j in ((0,1),(0,2),(1,2)):
        d, lead = leading_resultant(indexed[i],indexed[j],layers,ring)
        degrees.append(d)
        coeffs = separate_coefficients(lead)
        print('R',i+1,j+1,'partial degree',d,'terms',len(lead),
              'parameter-free coefficients',len(coeffs),flush=True)
        if coeffs:
            for key,c in coeffs.items():
                gcd = c if gcd is None else gcd.gcd(c)
            print('common content (delta=1)',gcd.factor(),flush=True)
        if (i,j)==(0,1):
            assert len(coeffs) == 11
            assert gcd == gcd.context().term(exp_vec=(14,14,14))
    base = (1,2,3,5,7,11)
    direction = (0,3,0,0,11,1)
    pol = line_top(rows,base,direction)
    q = [pol[i].resultant(pol[j],1) for i,j in ((0,1),(0,2),(1,2))]
    line_degrees = [int(v.degrees()[0]) for v in q]
    line_gcd = q[0].gcd(q[1]).gcd(q[2])
    print('top on line at fixed t,c,d',base,direction,'degrees',line_degrees,
          'gcd',line_gcd.factor(),flush=True)
    assert line_degrees == degrees == [14,17,20] and line_gcd.is_one()
    # The degree-four leading part of T has factor 184*t+400*(c-d).
    t,c = Fraction(1),Fraction(3)
    d = c+184*t/400
    fixed = (t,Fraction(2),c,d,Fraction(0),Fraction(7))
    zero = at_point_top(rows[0][2],fixed)
    slope = at_point_top(rows[0][2],fixed[:4]+(1,)+fixed[5:])-zero
    assert slope
    u = -zero/slope
    point = fixed[:4]+(u,)+fixed[5:]
    value = at_point_top(rows[1][2],point)
    print('infinite eta check: top A=0 at',point,'top D0=',value,flush=True)
    assert at_point_top(rows[0][2],point)==0 and value


def boundary_support(polys,p,i,first):
    """Nakayama test along each smooth universal boundary component."""
    from flint import nmod_poly
    z=nmod_poly([0,1],p)
    eta=i*z*z
    quarter=pow(4,-1,p)
    third=pow(3,-1,p)
    which=[('unbarred',2,eta-1,-(6+eta)*quarter),('barred',1,-eta-1,-(6-eta)*quarter)]
    if first:which.append(('zero sum',2,z*0-1,z*0+2*third))
    for name,var,w0,w1 in which:
        if not first:w1=0*z
        mats=[]
        for f in polys:
            # Fixed u=1 or v=1, a=h=0; w is the other velocity.
            r=[0*z for _ in range(3)]
            low=[0*z for _ in range(2)]
            for ex,co in f.terms():
                a,u,v,j,h=ex
                pw=ex[var]
                c=int(co)*z**j
                if h==1 and a==0:r[0]+=c*w0**pw
                if h:continue
                if a==0 and pw:r[1]+=c*pw*w0**(pw-1)
                target=2 if first else 1
                if 0<=target-a<=pw:
                    r[2]+=c*comb(pw,target-a)*w0**(pw-target+a)*w1**(target-a)
                for k in range(target):
                    if 0<=k-a<=pw:low[k]+=c*comb(pw,k-a)*w0**(pw-k+a)*w1**(k-a)
            assert not any(low)
            mats.append(r)
        gcd=z*0
        for x,y,k in combinations(mats,3):
            det=(x[0]*(y[1]*k[2]-y[2]*k[1])-x[1]*(y[0]*k[2]-y[2]*k[0])+x[2]*(y[0]*k[1]-y[1]*k[0]))
            gcd=gcd.gcd(det)
        print('residual-support test',name,'gcd factors',gcd.factor(),flush=True)
    # At the one omitted point of each affine conic parameterization use a
    # second coordinate chart, and use z=1 at the omitted point of the line.
    missing=[('unbarred',1,2,(0,0,1,0,0),-quarter),('barred',2,1,(0,1,0,0,0),-quarter)]
    if first:missing.append(('zero sum',2,3,(0,0,0,1,0),2*third))
    for name,var,fixed,point,der1 in missing:
        matrices=[]
        for f in polys:
            row=[0,0,0]
            for ex,c in f.terms():
                if any(e and not point[k] for k,e in enumerate(ex) if k not in (0,var,4)):continue
                a,w,h=ex[0],ex[var],ex[4]
                if (a,w,h)==(0,0,1):row[0]+=int(c)
                if (a,w,h)==(0,1,0):row[1]+=int(c)
                if h==0 and a+w==(2 if first else 1):
                    row[2]+=int(c)*(der1 if first else 0)**w
            matrices.append(row)
        out=0
        for x,y,k in combinations(matrices,3):
            out=(x[0]*(y[1]*k[2]-y[2]*k[1])-x[1]*(y[0]*k[2]-y[2]*k[0])+x[2]*(y[0]*k[1]-y[1]*k[0]))%p
            if out:break
        print('omitted chart point',name,point,'3-row minor',out,flush=True)


def projective(prime, n, first, hilbert, residual, support, full):
    """Homogenize velocity fibers before specializing the state scaling."""
    sys.path.insert(0,str(HERE.parents[1]))
    from qslib import singular
    data=json.loads((ROOT/'r4_exact.json').read_text())
    fast = {'g0':1,'gb0':1,'Q1':1,'Qb1':1,'J':2}
    for field,bound in [('Q2',2),('Qb2',2),('ImQQ3',3),('Xi',4)]:
        assert max(sum(e*fast.get(k,0) for k,e in mon) for num,den,mon in data[field])<=bound
    m=Model(p=prime,delta=1)
    def highest(p,bound):
        weight=lambda e:sum(e)+e[-1]
        assert max(weight(e) for e,c in p.terms()) == bound
        return m.ctx.from_dict({e:c for e,c in p.terms() if weight(e)==bound})
    if full:
        f=m.num0-13*m.ctx.term(exp_vec=m.den0)
    else:
        m.field = [highest(p,sum(m.M)+2+int(i==6)) for i,p in enumerate(m.field)]
        m.logfield = {i:m.field[i]//m.ctx.gen(i) for i in m.logfield}
        f=highest(m.num0,8+sum(m.den0))
    den=m.den0
    pol=[]
    names=('a','u','v','z','h')
    from flint import nmod_mpoly_ctx
    out=nmod_mpoly_ctx.get(names,modulus=prime)
    for j in range(n+1):
        co={}
        for e,c in f.terms():
            t,a,cc,d,u,v,z=e
            spatial=a+u+v+2*z
            assert spatial<=4+j
            key=(a,u,v,2*z,4+j-spatial)
            co[key]=co.get(key,0)+int(c)*pow(3,cc,prime)*pow(5,d,prime)
        pol.append(out.from_dict({e:c%prime for e,c in co.items()}))
        if j<n:f,den=m.prolong(f,den)
    pol=pol[first:]
    print('projective velocity family;', 'full sample' if full else 'ordinary top', 'p',prime,'orders',first,'to',n,'lengths',list(map(len,pol)),flush=True)
    if full:print('lower sample',m.params,'hFFF',13,flush=True)
    if support:boundary_support(pol,prime,m.i,first)
    # All coefficients are over Z[1/D], reduced modulo the indicated prime.
    # h=0 slices record directions at infinity separately.
    text=singular.ring(prime,names)+'\n'+singular.ideal(pol,variables=names,char=prime)+'\n'
    text+='ideal G=std(I);\n'+singular.emit('cone','dim(G)')+'\n'
    text+='ideal Ib=I,h; ideal B=std(Ib);\n'+singular.emit('boundary','dim(B)')+'\n'
    text+='ideal Ia=I,h-1; ideal A=std(Ia);\n'+singular.emit('affine','dim(A)')+'\n'
    if not full:
        text+='LIB "primdec.lib"; ideal R=radical(Ib);\n'+singular.emit('boundary_radical','R')+'\n'
    plane='a+2*u+v+3*z-7*h'
    text+='ideal Sl=I,'+plane+',u-1; ideal Gl=std(Sl);\n'+singular.emit('slice_length','vdim(Gl)')+'\n'
    text+='ideal Sb=Sl,h; ideal Gb=std(Sb);\n'+singular.emit('slice_boundary_length','vdim(Gb)')+'\n'
    text+='ideal Su=I,'+plane+',u; ideal Gu=std(Su);\n'+singular.emit('u_zero_cone_dimension','dim(Gu)')+'\n'
    if hilbert:
        i=m.i
        if first:
            text+=f'ideal U1=h,a^2,4*({i}*z^2-u*(u+v))-a*(7*u+v);\n'
            text+=f'ideal U2=h,a^2,4*({i}*z^2+v*(u+v))+a*(u+7*v);\n'
            text+='ideal U3=h,a^2,3*(u+v)-2*a; ideal U=intersect(U1,U2,U3);\n'
        else:
            text+=f'ideal U=h,a,({i}*z^2-u*(u+v))*({i}*z^2+v*(u+v));\n'
        text+='ideal Us=std(U); ideal remainder=reduce(I,Us);\n'
        text+=singular.emit('universal_contains_I','size(remainder)')+'\n'
        text+=singular.emit('hilb_all','hilb(G,2)')+'\n'+singular.emit('hilb_universal','hilb(Us,2)')+'\n'
        text+=singular.emit('hilb_h0','hilb(B,2)')+'\n'
        text+='ideal Ax=I,a-1; ideal Gax=std(Ax);\n'+singular.emit('a_axis_length','vdim(Gax)')+'\n'
        text+='ideal Ax0=Ax,h; ideal Gax0=std(Ax0);\n'+singular.emit('a_axis_h0_length','vdim(Gax0)')+'\n'
        if residual:
            text+='ideal E=quotient(I,U); ideal Er=radical(E);\n'+singular.emit('residual_support','Er')+'\n'
    result=singular.run(text,timeout=240,max_rss_gb=2)
    print(result.summary(),flush=True)
    if not result.ok:
        print('diagnostic only',result.error_lines[:3],result.raw_values,flush=True);raise SystemExit(3)
    print('cone, boundary cone, affine dimensions',result.values,flush=True)
    assert int(result.values['boundary'])<=int(result.values['cone'])
    if first and n==7 and not full:
        assert result.values['slice_length']=='10' and result.values['slice_boundary_length']=='10'
        assert result.values['u_zero_cone_dimension']=='0'
    if hilbert:
        assert result.values['universal_contains_I']=='0'
        def polynomial(s):
            coeffs=list(map(int,s.split(',')))
            d=sum(coeffs)
            return (d,d-sum(j*cf for j,cf in enumerate(coeffs)))
        print('projective Hilbert polynomials as (linear,constant)',
              {k:polynomial(result.values[k]) for k in ('hilb_all','hilb_universal','hilb_h0')},flush=True)


def velocity_boundary():
    """Full velocity-principal field and output through first order in a."""
    import sympy as sp
    t,c,d,a,u,v,j=sp.symbols('t c d a u v j',nonzero=True)
    data=json.loads((ROOT/'r4_exact.json').read_text())
    values=dict(K0=1,Kb0=1/t,g0=a,gb0=a/t,Q0=t*c,Qb0=d/t,Q1=t*c*u,Qb1=d*v/t,
            J=-sp.I*c*d*j,I=sp.I,u0=1,ub0=t,q0=1/(t*c),qb0=t/d)
    fast={'g0':1,'gb0':1,'Q1':1,'Qb1':1,'J':2}
    def raw(name,wt):
        ans=0
        for num,den,mon in data[name]:
            if sum(e*fast.get(k,0) for k,e in mon)!=wt:continue
            if sum(e for k,e in mon if k in ('g0','gb0'))>1:continue
            ans+=sp.Rational(num,den)*sp.prod(values.get(k,sp.Symbol(k))**e for k,e in mon)
        return sp.expand(ans)
    def trunc(f):
        poly=sp.Poly(f,a)
        return sp.factor(poly.nth(0))+a*sp.factor(poly.nth(1))
    q2=raw('Q2',2)/(t*c)
    qb2=raw('Qb2',2)*t/d
    xi=trunc(raw('Xi',4))
    du=trunc(q2-u*u)
    dv=trunc(qb2-v*v)
    dj=trunc((v*q2-u*qb2)/2+sp.I*raw('ImQQ3',3)/(c*d)-j*(u+v))
    for key,expr in [('du',du),('dv',dv),('dj',dj),('Xi',xi)]:print(key,expr,flush=True)

    # a=0 is invariant. Computations modulo a^2 therefore commute with D.
    field={t:-2*t*a,c:c*u,d:d*v,a:0,u:du,v:dv,j:dj}
    def D(f):return trunc(sp.expand(sum(f.diff(k)*x for k,x in field.items())))
    for spin in [u*(u+v),-v*(u+v)]:
        assert sp.simplify(xi.subs({a:0,j:spin}))==0
        assert sp.simplify((dj-D(spin)).subs({a:0,j:spin}))==0
    F=D(xi)
    print('DXi modulo a² =',F,flush=True)
    f0=F.subs(a,0)
    for var,root in [(j,u*(u+v)),(j,-v*(u+v)),(v,-u)]:
        slope=sp.factor(-F.diff(a).subs(var,root)/f0.diff(var).subs(var,root))
        # D(root+a*slope) needs only first-order derivatives of the rational slope.
        tangent=field[var]-sum((root+a*slope).diff(k)*x for k,x in field.items())
        tangent0=sp.factor(tangent.subs(a,0))
        tangent1=sp.factor(tangent.diff(a).subs(a,0))
        residue0=sp.factor(tangent0.subs(var,root))
        residue1=sp.factor((tangent1+slope*tangent0.diff(var)).subs(var,root))
        print('double section',var,'=',root,'+ a*',slope,'tangency',residue0,residue1,flush=True)
        assert residue0==residue1==0
    sys.path.insert(0,str(HERE.parents[1]))
    from qslib import singular
    # After a complex linear rescaling of z, eta=z^2 in rational formulas.
    script=singular.ring(0,('a','u','v','z','h'))+'\n'
    script+='ideal U1=h,a^2,4*(z^2-u*(u+v))-a*(7*u+v);\n'
    script+='ideal U2=h,a^2,4*(z^2+v*(u+v))+a*(u+7*v);\n'
    script+='ideal U3=h,a^2,3*(u+v)-2*a; ideal U=intersect(U1,U2,U3); ideal G=std(U);\n'
    script+='ideal R=h,a,(z^2-u*(u+v))*(z^2+v*(u+v)); ideal Gr=std(R);\n'
    script+=singular.emit('doubled','hilb(G,2)')+'\n'+singular.emit('reduced','hilb(Gr,2)')+'\n'
    result=singular.run(script,timeout=30,max_rss_gb=1)
    print(result.summary(),flush=True)
    if not result.ok:raise SystemExit(3)
    print('universal Hilbert numerators over Q',result.values,flush=True)
    assert tuple(map(int,result.value('doubled').split(',')))==(1,2,2,2,2,1,0)
    assert tuple(map(int,result.value('reduced').split(',')))==(1,1,1,1,0)


if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--projective',type=int,metavar='ORDER')
    parser.add_argument('--prime',type=int,default=65537)
    parser.add_argument('--first',type=int,choices=(0,1),default=0)
    parser.add_argument('--boundary-check',action='store_true')
    parser.add_argument('--hilbert',action='store_true')
    parser.add_argument('--residual',action='store_true')
    parser.add_argument('--support',action='store_true')
    parser.add_argument('--full',action='store_true')
    args=parser.parse_args()
    if args.boundary_check:velocity_boundary()
    elif args.projective is None:main()
    else:projective(args.prime,args.projective,args.first,args.hilbert,args.residual,args.support,args.full)
