# Last updated 2026-11-22 20:22 by X41 (Codex), moving-family assistant
"""Exact maximal minors and comparison with the earlier C-chart factor."""
import gzip,hashlib,itertools,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
HERE=Path(__file__).resolve().parent

def main():
    start=time.time();source=HERE/'runs/scaled_offset_module_noprod.json.gz'
    d=json.loads(gzip.decompress(source.read_bytes()));names=d['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
    A,B,r,z=c.gens();R=[[parse(s,c,names) for s in v['coefficients']] for v in d['linear_consequences']]
    minors=[];common=None
    for inds in itertools.combinations(range(len(R)),3):
        a,b,e=[R[i] for i in inds]
        v=a[0]*(b[1]*e[2]-b[2]*e[1])-a[1]*(b[0]*e[2]-b[2]*e[0])+a[2]*(b[0]*e[1]-b[1]*e[0])
        if not v:continue
        common=v if common is None else common.gcd(v);minors.append((inds,v))
    scalar,factors=common.factor();K=next(f for f,e in factors if len(f)>30)
    assert len(K)==691
    other=common/K;assert not other.degrees()[0] and not other.degrees()[1] and not other.degrees()[3]
    oldsource=HERE/'runs/offset11_linear_certificate.json.gz';olddata=json.loads(gzip.decompress(oldsource.read_bytes()))
    oldnames=olddata['names'];old=fmpq_mpoly_ctx.get(oldnames,ordering=Ordering.lex)
    oldK=max((parse(s,old,oldnames) for s,e in olddata['determinant_factors']),key=len)
    weights=[1,1,1,2,3,3,5];terms=oldK.to_dict();wmax=max(sum(w*int(e) for w,e in zip(weights,m)) for m in terms)
    transformed={}
    for m,co in terms.items():
        assert not any(m[2:5]);gap=wmax-sum(w*int(e) for w,e in zip(weights,m));assert gap%2==0
        transformed[(m[5],m[6],m[1],gap//2)]=co
    scaledK=c.from_dict(transformed);assert scaledK/scaledK.leading_coefficient()==K/K.leading_coefficient()
    records=[]
    for inds,v in minors:
        q=v/K;assert q*K==v
        records.append({'rows':inds,'K_multiplier':str(q),'determinant':str(v),
                        'multiplier_background_degrees':[int(q.degrees()[j]) for j in range(2)]})
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
         'source_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [source,oldsource]},
         'names':names,'linear_row_ids':[v['id'] for v in d['linear_consequences']],
         'K':str(K),'minor_gcd':str(common),'minor_gcd_over_K':str(other),'nonzero_minors':records,
         'old_K_weight':wmax,'scaled_old_K':str(scaledK),'old_K_scaling_unit':str(scaledK/K),
         'scope':'Every full normalized stage11 point on the original parameter guard with nonzero offset annihilates every maximal minor. K is the same earlier stage11 factor, but C was not inverted.'}
    dest=HERE/'runs/scaled_offset_rank.json.gz';payload=gzip.compress((json.dumps(out,separators=(',',':'),default=int)+'\n').encode(),mtime=0)
    assert len(payload)<2000000;dest.write_bytes(payload)
    print('CHECKED nonzero_minors',len(minors),'K_terms',len(K),'K_degrees',K.degrees(),'old_K_weight',wmax,
          'minor_over_K_background_degrees',[rec['multiplier_background_degrees'] for rec in records],flush=True)
    print('DONE bytes',len(payload),'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
