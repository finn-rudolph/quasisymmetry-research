# Last updated 2026-11-22 20:37 by X41 (Codex)
"""Exact maximal minors of stage10-only cubic offset consequences."""
import gzip,hashlib,itertools,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
HERE=Path(__file__).resolve().parent;start=time.monotonic()
source=HERE/'runs/scaled_offset_module_stage10_cubic.json.gz'
d=json.loads(gzip.decompress(source.read_bytes()));names=d['names']
ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);A,B,r,z=ctx.gens()
rows=[[parse(s,ctx,names) for s in row['coefficients']] for row in d['linear_consequences']]
def determinant(rows):
    a,b,c=rows
    return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
nonzero=[];common=None
for indices in itertools.combinations(range(len(rows)),3):
    f=determinant([rows[i] for i in indices])
    if not f:continue
    common=f if common is None else common.gcd(f)
    nonzero.append({'indices':indices,'polynomial':str(f),'terms':len(f),'degrees':list(map(int,f.degrees()))})
    print('MINOR',indices,'terms',len(f),'common_terms',len(common),'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
    assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss<200000,'Light arithmetic budget; no geometric conclusion'
assert common is not None
common/=common.leading_coefficient()
units=ctx.constant(1)
for q in (r,z,r+8,r+16,r-2,r-8):
    while True:
        div,rem=divmod(common,q)
        if rem:break
        common=div;units*=q
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
     'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'names':names,
     'row_ids':[row['id'] for row in d['linear_consequences']],
     'nonzero_minors':nonzero,'common_parameter_units':str(units),'common_after_parameter_units':str(common),
     'scope':'Necessary rank-drop minors for stage10 low-offset exceptions; gcd alone is not a unit-ideal proof.',
     'seconds':time.monotonic()-start,'peak_rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
raw=(json.dumps(out,separators=(',',':'))+'\n').encode();payload=gzip.compress(raw,mtime=0)
assert len(payload)<1900000;dest=HERE/'runs/stage10_linear_minors.json.gz';dest.write_bytes(payload)
print('COMPLETE','minors',len(nonzero),'common_terms',len(common),'common_degrees',common.degrees(),'units',units,
      'seconds',round(out['seconds'],3),'rss_kb',out['peak_rss_kb'],'bytes',len(payload),flush=True)
