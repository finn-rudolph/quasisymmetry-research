# Last updated 2026-11-27 00:08 by X43
"""Multivariate resultants for the e-boundary in Bs/Bn; coefficient ring F_p[h0,g0]."""
import argparse, sys
from pathlib import Path
from flint import nmod_mpoly_ctx
from qslib import msolve
from inputs import digest

def elim_linear(P,Q,var):
    # lc(P)*^deg(Q) Q(-P0/lc(P)), retaining constant nonzero factors until primitive().
    coeff=groups(P,var)
    assert set(coeff) <= {0,1} and 1 in coeff
    c=coeff[1]; d=-coeff.get(0,C.constant(0)); qq=groups(Q,var); n=max(qq)
    return primitive(sum((q*d**i*c**(n-i) for i,q in qq.items()),C.constant(0)))

def groups(f,var):
    out={}
    j=C.names().index(var)
    for key,c in f.to_dict().items():
        ex=list(key); k=ex[j]; ex[j]=0
        out.setdefault(k,{})[tuple(ex)]=c
    return {k:C.from_dict(d) for k,d in out.items()}

def primitive(f):
    # Only remove pure base contents. Exceptional univariate m factors are retained.
    coeff={}
    for e,c in f.to_dict().items():
        coeff.setdefault(e[:4],{})[(0,0,0,0,*e[4:])]=c
    common=None
    for d in coeff.values():
        g=C.from_dict(d)
        common=g if common is None else common.gcd(g)
        if common.is_constant(): break
    if common and not common.is_constant() and track_base:
        base_contents.append(common)
    return f//common if common else f

def profile(f):
    return (f.degrees(),len(f))

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('src',type=Path);ap.add_argument('dest',type=Path);ap.add_argument('--p',type=int,default=65521)
    ap.add_argument('--sample',action='store_true');ap.add_argument('--disc',action='store_true')
    ap.add_argument('--track-base',action='store_true',help='save every discarded nonconstant base content')
    a=ap.parse_args()
    V=['x','b','y','m','h','g']; C=nmod_mpoly_ctx.get(V,a.p); x,b,y,m,h,g=C.gens()
    track_base=a.track_base; base_contents=[]
    inp=msolve.parse_input(a.src.read_text()); assert inp.report.ok
    print('SOURCE',digest(a.src),list(inp.variables),'sample',a.sample,flush=True)
    polys=[]
    for row in inp.polys[:23]:
        data={tuple(e[:4])+e[-2:]:int(c)%a.p for e,c in row.items()}
        f=C.from_dict(data)
        if a.sample: f=f.subs({'h':13,'g':11})
        polys.append(primitive(f))
    # c0,c1,c4 are independent conics over F_p(h,g,m). c5 and c26 are the cubics.
    P=polys[0]
    A,B,C1,C2=(elim_linear(P,polys[i],'b') for i in (1,3,4,22))
    print('b pivot',profile(groups(P,'b')[1]),'reduced', list(map(profile,[A,B,C1,C2])),flush=True)
    qa=groups(A,'x');qb=groups(B,'x')
    if max(qa)==1: F,H=A,B
    elif max(qb)==1: F,H=B,A
    else: F,H=primitive(qa[2]*B-qb[2]*A),A
    print('x pivot',profile(F),'x content',list(groups(F,'x')),flush=True)
    Q,S1,S2=(elim_linear(F,f,'x') for f in (H,C1,C2))
    print('after second elimination',list(map(profile,[Q,S1,S2])),flush=True)
    # Remove a common polynomial in (m,h,g) from each polynomial in y, accounting for it in the projections.
    def content(f):
        cs=list(groups(f,'y').values()); d=cs[0]
        for v in cs[1:]: d=d.gcd(v)
        return d
    qs,cs,ds=[content(f) for f in (Q,S1,S2)]
    first=primitive((Q//qs).resultant(S1//cs,'y')); print('res1',profile(first),flush=True)
    second=primitive((Q//qs).resultant(S2//ds,'y')); print('res2',profile(second),flush=True)
    common=primitive((qs*cs*first).gcd(qs*ds*second))
    a.dest.mkdir(parents=True,exist_ok=True)
    if a.track_base:
        # The second resultant is zero in this input. Invert every recorded factor so the
        # first resultant and its primitive version have the same geometric zero set.
        assert not second and first
        out=a.dest/'base_contents.txt'
        out.write_text('\n'.join(str(f) for f in base_contents)+'\n')
        print('BASE_CONTENTS',len(base_contents),[f.total_degree() for f in base_contents],digest(out),flush=True)
    factors=common.factor()[1]
    aux=C.constant(1)
    for factor,exponent in factors:
        if factor.degrees()[3]!=20: aux*=factor
    if not a.sample:
        out=a.dest/'aux.txt'; out.write_text(str(aux)); print('OTHER_RADICAL',profile(aux),digest(out),flush=True)
    print('FACTORS',[(profile(f),k) for f,k in factors],flush=True)
    for f,k in factors:
        print('ELIM_CANDIDATE',profile(f),k,flush=True)
        if f.degrees()[3]==20:
            file=a.dest/'e20.txt'; file.write_text(str(f));print('ELIM20',digest(file),flush=True)
            if a.disc:
                delta=f.discriminant('m')
                for fac,k in delta.factor()[1]:
                    print('DISCRIMINANT',fac.total_degree(),len(fac),k, str(fac) if len(fac)<20 else '',flush=True)
                file=a.dest/'disc.txt';file.write_text(str(delta));print('DISC',digest(file),flush=True)
            break
    else:
        print('No individual degree-20 factor; inspect decomposition before making a claim.',flush=True); sys.exit(3)
