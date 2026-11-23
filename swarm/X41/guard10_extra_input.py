# Last updated 2026-11-22 23:46 by X41 (Codex)
"""Strict full-plane noncandidate stage10 models on original guard lines."""
import argparse,gzip,hashlib,json,subprocess
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
from qslib import msolve
H=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--line',choices=['g_m16','g_m8','g_2','g_8'],required=True)
    ap.add_argument('--chart',type=int,required=True);ap.add_argument('--prime',type=int,default=65521);a=ap.parse_args()
    src=H/'runs'/f'guard10_offsets_{a.line}.json.gz';d=json.loads(gzip.decompress(src.read_bytes()))
    assert 0<=a.chart<len(d['normal_names'])
    names=['inv']+d['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.degrevlex);g=dict(zip(names,c.gens()))
    pp=[parse(row['polynomial'],c,names) for row in d['rows']]
    pp.append(g['inv']*g['z']*g['e'+str(a.chart)]-1)
    tag=f'guard10_extra_{a.line}_e{a.chart}_p{a.prime}';target=H/'runs'/f'{tag}.ms'
    written=msolve.write_input(target,pp,a.prime,names);lint=msolve.lint_file(target);assert lint.ok
    meta={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
       'source':src.name,'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'prime':a.prime,
       'line':a.line,'chart':a.chart,'input_sha256':written.sha256,'variables':list(written.variables),'rows':written.n_polys,
       'scope':'FULL original normalized stage10 on a separately reduced parameter line and the indicated nonzero-offset chart. Chart union covers all noncandidate solutions; no conclusion from one chart alone.'}
    target.with_suffix('.meta.json').write_text(json.dumps(meta,indent=2)+'\n')
    assert target.stat().st_size<1900000;print('GENERATED',tag,'rows',len(pp),'bytes',target.stat().st_size,flush=True)

if __name__=='__main__':main()
