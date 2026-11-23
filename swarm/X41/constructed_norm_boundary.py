# Last updated 2026-11-22 23:13 by X41 (Codex), moving-family assistant
"""Exact primitive-norm Newton supports and initial-form gcds; no GB."""
import gzip,hashlib,json,math,resource,subprocess,time
from pathlib import Path
from flint import fmpq_poly,fmpq_mpoly_ctx,nmod_poly,Ordering
from affine_reduce import parse
from constructed_norm_integer import load

HERE=Path(__file__).resolve().parent

def hull(points):
    points=sorted(set(points))
    def cr(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    sides=[]
    for order in [points,list(reversed(points))]:
        side=[]
        for p in order:
            while len(side)>1 and cr(side[-2],side[-1],p)<=0:side.pop()
            side.append(p)
        sides.append(side[:-1])
    return sides[0]+sides[1]

def main():
    start=time.monotonic();ctx=fmpq_mpoly_ctx.get(['r','z'],ordering=Ordering.lex);r,z=ctx.gens();p=65521
    sourcehashes={};polynomials=[]
    for lam in range(10):
        stem=HERE/'runs'/f'constructed_norm_integer_l{lam}';source=stem.with_name(stem.name+'.manifest.json');d=load(stem)
        sourcehashes[source.name]=hashlib.sha256(source.read_bytes()).hexdigest();polynomials.append(parse(d['primitive_quotient'],ctx,['r','z']))
    reports=[]
    for center in [0,-6,2]:
        current=[f.compose(r+center,z) for f in polynomials];support=[tuple(map(int,m)) for f in current for m in f.to_dict()]
        poly=hull(support);faces=[]
        for index,a in enumerate(poly):
            b=poly[(index+1)%len(poly)];dx,dy=b[0]-a[0],b[1]-a[1];g=math.gcd(abs(dx),abs(dy));ex,ey=dx//g,dy//g;nx,ny=ey,-ex
            initial=[];degrees=[];common=None;common_mod=None
            for f in current:
                terms=f.to_dict();degree=max(nx*m[0]+ny*m[1] for m in terms);degrees.append(int(degree))
                selected={tuple(map(int,m)):c for m,c in terms.items() if nx*m[0]+ny*m[1]==degree}
                anchor=min(selected,key=lambda m:ex*m[0]+ey*m[1]);values={}
                for m,c in selected.items():
                    power=(m[0]-anchor[0])//ex if ex else (m[1]-anchor[1])//ey
                    assert (m[0]-anchor[0],m[1]-anchor[1])==(power*ex,power*ey) and power>=0;values[power]=c
                q=fmpq_poly([values.get(i,0) for i in range(max(values)+1)]);assert q[0]
                common=q if common is None else common.gcd(q)
                qm=nmod_poly([int(c.p)*pow(int(c.q),-1,p)%p for c in q.coeffs()],p)
                assert qm.degree()==q.degree() and qm[0], 'A leading/endpoint coefficient vanishes modulo p; refine bound audit'
                common_mod=qm if common_mod is None else common_mod.gcd(qm)
                initial.append(list(map(str,q.coeffs())))
            common/=common.leading_coefficient()
            record={'outward_normal':[nx,ny],'valuation_direction':[-nx,-ny],'edge':[a,b],'primitive_t_direction':[ex,ey],
                    'individual_initial_degrees':degrees,'initial_polynomials':initial,'exact_gcd':list(map(str,common.coeffs())),
                    'exact_gcd_degree':int(common.degree()),'modular_gcd':list(map(int,common_mod.coeffs())),
                    'modular_gcd_degree':int(common_mod.degree()),'prime':p}
            faces.append(record)
            print('EXACT_BOUNDARY',center,'normal',(nx,ny),'gcdQ',common.degree(),'gcdmod',common_mod.degree(),
                  'smallQ',str(common) if common.degree()<8 else 'saved',flush=True)
        reports.append({'center':center,'exact_union_polygon':poly,'faces':faces})
        if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000:raise RuntimeError('Light scheduling RSS boundary; no mathematical conclusion')
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','source_hashes':sourcehashes,'reports':reports,
         'scope':'Exact initial-form gcds of ALL10 primitive norm equations, with all individual face endpoint coefficients p-units. Unit modular gcds exclude that valuation direction; nonunits require boundary analysis. No complete properness claim.'}
    packed=gzip.compress((json.dumps(out,separators=(',',':'))+'\n').encode(),mtime=0);assert len(packed)<1900000
    dest=HERE/'runs/constructed_norm_boundary.json.gz';dest.write_bytes(packed)
    print('DONE',len(packed),'bytes seconds',round(time.monotonic()-start,3),'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
