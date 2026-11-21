# Last updated 2026-11-21 15:46 by X38 (Codex)
"""Read completed cluster curves/resultants, factor and classify exact fibres.

Only local scratch/evidence below X38 is written. Run through swarm/sw run X38.
The factor stage never recomputes a bivariate resultant.
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import resource
import time
import numpy as np
from flint import nmod_poly,fmpz_mod_poly_ctx,fq_default_ctx,fq_default_poly_ctx
import closure
import probe

BASE=Path('swarm/X38/work/cluster_copy')
ORDERS=('degasc','degasc_rev','degasc_r7')
T0=time.time()
def log(event,**data):print(event,json.dumps(dict(elapsed=round(time.time()-T0,3),**data),sort_keys=True),flush=True)
def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def write(path,obj):
    path=Path(path);assert path.resolve().is_relative_to(Path('swarm/X38').resolve())
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text('Last updated %s by X38 (Codex)\n'%probe.stamp()+json.dumps(obj,sort_keys=True)+'\n')
def read(path):return json.loads(Path(path).read_text().split('\n',1)[1])
def coeffs(f):return [int(x) for x in f.coeffs()]

def provenance(P):
    hashes=dict(line.split()[::-1] for line in (BASE/'sha256.txt').read_text().splitlines() if line.strip())
    merge=Path('rounds/R9/cluster_out/X38_plane_closure/log_%d.txt'%(29972482 if P==2147483647 else 29972488)).read_text()
    meta=[];actual={}
    for rel in [str(P)+'/closure.npz']+[str(P)+'/'+o+'/D.npz' for o in ORDERS]:
        h=sha(BASE/rel);assert h==hashes[rel];actual[rel]=h
        if rel.endswith('/D.npz'):
            assert 'sha256 '+h in merge
            m=read((BASE/rel).parent/'global_identity.txt')
            assert m['P']==P and m['D_sha']==h and m['status']=='GLOBAL_POLYNOMIAL_IDENTITY_PASS'
            assert m['plane']=='h=3';meta.append(m)
    assert len({m['core_sha'] for m in meta})==1
    log('PROVENANCE_PASS',P=P,hashes=actual,global_identities=len(meta),core_sha=meta[0]['core_sha'])
    return actual

def remove_linear(F,root,P):
    """Exact high-multiplicity removal in logarithmically many polynomial divisions."""
    if root%P==0:
        k=next(i for i,c in enumerate(F.coeffs()) if c)
        return F.right_shift(k),k
    Q=nmod_poly([-root%P,1],P);powers=[(1,Q)]
    while 2*powers[-1][1].degree()<=F.degree():
        k,q=powers[-1];powers.append((2*k,q*q))
    count=0
    for k,q in reversed(powers):
        if F.degree()<q.degree():continue
        a,b=divmod(F,q)
        if not b:F=a;count+=k
    assert int(F(root%P))
    return F,count

def curves(P):
    return [closure.strip(closure.load(str(BASE/str(P)/o/'D.npz'),P,True),P,[6,-12]) for o in ORDERS]

def factor(P):
    hashes=provenance(P);z=np.load(BASE/str(P)/'closure.npz');assert int(z['P'])==P
    rs=[nmod_poly(z['R%d'%i].tolist(),P) for i in range(2)]
    degrees=[r.degree() for r in rs];t=time.time();G=rs[0].gcd(rs[1]);seconds=time.time()-t
    assert G.degree()==120458
    log('RESULTANT_GCD',P=P,resultant_degrees=degrees,gcd_degree=G.degree(),seconds=seconds)
    del rs,z
    Q=G;removed=[]
    for root in (0,6,-12):
        t=time.time();Q,k=remove_linear(Q,root,P);removed.append([root,k])
        log('REMOVED_FIBRE',P=P,root=root,multiplicity=k,remaining_degree=Q.degree(),seconds=time.time()-t)
    assert Q.degree()==2318 and sum(e for r,e in removed)+Q.degree()==G.degree()
    t=time.time();unit,fs=Q.factor();elapsed=time.time()-t
    fs=sorted(fs,key=lambda fe:(fe[0].degree(),coeffs(fe[0])))
    product=nmod_poly([int(unit)],P)
    factors=[]
    for i,(f,e) in enumerate(fs):
        product*=f**e
        factors.append(dict(id=i,degree=f.degree(),multiplicity=int(e),coefficients=coeffs(f)))
    assert product==Q
    hist=sorted((d,e,c) for (d,e),c in Counter((f['degree'],f['multiplicity']) for f in factors).items())
    log('RESIDUAL_FACTORS',P=P,degree=Q.degree(),squarefree_degree=sum(f['degree'] for f in factors),
        factors=len(fs),histogram_degree_multiplicity_count=hist,seconds=elapsed)
    cs=curves(P)
    leaders=[nmod_poly(c[-1].tolist(),P) for c in cs]
    constants=[nmod_poly(c[0].tolist(),P) for c in cs]
    for f in factors:
        q=nmod_poly(f['coefficients'],P)
        f['leading_zero']=[not bool(l%q) for l in leaders]
        f['constant_zero']=[not bool(c%q) for c in constants]
        log('FACTOR',P=P,**{k:v for k,v in f.items() if k!='coefficients'},
            root=(-int(q[0])*pow(int(q[1]),-1,P)%P) if q.degree()==1 else None)
    result=dict(P=P,hashes=hashes,resultant_degrees=degrees,gcd_degree=G.degree(),removed=removed,
        residual_degree=Q.degree(),residual_coefficients=coeffs(Q),factor_unit=int(unit),factors=factors,
        histogram=hist,formal_s_degrees=[c.shape[0]-1 for c in cs],
        leading_degrees=[f.degree() for f in leaders],constant_degrees=[f.degree() for f in constants],
        peak_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,elapsed=time.time()-T0)
    write('swarm/X38/runs/residual_%d.factors.txt'%P,result)
    log('FACTOR_STAGE_COMPLETE',P=P,peak_KiB=result['peak_KiB'])

def field_curves(cs,q,P):
    if q.degree()==1:
        root=-int(q[0])*pow(int(q[1]),-1,P)%P
        return [nmod_poly([int(nmod_poly(row.tolist(),P)(root)) for row in c],P) for c in cs],None
    ctx=fq_default_ctx(modulus=fmpz_mod_poly_ctx(P)(coeffs(q)),fq_type='FQ_NMOD')
    ring=fq_default_poly_ctx(ctx)
    return [ring([ctx(coeffs(nmod_poly(row.tolist(),P)%q)) for row in c]) for c in cs],ctx

def valuation(f):return next((i for i in range(f.degree()+1) if f[i]),None)
def encode(f,ctx):
    return [int(v) for v in f.coeffs()] if ctx is None else [[int(x) for x in v.to_list()] for v in f.coeffs()]

def inspect_factor(cs,P,q,label,multiplicity):
    t=time.time();cpu=time.process_time();ps,ctx=field_curves(cs,q,P)
    a,b,c=ps;mix=c+2*b
    u=a.gcd(b);v=a.gcd(mix);h=u.gcd(c)
    assert h==u.gcd(v)
    formal=[C.shape[0]-1 for C in cs];actual=[f.degree() for f in ps]
    # Since B has larger formal degree than C, the mixture has B's formal degree.
    assert formal[1]>formal[2]
    inf=[actual[0]<formal[0] and actual[1]<formal[1],
         actual[0]<formal[0] and mix.degree()<formal[1]]
    # Nonzero pair resultants specialize to zero at every tested projection factor.
    for f,g,H,at_inf in [(a,b,u,inf[0]),(a,mix,v,inf[1])]:
        if f and g:assert H.degree()>0 or at_inf,'unaccounted resultant root'
    val=valuation(h);off_degree=h.degree()-(val if val is not None else 0)
    status=('WHOLE_FIBRE' if not h else 'GENUINE_OFF_BOUNDARY' if off_degree>0 else
            'S_ZERO_ONLY' if h.degree()>0 else 'NO_AFFINE_TRIPLE')
    def off(f):
        vv=valuation(f)
        return None if vv is None else f.degree()-vv
    out=dict(P=P,label=label,extension_degree=q.degree(),projection_multiplicity=multiplicity,
        formal_degrees=formal,actual_degrees=actual,mixture_actual_degree=mix.degree(),
        pair_gcd_degrees=[u.degree(),v.degree()],pair_gcd_s_valuations=[valuation(u),valuation(v)],
        pair_off_boundary_degrees=[off(u),off(v)],both_leading_drop=inf,
        triple_gcd_degree=h.degree(),triple_s_valuation=val,off_boundary_degree=off_degree,
        status=status,triple_gcd_coefficients=encode(h,ctx),
        seconds=time.time()-t,cpu_seconds=time.process_time()-cpu,
        peak_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    log('FIBRE_CLASSIFIED',**{k:v for k,v in out.items() if k!='triple_gcd_coefficients'})
    return out

def fibres(P,ids,special):
    hashes=provenance(P);data=read('swarm/X38/runs/residual_%d.factors.txt'%P)
    assert data['hashes']==hashes
    cs=curves(P);selected=data['factors'] if ids is None else [f for f in data['factors'] if f['id'] in ids]
    assert ids is None or len(selected)==len(set(ids))
    for f in selected:
        file=Path('swarm/X38/runs/fibres_%d/factor_%03d.txt'%(P,f['id']))
        if file.exists():
            out=read(file);assert out['hashes']==hashes and out['factor_coefficients']==f['coefficients']
            log('FIBRE_RESTART_VERIFIED',P=P,id=f['id'],status=out['status']);continue
        q=nmod_poly(f['coefficients'],P)
        out=inspect_factor(cs,P,q,'factor_%03d'%f['id'],f['multiplicity'])
        out.update(hashes=hashes,factor_coefficients=f['coefficients'])
        write(file,out)
    if special:
        for root,mult in data['removed']:
            q=nmod_poly([-root%P,1],P)
            out=inspect_factor(cs,P,q,'excluded_g_%d'%root,mult)
            out.update(hashes=hashes,factor_coefficients=coeffs(q))
            write('swarm/X38/runs/fibres_%d/excluded_%d.txt'%(P,root),out)
    log('FIBRE_STAGE_COMPLETE',P=P,selected=len(selected),special=special)

def structure(P):
    hashes=provenance(P);cs=curves(P);polys=[closure.mpoly(c,P) for c in cs]
    result=dict(P=P,hashes=hashes,pairs=[])
    for i,j in ((0,1),(0,2),(1,2)):
        t=time.time();G=polys[i].gcd(polys[j])
        degrees=G.degrees();terms=[[list(map(int,m)),int(c)] for m,c in zip(G.monoms(),G.coeffs())]
        rec=dict(pair=[ORDERS[i],ORDERS[j]],total_degree=int(G.total_degree()),
                 bidegree_s_g=list(map(int,degrees)),terms=terms,seconds=time.time()-t)
        result['pairs'].append(rec)
        log('PAIR_CURVE_GCD',P=P,**{k:v for k,v in rec.items() if k!='terms'},term_count=len(terms))
        if len(terms)<=20:log('PAIR_CURVE_FORMULA',P=P,pair=[i,j],terms=terms)
    write('swarm/X38/runs/pair_structure_%d.txt'%P,result)

def conic(P):
    """Fast exact check of ALL residual fibres using a rational common conic.

    Simple resultant-gcd multiplicity and no leading drops bound each triple
    fibre gcd by degree1. Exhibit that root by exact polynomial substitution.
    See residual_theory.md for the DVR/Sylvester proof of completeness.
    """
    hashes=provenance(P);data=read('swarm/X38/runs/residual_%d.factors.txt'%P)
    assert data['hashes']==hashes
    assert all(f['multiplicity']==1 and not any(f['leading_zero']) for f in data['factors'])
    cs=curves(P);g=nmod_poly([0,1],P)
    N=nmod_poly([-21,3*pow(8,-1,P)%P,pow(48,-1,P)],P)
    assert 48*N==(g-24)*(g+42)
    composed=[]
    for i,C in enumerate(cs):
        t=time.time();m=C.shape[0]-1;R=nmod_poly(C[-1].tolist(),P)
        for k in range(m-1,-1,-1):R=R*N+nmod_poly(C[k].tolist(),P).left_shift(m-k)
        composed.append(R)
        log('EXACT_CONIC_SUBSTITUTION',P=P,order=ORDERS[i],clearing_power=m,
            resulting_degree=R.degree(),zero=not bool(R),seconds=time.time()-t)
    assert not composed[0] and not composed[2] and composed[1]
    R=composed[1];removed=[]
    for root in (0,6,-12):
        R,e=remove_linear(R,root,P);removed.append([root,e])
    R=R*pow(int(R.coeffs()[-1]),-1,P)
    Q=nmod_poly(data['residual_coefficients'],P)
    off,rem=divmod(Q,g+48);assert not rem and off.degree()==2317
    assert R==off,'third-curve conic intersection differs from the residual minus boundary'
    assert off.gcd(g*N).degree()==0,'unexpected zero of g or s on the conic residual'
    # The extra projection root g=-48 has the common point s=0, outside the conic.
    assert all(int(nmod_poly(C[0].tolist(),P)(P-48))==0 for C in cs)
    assert int(N(P-48))!=0
    outcomes=[]
    for f in data['factors']:
        q=nmod_poly(f['coefficients'],P)
        boundary=q==g+48
        if boundary:S=nmod_poly([],P)
        else:
            invg=-q.right_shift(1)*pow(int(q[0]),-1,P)
            assert (g*invg)%q==nmod_poly([1],P)
            S=(N*invg)%q;assert S
            assert not off%q
        native=Path('swarm/X38/runs/fibres_%d/factor_%03d.txt'%(P,f['id']))
        if native.exists():
            h=read(native)['triple_gcd_coefficients']
            assert len(h)==2
            h0=nmod_poly([h[0]],P) if q.degree()==1 else nmod_poly(h[0],P)
            h1=nmod_poly([h[1]],P) if q.degree()==1 else nmod_poly(h[1],P)
            assert h0==(-S)%q and h1==nmod_poly([1],P),'native and conic fibre checks disagree'
        outcomes.append(dict(id=f['id'],extension_degree=q.degree(),
            status='S_ZERO_ONLY' if boundary else 'GENUINE_OFF_BOUNDARY',
            triple_gcd_degree=1,s_value_coefficients=coeffs(S),native_crosscheck=native.exists()))
    out=dict(P=P,hashes=hashes,factor_record_sha=sha('swarm/X38/runs/residual_%d.factors.txt'%P),
        conic='48*g*s-(g-24)*(g+42)',parameterization_numerator=coeffs(N),
        conic_third_intersection_degree=composed[1].degree(),conic_removed_factors=removed,
        off_boundary_projection_coefficients=coeffs(off),geometric_points=2318,
        off_boundary_points=2317,boundary_point=[-48,0],
        proof='simple resultant gcd + no degree drops => triple fibre degree <=1; root exhibited exactly',
        outcomes=outcomes,elapsed=time.time()-T0,peak_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    write('swarm/X38/runs/conic_fibres_%d.txt'%P,out)
    log('ALL_RESIDUAL_FIBRES_CHECKED_EXACTLY',P=P,off_boundary_points=2317,boundary_points=1,
        conic_intersection_degree=composed[1].degree(),removed=removed,
        native_crosschecks=sum(x['native_crosscheck'] for x in outcomes),peak_KiB=out['peak_KiB'])


def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['factor','fibres','structure','conic']);p.add_argument('prime',type=int)
    p.add_argument('--ids',type=int,nargs='*');p.add_argument('--special',action='store_true')
    a=p.parse_args();assert a.prime in (2147483647,2147483629)
    if a.mode=='factor':factor(a.prime)
    elif a.mode=='structure':structure(a.prime)
    elif a.mode=='conic':conic(a.prime)
    else:fibres(a.prime,a.ids,a.special)
if __name__=='__main__':main()
