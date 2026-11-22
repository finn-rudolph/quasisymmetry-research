# Last updated 2026-11-22 16:46 by X41 (Codex), moving-family assistant
"""Strict conditional parameter-plane generator; never launches a solver.
Default all residuals avoids the graph E41 and 6h+g chart exclusions.
"""
import argparse,hashlib,json,re,subprocess
from fractions import Fraction
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from qslib import msolve
from schur import parse_generic
from bounded_inverse import parse_specialized
HERE=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--p',type=int,default=65521)
    ap.add_argument('--stage',type=int,choices=(10,11),default=11)
    ap.add_argument('--tag',required=True);ap.add_argument('--point',nargs=2)
    ap.add_argument('--four-core',action='store_true')
    args=ap.parse_args();assert re.fullmatch(r'[A-Za-z0-9_]+',args.tag)
    source=HERE/'runs'/'candidate_presentation.json';data=json.loads(source.read_text())
    names=['zinv','a2v','a3v']+([] if args.point else ['h0','g0'])
    ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.degrevlex);X=dict(zip(names,ctx.gens()))
    if args.point:
        h,g=map(Fraction,args.point)
        parse=lambda s:parse_specialized(s,ctx,names,h,g)
    else:parse=lambda s:parse_generic(s,ctx,names)
    # The expanded polynomial parser deliberately rejects parentheses: construct
    # the guard from its linear factors instead.
    guard=ctx.constant(1)
    for text in ['h0','g0','g0+8*h0','g0+16*h0','g0-2*h0','g0-8*h0']:
        factor=parse(text);assert factor,'parameter point on an old guard'
        guard*=factor
    selected=[]
    for row in data['residual']:
        if row['stage']>args.stage or row['poly']=='0':continue
        if args.four_core and row['stage']==11 and row['label'] not in ('D[0,0,7]','D[6,0,1]'):continue
        if row['poly'] not in [s['poly'] for s in selected]:selected.append(row)
    polys=[parse(row['poly']) for row in selected]
    # zinv is deliberately first: eliminating first three variables retains h,g.
    polys.append(guard*X['zinv']-1)
    target=HERE/'runs'/f'{args.tag}.ms'
    written=msolve.write_input(target,polys,args.p,names)
    verdict=msolve.lint_file(target)
    assert not verdict.errors,verdict.summary()
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    info={'updated':stamp+' by X41 (Codex)','source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
          'input_sha256':written.sha256,'input_file':target.name,'p':args.p,'stage':args.stage,
          'variables':list(written.variables),'rows':written.n_polys,'residual_rows':len(selected),
          'source_labels':[[row['stage'],row['label']] for row in selected],
          'point':args.point,'four_core':args.four_core,
          'eliminate_first':0 if args.point else 3,'guard':str(guard),'lint':verdict.summary(),
          'scope':'Conditional on the proposed low-normal formulas. ALL residuals on originalD only; no E41/6h+g exclusions.' if not args.four_core else 'Necessary four-generator superset on originalD; equivalence not asserted on6h+g=0.'}
    meta=HERE/'runs'/f'{args.tag}.meta.json';meta.write_text(json.dumps(info,indent=2)+'\n')
    print('GENERATED',target,'sha256',written.sha256,'variables',written.variables,
          'residual_rows',len(selected),'total_rows',written.n_polys,'eliminate_first',info['eliminate_first'],
          'bytes',target.stat().st_size,'lint',verdict.summary(),flush=True)
    print('SCOPE',info['scope'],flush=True)
if __name__=='__main__':main()
