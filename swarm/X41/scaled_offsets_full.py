# Last updated 2026-11-22 20:22 by X41 (Codex), moving-family assistant
"""Invertible weighted low-normal shift, retaining every C=0 background.

Only rational and r,z powers are removed as row units. No solver is run.
"""
import argparse, gzip, hashlib, json, resource, subprocess, time
from pathlib import Path
from flint import fmpq_mpoly_ctx, Ordering
from affine_reduce import parse

HERE=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--L',type=int,choices=[10,11],default=11)
    ap.add_argument('--tag',default='scaled_offsets_full');args=ap.parse_args();assert args.tag.replace('_','').isalnum()
    start=time.time();source=HERE/'runs'/f'scaled_affine{args.L}.json.gz'
    d=json.loads(gzip.decompress(source.read_bytes()))
    names=['U','V','W','A','B','r','z'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
    U,V,W,A,B,r,z=c.gens();zero=c.constant(0)
    old=fmpq_mpoly_ctx.get(d['names'],ordering=Ordering.lex)
    D=12*r
    Sn=8*A+8-14*r+r**3+8*z-6*r*z
    R3n=24*(r-4)*A+3*r**4-18*r**3-18*r*r+180*r-96+z*(-16*r*r+108*r-96)
    images=[D*V+12*Sn,D*U+6*r*(r-4),D*W+R3n]
    records=[]
    for index,row in enumerate(d['rows']):
        f=parse(row['polynomial'],old,d['names']);degree=max(sum(m[:3]) for m in f.to_dict())
        clearing_degree=degree;raw=zero;grouped={}
        for m,co in f.to_dict().items():
            grouped.setdefault(m[:3],{})[(0,0,0)+m[3:]]=co
        for ex,terms in grouped.items():
            term=c.from_dict(terms)*D**(degree-sum(ex))
            for v,e in zip(images,ex):term*=v**e
            raw+=term
        monomials=raw.to_dict();rp=min(m[5] for m in monomials);zp=min(m[6] for m in monomials)
        unit=r**rp*z**zp
        normalized=raw/unit;unit*=normalized.leading_coefficient();normalized=raw/unit
        assert unit*normalized==raw
        degree=max(sum(m[:3]) for m in normalized.to_dict())
        constant=c.from_dict({m:co for m,co in normalized.to_dict().items() if not any(m[:3])})
        rec={'index':index,'labels':row['labels'],'source_weight':row['weight_max'],
             'clearing_power':clearing_degree,'removed_unit':str(unit),'polynomial':str(normalized),
             'offset_degree':degree,'constant_terms':len(constant),'terms':len(normalized)}
        records.append(rec)
        print('ROW',index,'offset_degree',degree,'terms',len(normalized),'constant_terms',len(constant),flush=True)
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
         'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'names':names,'source_names':d['names'],
         'images_numerators':[str(x) for x in images],'common_denominator':str(D),'guard':d['guard'],
         'rows':records,'scope':'Equivalent invertible offset chart on original parameter guards; no C/background division.'}
    dest=HERE/'runs'/(args.tag+'.json.gz');dest.write_bytes(gzip.compress((json.dumps(out,separators=(',',':'),default=int)+'\n').encode(),mtime=0))
    assert dest.stat().st_size<2000000
    print('DONE rows',len(records),'zero_constant_quadratics',sum(v['offset_degree']<=2 and not v['constant_terms'] for v in records),
          'bytes',dest.stat().st_size,'seconds',round(time.time()-start,3),'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
