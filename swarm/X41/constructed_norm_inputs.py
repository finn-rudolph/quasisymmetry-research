# Last updated 2026-11-22 23:09 by X41 (Codex), moving-family assistant
"""Strict small parameter-only norm models, with optional guard inverse."""
import argparse,gzip,hashlib,json,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
from constructed_norm_integer import load
from qslib import msolve

HERE=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,required=True);ap.add_argument('--guarded',action='store_true');ap.add_argument('--pack-input',action='store_true')
    a=ap.parse_args();assert a.prime in [0,65521,65519];start=time.monotonic()
    names=(['guard_inv'] if a.guarded else [])+['r','z'];ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.degrevlex);X=dict(zip(names,ctx.gens()))
    polys=[];hashes={};denominator_audit=[]
    for lam in range(10):
        stem=HERE/'runs'/f'constructed_norm_integer_l{lam}';d=load(stem);assert d['completed'] and d['lambda']==lam
        polys.append(parse(d['primitive_quotient'],ctx,names));manifest=stem.with_name(stem.name+'.manifest.json')
        hashes[manifest.name]=hashlib.sha256(manifest.read_bytes()).hexdigest()
        denominator_audit.append({'lambda':lam,'content_mod65521':int(d['constant_content'])%65521,'content_mod65519':int(d['constant_content'])%65519})
        assert denominator_audit[-1]['content_mod65521'] and denominator_audit[-1]['content_mod65519']
    guard=X['z']*X['r']*(X['r']+6)*(X['r']-2)
    if a.guarded:polys.append(guard*X['guard_inv']-1)
    tag=f'constructed_norm_{"guarded" if a.guarded else "plane"}_p{a.prime}'
    dest=HERE/'cluster/inputs'/f'{tag}.ms';dest.parent.mkdir(exist_ok=True)
    written=msolve.write_input(dest,polys,a.prime,names);lint=msolve.lint_file(dest);assert lint.ok,lint.summary()
    raw=dest.read_bytes();packed_parts=[]
    if a.pack_input or len(raw)>1800000:
        packed=gzip.compress(raw,mtime=0)
        for i,pos in enumerate(range(0,len(packed),1200000)):
            path=dest.with_name(dest.name+f'.gz.part{i:03d}');blob=packed[pos:pos+1200000];path.write_bytes(blob)
            packed_parts.append({'file':path.name,'bytes':len(blob),'sha256':hashlib.sha256(blob).hexdigest()})
        dest.unlink()
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    meta={'updated':stamp+' by X41 (Codex)','prime':a.prime,'guarded':a.guarded,'variables':list(written.variables),'rows':written.n_polys,
          'input_sha256':written.sha256,'input_bytes':len(raw),'lint':lint.summary(),'source_manifests':hashes,
          'guard':str(guard),'constant_unit_audit':denominator_audit,'compressed_input_parts':packed_parts,
          'scope':'Exact shared-background parameter criterion on z*r*(r+6)*(r-2)!=0. Unguarded model also retains boundary points. No modular-to-Q count inference.'}
    dest.with_suffix('.meta.json').write_text(json.dumps(meta,indent=2)+'\n')
    print('NORM_INPUT',tag,'rows',len(polys),'bytes',len(raw),'packed_parts',len(packed_parts),'lint',lint.summary(),'seconds',round(time.monotonic()-start,3),flush=True)

if __name__=='__main__':main()
