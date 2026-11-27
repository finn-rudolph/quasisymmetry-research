# Last updated 2026-11-27 06:07 by X43
"""Bound the new Bn residual by evaluating one relative conormal minor on the thin graph."""
import itertools
import sys
from collections import Counter
from pathlib import Path

from flint import (fmpz_mod_poly_ctx, fq_default_ctx, fq_default_poly_ctx, nmod_mat,
                   nmod_mpoly, nmod_mpoly_ctx, nmod_poly)
from qslib import msolve, singular
from inputs import digest

p=65521
thick, thin, dest=map(Path,sys.argv[1:4])
dest.mkdir(exist_ok=True,parents=True)
native=msolve.parse_input(thin.read_text())
assert native.report.ok and native.char==p
jets=['a2','a3','sig']
variables=[*jets,'zg','g0']
assert set(native.variables)==set(variables+['h0'])

def polynomial(row, names):
    return '+'.join(str(c)+''.join(f'*{v}^{i}' for v,i in zip(names,e) if i)
                    for e,c in row.items() if c) or '0'

def extract(r,prefix):
    return [s[len(prefix):] for s in r.output.splitlines() if s.startswith(prefix)]

rows=[polynomial(row,native.variables) for row in native.polys]
code=f'ring r=({p},h0),({",".join(variables)}),lp; option(redSB);ideal J={",".join(rows)};'
code+='ideal G=std(J); print("POLY_BASIS "+string(G));'
r=singular.run(code,timeout=40,max_rss_gb=1.2)
assert r.ok,r.reason
basis,=extract(r,'POLY_BASIS ')
assert '/' not in basis
names=variables+['h0']
ring=nmod_mpoly_ctx.get(names,p)
x=ring.gens()
basis_rows=[nmod_mpoly(row,ctx=ring) for row in basis.split(',')]
assert len(basis_rows)==5
B=nmod_mpoly_ctx.get(['h0','g0'],p); h,g=B.gens()
def to_base(f):
    return B.from_dict({(e[-1],e[-2]):v for e,v in f.to_dict().items()})
den={}; num={}; eliminant=None
for row in basis_rows:
    terms=row.to_dict()
    active=[j for j in range(4) if any(e[j] for e in terms)]
    if not active:
        eliminant=to_base(row)
        continue
    j,=active
    assert all(e[j]<=1 for e in terms)
    den[variables[j]]=B.from_dict({(e[-1],e[-2]):v for e,v in terms.items() if e[j]})
    num[variables[j]]=B.from_dict({(e[-1],e[-2]):-int(v) for e,v in terms.items() if not e[j]})
assert eliminant is not None and eliminant.degrees()[1]==7 and set(den)==set(variables[:4])
graph_file=dest/'bn_graph.txt';graph_file.write_text(basis+'\n')
piv=B.constant(1)
for d in den.values():
    assert d.degrees()[1]==0
    piv*=d
assert piv(2163,6) and eliminant(2163,6)==0
print('THIN',digest(thin),'GRAPH',digest(graph_file),'ELIM',eliminant.total_degree(),
      'PIVOTS', [(v,d.total_degree()) for v,d in den.items()],flush=True)
# Check the actual mp=0 ideal equals the graph after inverting the graph pivots.
old=msolve.read_answer(str(thin)+'.out','g2')
assert old.ok
main=f'ring r={p},({",".join(native.variables)}),(dp(4),dp(2));'
main+=f'poly u={piv};ideal J={",".join(old.basis)};ideal K={basis};attrib(J,"isSB",1);'
main+='int i;int j;poly R;for(i=1;i<=size(K);i++){R=reduce(K[i],J); for(j=0;j<=3 && R!=0;j++){R=reduce(u*R,J);} print("WITNESS "+string(i)+" "+string(R==0)+" "+string(j));}'
r=singular.run(main,timeout=90,max_rss_gb=2)
witnesses=extract(r,'WITNESS ')
print('NATIVE_GRAPH',r.ok,r.reason,witnesses,'sec',round(r.seconds,2),flush=True)
if not r.ok:
    print(r.output[-400:])
assert r.ok and len(witnesses)==5
print('EQUAL_ON_PIVOT_OPEN',all(x.split()[1]=='1' for x in witnesses),flush=True)
inp=msolve.parse_input(thick.read_text())
assert inp.report.ok and inp.char==p
V=list(inp.variables); indices={v:V.index(v) for v in V}
row_jets=jets+['mp','n']
columns=row_jets+['h0','g0']
target=jets+['h0','g0']
D=nmod_mpoly_ctx.get(target,p)
jac=[]
for row in inp.polys:
    if any(e[indices['zg']] for e in row) or all(e[indices['n']]>=2 for e in row):
        continue
    entries=[]
    for col in columns:
        dd={}
        for e,value in row.items():
            power=e[indices[col]]
            if not power or e[indices['n']]!=int(col=='n') or e[indices['mp']]!=int(col=='mp'):
                continue
            ex=tuple(e[indices[v]]-int(col==v) for v in target)
            dd[ex]=(dd.get(ex,0)+int(value)*power)%p
        entries.append(D.from_dict(dd))
    jac.append(entries)
assert len(jac)==23
point_h,point_g=2163,6
coords=[int(num[v](point_h,point_g))*pow(int(den[v](point_h,point_g)),-1,p)%p for v in jets]
point=coords+[point_h,point_g]
values=[[int(f(*point)) for f in row[:5]] for row in jac]
chosen=next(combo for combo in itertools.combinations(range(23),5)
            if nmod_mat([values[i] for i in combo],p).det())
print('THICK',digest(thick),'RELATIVE_MINOR_ROWS',chosen,'SAMPLE_JETS',coords,flush=True)
# Clear a common denominator across all five entries of each row.
def substitute(row):
    caps=tuple(max(f.degrees()[i] for f in row) for i in range(3))
    powers=[[[a**i for i in range(int(cap)+1)] for a in [num[v],den[v]]]
            for v,cap in zip(jets,caps)]
    result=[]
    for f in row:
        value=B.constant(0)
        for ex,c in f.to_dict().items():
            term=int(c)*h**ex[-2]*g**ex[-1]
            for i,a in enumerate(ex[:3]):
                term*=powers[i][0][a]*powers[i][1][caps[i]-a]
            value+=term
        result.append(value)
    return result

M=[substitute(jac[i][:5]) for i in chosen]

def det(m):
    # Five columns, fraction-free, and remove the zero branches from expansion.
    if len(m)==1:
        return m[0][0]
    s=B.constant(0)
    for j,f in enumerate(m[0]):
        if f:
            cofactor=det([row[:j]+row[j+1:] for row in m[1:]])
            s+=(-1 if j%2 else 1)*f*cofactor
    return s

minor=det(M)
assert minor(point_h,point_g)
minor_path=dest/'bn_minor.txt'; minor_path.write_text(str(minor)+'\n')
print('MINOR', minor.total_degree(),len(minor),digest(minor_path),flush=True)
assert minor.gcd(eliminant).total_degree()==0
# Remove harmless h-only contents from the projection and use both h,g
# in the residual calculation. The exact minor itself is kept in scratch.
raw=eliminant.resultant(minor,'g0')
print('H_BOUND',raw.total_degree(),len(raw),flush=True)
raw_path=dest/'bn_minorbnd.txt'; raw_path.write_text(str(raw)+'\n')
print('H_BOUND SHA256',digest(raw_path),flush=True)
def as_univariate(f):
    assert f.degrees()[1]==0
    coeff=f.to_dict()
    return nmod_poly([coeff.get((i,0),0) for i in range(f.degrees()[0]+1)],p)

piv_factors=as_univariate(piv).factor()[1]
from_projection=as_univariate(raw).factor()[1]
kept=[(f,k) for f,k in from_projection if f.gcd(as_univariate(piv)).degree()==0]
print('PIVOT_SUPPORT',[(f.degree(),k) for f,k in piv_factors],flush=True)
print('RESIDUAL_FACTORS',[(f.degree(),k) for f,k in kept],
      'distinct h bound',sum(f.degree() for f,_ in kept),flush=True)

def powers(value,count,field):
    result=[field.one()]
    for _ in range(count):
        result.append(result[-1]*value)
    return result

def rank(rows,field):
    basis={}
    for row in rows:
        row=list(row)
        for j in range(len(row)):
            if row[j].is_zero():
                continue
            if j not in basis:
                value=row[j]
                basis[j]=[entry/value for entry in row]
                break
            value=row[j]
            row=[entry-value*pivot for entry,pivot in zip(row,basis[j])]
    return len(basis)

profiles=Counter()
for factor,multiplicity in kept:
    assert multiplicity==1
    field=fq_default_ctx(modulus=fmpz_mod_poly_ctx(p)(list(map(int,factor.coeffs()))),var='u')
    polynomials=fq_default_poly_ctx(field)
    alpha=field.gen()
    hp=powers(alpha,max(eliminant.degrees()[0],minor.degrees()[0]),field)
    def substitute_h(poly):
        values=[field.zero() for _ in range(poly.degrees()[1]+1)]
        for (h_power,g_power),coefficient in poly.to_dict().items():
            values[g_power]+=int(coefficient)*hp[h_power]
        return polynomials(values)
    common=substitute_h(eliminant).gcd(substitute_h(minor))
    assert common.degree()==1
    beta=-common[0]/common[1]
    def at_base(poly):
        return substitute_h(poly)(beta)
    coordinates=[at_base(num[v])/at_base(den[v]) for v in jets]+[alpha,beta]
    caps=[max(f.degrees()[i] for row in jac for f in row) for i in range(5)]
    power_tables=[powers(x,k,field) for x,k in zip(coordinates,caps)]
    def at_point(poly):
        value=field.zero()
        for ex,c in poly.to_dict().items():
            term=field(int(c))
            for table,i in zip(power_tables,ex):
                term*=table[i]
            value+=term
        return value
    matrix=[[at_point(f) for f in row] for row in jac]
    relative=(rank([row[:4] for row in matrix],field),rank([row[:5] for row in matrix],field))
    absolute=(rank([row[:4]+row[5:] for row in matrix],field),rank(matrix,field))
    ranks=relative+absolute
    profiles[ranks]+=factor.degree()
    print('FIBRE',factor.degree(),'RANKS',ranks,flush=True)
print('GEOMETRIC_COUNTS',dict(sorted(profiles.items())),flush=True)

if '--pivot-fibres' not in sys.argv[4:]:
    sys.exit(0)
code=f'ring r={p},({",".join(native.variables)}),(dp(4),dp(2));ideal J={",".join(old.basis)};attrib(J,"isSB",1);'
code+=f'ideal A=quotient(J,ideal({piv}));print("REGULAR "+string(size(reduce(A,J))==0));'
test=singular.run(code,timeout=90,max_rss_gb=2)
print('PIVOT_TORSION',test.ok,test.reason,round(test.seconds,2),extract(test,'REGULAR '),flush=True)
if not test.ok:
    print(test.output[-320:])
profiles={}
for factor,_ in piv_factors:
    degree=factor.degree()
    if degree==1:
        value=-int(factor[0])*pow(int(factor[1]),-1,p)%p
        if value==0:
            continue
        head=f'ring r={p},({",".join(variables)}),dp;poly h0={value};'
    else:
        poly=str(factor).replace('x','h0')
        head=f'ring r=({p},h0),({",".join(variables)}),dp;minpoly={poly};'
    code=head+f'option(redSB);ideal J={",".join(old.basis)};ideal G=std(J);'
    code+='print("DIM "+string(dim(G)));print("LENGTH "+string(vdim(G)));'
    code+='if(dim(G)==0){'
    code+='matrix M[9][5]='+','.join(str(f) for row in jac[:9] for f in row[:5])+';'
    code+='for(int i=1;i<=9;i++){for(int j=1;j<=5;j++){M[i,j]=reduce(M[i,j],G);}}'
    code+='ideal E=std(G+minor(M,5));print("FAIL_LENGTH "+string(vdim(E)));}'
    test=singular.run(code,timeout=60,max_rss_gb=2)
    print('PIVOT_FIBRE',str(factor),test.ok,test.reason,round(test.seconds,2),
          extract(test,'DIM '),extract(test,'LENGTH '),extract(test,'FAIL_LENGTH '),flush=True)
    if not test.ok:
        print(test.output[-300:])
        continue
    dim,=map(int,extract(test,'DIM '))
    if dim==0:
        length,=map(int,extract(test,'LENGTH ')); bad,=map(int,extract(test,'FAIL_LENGTH '))
        profiles[str(factor)]=(degree*length,degree*bad)
    elif dim==-1:
        profiles[str(factor)]=(0,0)
    else:
        print('POSITIVE_DIMENSION',factor,flush=True)
print('PIVOT_GEOMETRIC_LENGTH',tuple(map(sum,zip(*profiles.values()))),'from',len(profiles),'factors',flush=True)
