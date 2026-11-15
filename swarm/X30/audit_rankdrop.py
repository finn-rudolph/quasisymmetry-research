"""Independent exact/modal audit of y=3,w=2 rank-drop certificate.

Recomputes pressure resultant by a Sylvester determinant, then assembles the
quadratic rows directly in F_101[x]/(R) using python-flint instead of the
producer's rational substitution and SymPy modular routines.
"""
import gzip,pickle,json,time,itertools
from pathlib import Path
import sympy as s
from flint import nmod_poly
start=time.time()
d=json.load(open('swarm/X30/runs/scope_rankdrop.json'))
q=json.load(open('swarm/X30/runs/scope_rankdrop_quadratic.json'))
x,p,nu,y,w,k2,T=s.symbols('x p nu y w k2 T')
R=s.sympify(d['R']);ps=s.sympify(d['pressure_formula']);prime=101
f,g=[s.fraction(s.sympify(v))[0] for v in d['compatibility']]
fc=s.Poly(f,p).all_coeffs();gc=s.Poly(g,p).all_coeffs()
assert len(fc)==len(gc)==3
Syl=s.Matrix([fc+[0],[0]+fc,gc+[0],[0]+gc])
res=s.factor(Syl.det(method='domain-ge'))
assert s.expand(res-s.sympify(d['resultant_p']))==0
lin=s.expand(gc[0]*f-fc[0]*g)
assert s.Poly(lin,p).degree()==1
assert s.cancel(-lin.coeff(p,0)/lin.coeff(p,1)-ps)==0
pn,pd=s.fraction(ps)
assert s.gcd(R,pd)==1
for ff in (f,g):
    assert s.rem(s.fraction(s.cancel(ff.subs(p,ps)))[0],R,x)==0
print('PASS exact Sylvester resultant, pressure formula, denominator guard and both pressure equations',flush=True)

def fp(expr):
    po=s.Poly(expr,x,domain=s.QQ)
    cc=[]
    for co in reversed(po.all_coeffs()):
        aa,bb=s.fraction(co)
        assert int(bb)%prime
        cc.append(int(aa)*pow(int(bb),-1,prime)%prime)
    return nmod_poly(cc,prime)

rm=fp(R);assert rm.degree()==12
rm=rm*pow(int(rm[rm.degree()]),-1,prime)
assert list(rm)==q['R_mod_ascending']
one=nmod_poly([1],prime);zero=nmod_poly([],prime)
def inverse(v):
    gg,a,b=v.xgcd(rm)
    assert gg==one,'denominator not invertible modulo R'
    return a%rm
def red_rational(expr):
    aa,bb=s.fraction(s.cancel(expr))
    return (fp(aa)*inverse(fp(bb)))%rm

pressure=red_rational(ps)
vals={y:nmod_poly([3],prime),w:nmod_poly([2],prime),p:pressure}
for name,value in d['substitutions'].items():
    # Evaluate a rational expression in x,p without symbolic pressure substitution.
    vv=s.sympify(value);an,ad=s.fraction(s.cancel(vv))
    ans=zero
    for (ex,ep),co in s.Poly(an,x,p,domain=s.QQ).terms():
        aa,bb=s.fraction(co);scalar=int(aa)*pow(int(bb),-1,prime)%prime
        ans=(ans+scalar*nmod_poly([0,1],prime).pow_mod(ex,rm)*pressure.pow_mod(ep,rm))%rm
    vals[s.Symbol(name)]=(ans*inverse(fp(ad)))%rm
raw=pickle.load(gzip.open(q['source'],'rb'))
variables=[nu,y,p,w,*s.symbols('c20 c2c c31 c33 J K'),k2,T]
rows=[]
for order,rr in raw['constraints']:
    for key,c in sorted(rr.items()):
        if key[2:]!=(2,2):continue
        if c.has(s.I):c=c/s.I
        numerator,den=s.fraction(s.cancel(c))
        assert len(s.Poly(den,nu,y).terms())==1
        terms=s.Poly(numerator,*variables,domain=s.QQ).terms()
        least=min(m[0] for m,co in terms)
        row=[zero,zero,zero]
        for powers,co in terms:
            assert (powers[0]-least)%2==0
            kk,tt=powers[-2:];assert kk+tt<=1
            col=0 if kk else (1 if tt else 2)
            aa,bb=s.fraction(co);scalar=int(aa)*pow(int(bb),-1,prime)%prime
            term=scalar*nmod_poly([0,1],prime).pow_mod((powers[0]-least)//2,rm)
            for var,ex in zip(variables[1:-2],powers[1:-2]):
                term=(term*vals[var].pow_mod(ex,rm))%rm
            row[col]=(row[col]+term)%rm
        rows.append(row)
assert len(rows)==3
for a,b in zip(rows,q['rows_mod_ascending']):
    for aa,bb in zip(a,b):assert list(aa)==bb
# Standard six-product determinant, separately written from producer loops.
a,b,c=rows[0];dd,e,ff=rows[1];g,h,i=rows[2]
det=(a*e*i+b*ff*g+c*dd*h-c*e*g-b*dd*i-a*ff*h)%rm
assert list(det)==q['det_mod_ascending']
inv=nmod_poly(q['inverse_mod_ascending'],prime)
assert (det*inv)%rm==one
print('PASS direct raw-row assembly, all9 modular entries, six-product determinant and inverse',flush=True)
out={'verified':True,'source':q['source'],'prime':prime,'R_degree_preserved':12,
     'arithmetic':'exact rational Sylvester determinant; independent python-flint finite-polynomial ring',
     'seconds':time.time()-start}
Path('swarm/X30/runs/audit_rankdrop.json').write_text(json.dumps(out,indent=2)+'\n')
print('COMPLETE seconds',out['seconds'],flush=True)
