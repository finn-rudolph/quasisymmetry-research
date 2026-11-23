# Last updated 2026-11-22 22:13 by X41 (Codex)
"""Actual original T-branch point chart: ALL44 rows, no four-core converse."""
import argparse,gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
from qslib import msolve
HERE=Path(__file__).resolve().parent
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,required=True);ap.add_argument('--pack-input',action='store_true');a=ap.parse_args();start=time.monotonic()
    assert a.prime in (0,65521,65519)
    paths=[HERE/'runs'/name for name in ('scaled_offsets_full.json.gz','scaled_offset_module_cubic.json.gz','scaled_offset_T.json.gz','scaled_offset_T_compact.json.gz')]
    src,module,td,compact=[json.loads(gzip.decompress(p.read_bytes())) for p in paths]
    names=['param_inv','chart_inv','U','V','W','A','B','r','z'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.degrevlex)
    inv,cinv,U,V,W,A,B,r,z=c.gens();offsets=[U,V,W]
    original=[parse(row['polynomial'],c,names) for row in src['rows']];assert len(original)==44
    linear=[];matrix=[]
    for row in module['linear_consequences']:
        co=[parse(s,c,names) for s in row['coefficients']];matrix.append(co)
        linear.append(sum((p*v for p,v in zip(co,offsets)),c.constant(0)))
    T=parse(td['T'],c,names);q=parse(compact['q'],c,names);Lambda=parse(compact['P_leading_coefficient'],c,names)
    crossU=matrix[0][1]*matrix[1][2]-matrix[0][2]*matrix[1][1]
    parameter=z*r*(r+8)*(r+16)*(r-2)*(r-8)
    guard=parameter*q*U;chart_guard=Lambda*crossU
    # U is an actual nonzero offset coordinate. crossU is an actual two-row
    # minor, not just a primitive direction component.
    equations=original+linear+[T,guard*inv-1,chart_guard*cinv-1]
    outdir=HERE/'cluster/inputs';outdir.mkdir(exist_ok=True)
    dest=outdir/f'T_actual_plane_p{a.prime}.ms'
    written=msolve.write_input(dest,equations,a.prime,names);lint=msolve.lint_file(dest);assert lint.ok,lint.summary()
    input_bytes=dest.stat().st_size;packed=None
    if a.pack_input:
        payload=gzip.compress(dest.read_bytes(),mtime=0);assert len(payload)<1900000
        packed=dest.with_suffix('.ms.gz');packed.write_bytes(payload);dest.unlink()
    record={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
      'prime':a.prime,'source_hashes':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
      'variables':names,'original_rows':44,'redundant_exact_linear_consequences':len(linear),'equations':len(equations),
      'guard_factors':{'original_parameter':str(parameter),'q':str(q),'Lambda':str(Lambda),'actual_cross_U':str(crossU),'actual_offset':'U'},
      'input_sha256':written.sha256,'lint':lint.summary(),'input_bytes':input_bytes,
      'packed_input':packed.name if packed else None,'packed_sha256':hashlib.sha256(packed.read_bytes()).hexdigest() if packed else None,
      'term_counts':[len(f) for f in equations],'seconds':time.monotonic()-start,
      'peak_rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
      'scope':'ACTUAL original normalized incidence restricted to T=0 and the stated chart. Every44 source row is imposed; nonzero-offset/rank2/q/Lambda boundaries remain separate. Eliminating seven variables retains(r,z). Modular outputs require Q lifting/certification; characteristic-zero solver output needs exact replay.'}
    path=HERE/'runs'/f'T_actual_plane_p{a.prime}.json';path.write_text(json.dumps(record,separators=(',',':'))+'\n')
    print('ACTUAL_T_INPUT',a.prime,'rows',len(equations),'bytes',input_bytes,'packed_bytes',packed.stat().st_size if packed else None,'guard_terms',len(guard),
          'lint',lint.summary(),'seconds',round(record['seconds'],3),'rss',record['peak_rss_kb'],flush=True)
if __name__=='__main__':main()
