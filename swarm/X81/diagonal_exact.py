"""Characteristic-zero projection for a diagonal horizontal Jordan axis strain."""
import argparse
from fractions import Fraction as Q
from itertools import combinations
from flint import fmpq_mpoly_ctx,nmod_mpoly_ctx
from aligned_pure import build
from pure_resultant import norm,clean
from higher import setup

def geom(rows,names,p,special=None):
    newnames=[k for k in names if k!='ell' or special is None]
    raw,gs=setup(newnames,p);ctx=gs[0].context()
    if special is not None:
        dz=raw(special)
        geo=rows[0][-1].context().gens()
        R=rows[0][-1].context()
        den=Q(special).denominator;num=Q(special).numerator
        ell0=R.constant(num)/den
        rows=[(m,k,j,f.compose(ell0,*geo[1:])) for m,k,j,f in rows]
        rows=[(m,k,j,ctx.from_dict({e[1:]:c for e,c in f.terms()})) for m,k,j,f in rows if f]
    return newnames,rows

def reduced(names,rows,p,branch,special):
    names,rows=geom(rows,names,p,special)
    ctx=rows[0][-1].context();v=dict(zip(names,ctx.gens()))
    e=v.get('ell',ctx.constant(1));g=v['g']
    guard=[g]
    if special is None:
        guard+=[e,e-1]
        if branch=="axis":guard+=[3*e-1,3*e**2-2*e+3,5*e**2-2*e+1]
    if branch=='tilt':
        t=v['t'];guard.extend([t,e-t if special is None else ctx.constant(Q(special).numerator)/Q(special).denominator-t])
    def primitive(f):return clean(f,guard,p)
    rows=[(m,k,j,primitive(f)) for m,k,j,f in rows]
    if branch=='tilt':
        # The imaginary closure and low real closure have only one remaining affine profile.
        cols=[]
        for m,k,j,f in rows:
            if f.degrees()[names.index('s2')]:continue
            a=f.derivative('s1');b=f-a*v['s1']
            if a.derivative('s1'):continue
            cols.append((a,b))
        polys=[]
        for i,j in combinations(range(len(cols)),2):
            # Multiple anchors are needed on the specialization ell=1.
            if special is None and i:continue
            a,b=cols[i];c,d=cols[j]
            h=primitive(a*d-b*c)
            if h:polys.append(h)
        return names,polys,guard
    piv=[('s1',(4,'real',2)),('v1',(5,'real',2)),('s2',(6,'real',4)),('v2',(7,'real',4))]
    for z,tag in piv:
        i=names.index(z)
        candidates=sorted(rows,key=lambda r:(r[:3]!=tag,r[0]))
        chosen=None
        for m,k,j,f in candidates:
            if f.degrees()[i]!=1:continue
            den=f.derivative(z)
            left=clean(den,guard,p)
            if left.is_constant():
                chosen=(m,k,j,f,den);break
            # On a characteristic-zero special fibre, a univariate g factor with positive coefficients is a unit on g>0.
            if special is not None and not p and all(not de for n,de in zip(names,left.degrees()) if n!='g'):
                if all(c>0 for c in left.coeffs()) or all(c<0 for c in left.coeffs()):
                    guard.append(left);chosen=(m,k,j,f,den);break
        if chosen is None:
            print('no physical pivot',z,'remaining',len(rows),flush=True);continue
        m,k,j,f,den=chosen;num=v[z]*den-f
        print('pivot',z,'slot',m,k,j,'den',den.factor(),flush=True)
        def replace(pol):
            M=int(pol.degrees()[i])
            if not M:return pol
            parts=[{} for _ in range(M+1)]
            for exponent,c in pol.terms():
                a=exponent[i];parts[a][exponent[:i]+(0,)+exponent[i+1:]]=c
            return primitive(sum((ctx.from_dict(bucket)*num**a*den**(M-a) for a,bucket in enumerate(parts) if bucket),ctx.constant(0)))
        rows=[(m,k,j,H) for m,k,j,f in rows if (H:=replace(f))]
    return names,[f for m,k,j,f in rows],guard

def shrink(polys,src,dst,p):
    ctx= nmod_mpoly_ctx.get(tuple(dst),p) if p else fmpq_mpoly_ctx.get(tuple(dst))
    ix=[src.index(k) for k in dst]
    for f in polys:
        assert all(not a for n,a in zip(src,f.degrees()) if n not in dst)
        yield ctx.from_dict({tuple(e[i] for i in ix):c for e,c in f.terms()})

def solve(branch,p,special,limit):
    names,rows=build(6 if branch=='tilt' else 7,p,branch,'diagonal')
    names,fs,guards=reduced(names,rows,p,branch,special)
    dst=(['ell'] if special is None else [])+(['t','g'] if branch=='tilt' else ['g','v0'])
    fs=list(shrink(fs,names,dst,p))
    print('remaining',dst,[tuple(map(int,f.degrees())) for f in fs],flush=True)
    ell,g_or_t=fs[0].context().gens()[:2]
    if special is None:
        us=[*shrink(guards,names,dst,p)]
    else:
        us=list(shrink(guards,names,dst,p))
    projected=[];gcd0=None
    for i,j in combinations(range(len(fs)),2):
        if len(projected)>=limit:break
        H=clean(necessary_res(fs[i],fs[j],len(dst)-1),us,p)
        if not H:continue
        print('inner',i,j,'degrees',H.degrees(),'terms',len(H),flush=True)
        if special is not None:
            gcd0=H if gcd0 is None else norm(gcd0.gcd(H),p)
        else:
            for prev in projected[:2]:
                Z=clean(prenecessary_res(v,H,1),us+[ell+1],p)
                if not Z:continue
                gcd0=Z if gcd0 is None else norm(gcd0.gcd(Z),p)
                print('outer',Z.degrees()[0],'gcd',gcd0.degrees()[0],flush=True)
                if gcd0.is_constant():break
        if gcd0 is not None and gcd0.is_constant():
            print('PASS unit',flush=True);return True
        projected.append(H)
    print('UNFINISHED final gcd',gcd0.factor() if gcd0 is not None and gcd0.total_degree()<70 else 'large/none',flush=True)
    return False

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('branch',choices=['axis','tilt']);ap.add_argument('--prime',type=int,default=0)
    ap.add_argument('--ell',type=Q);ap.add_argument('--count',type=int,default=7)
    a=ap.parse_args()
    if not solve(a.branch,a.prime,a.ell,a.count):raise SystemExit(3)
