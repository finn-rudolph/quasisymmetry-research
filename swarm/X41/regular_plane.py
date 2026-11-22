# Last updated 2026-11-22 18:18 by X41 (Codex), moving-family assistant
"""Strict all-guard regular candidate plane; onlyg is inverted. Generator only."""
import argparse,hashlib,json,re,subprocess
from fractions import Fraction
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from qslib import msolve
from schur import parse_generic
from bounded_inverse import parse_specialized
HERE=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--p',type=int,default=65521);ap.add_argument('--tag',required=True)
    ap.add_argument('--point',nargs=2);ap.add_argument('--stage',type=int,choices=[10,11],default=11);args=ap.parse_args()
    assert re.fullmatch(r'[A-Za-z0-9_]+',args.tag)
    source=HERE/'runs/candidate_forward_reduce.json';d=json.loads(source.read_text())
    names=['zinv','a2v','a3v']+([] if args.point else ['h0','g0'])
    ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.degrevlex);X=dict(zip(names,ctx.gens()))
    if args.point:
        h,g=map(Fraction,args.point);parse=lambda s:parse_specialized(s,ctx,names,h,g)
    else:parse=lambda s:parse_generic(s,ctx,names)
    labels=['F','G'];texts=[d['F'],d['G']]
    if args.stage==11:
        rows=d['nonzero_remainders'];assert [r['label'] for r in rows]==['D[0,0,7]','D[6,0,1]']
        labels.extend(r['label'] for r in rows);texts.extend(r['H'] for r in rows)
    polys=[parse(s) for s in texts];guard=parse('g0');assert guard
    polys.append(guard*X['zinv']-1)
    directory=HERE/'cluster/inputs';directory.mkdir(exist_ok=True)
    dest=directory/f'{args.tag}.ms';written=msolve.write_input(dest,polys,args.p,names);lint=msolve.lint_file(dest)
    assert lint.ok,lint.summary();stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    certs=['candidate_regular.json','candidate_forward.json','candidate_forward_reduce.json','candidate_compare.json']
    meta={'updated':stamp+' by X41 (Codex)','p':args.p,'stage':args.stage,'point':args.point,'variables':list(written.variables),
          'input_sha256':written.sha256,'rows':written.n_polys,'source_labels':labels,'only_guard':'g0',
          'eliminate_first':0 if args.point else 3,'source_sha256':{n:hashlib.sha256((HERE/'runs'/n).read_bytes()).hexdigest() for n in certs},
          'lint':lint.summary(),'scope':'Constructed normalized original-J resonance family with g-only regular maps. Full low-normal necessity is unproved; this is not allSigma11.'}
    dest.with_suffix('.meta.json').write_text(json.dumps(meta,indent=2)+'\n')
    print('GENERATED',dest,'rows',written.n_polys,'bytes',dest.stat().st_size,'sha256',written.sha256,'lint',lint.summary(),flush=True)

if __name__=='__main__':main()
