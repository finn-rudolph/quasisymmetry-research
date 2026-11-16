"""Complete invariant pressure dG-line model with G_003 != 0 test.

All third and higher jets remain free. Optional second-jet parameters
can also be free. All writes X36, Python only through swarm/sw run X36.
"""
import argparse
import json
from pathlib import Path
import re
import subprocess
import time

from line_model import WLineModel,write_test

ROOT=Path('swarm/X36')

class CubicGLineModel(WLineModel):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        # G degree three needs B degree four (weighted level five).
        self.retain_level=5

    def cubic(self):
        R,f=self.raw(5)
        G=R.dot(f['B'],R.grad(f['F']))
        z=self.ctx.constant(0)
        return {''.join(map(str,m)):G.get(m,z) for m in ((0,3,0),(0,2,1),(0,1,2),(0,0,3))}

    def targets(self):
        if not self.stats or self.stats[-1]['level']<5:return {}
        return {'G003':self.cubic()['003']}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--stage',type=int,default=12)
    ap.add_argument('--prime',type=int,default=32003)
    ap.add_argument('--pars',default='1,2,1,1,2,1,3')
    ap.add_argument('--free',default='')
    ap.add_argument('--tag',default='RcubicG')
    ap.add_argument('--seconds',type=int,default=30)
    ap.add_argument('--full-final',action='store_true')
    ap.add_argument('--guards',default='')
    ap.add_argument('--cap',type=int,default=2000000)
    args=ap.parse_args();assert args.stage>=5
    assert re.fullmatch(r'[A-Za-z0-9_-]+',args.tag)
    M=CubicGLineModel(args.stage,args.pars.split(','),args.prime,list(filter(None,args.free.split(','))))
    M.test_guards=list(filter(None,args.guards.split(',')))
    assert not any(M.residual(2,True)[1])
    for lev in range(3,args.stage+1):
        info=M.step(lev,True) if lev==args.stage and not args.full_final else M.line_step(lev)
        if info['terms']+info['Xterms']>args.cap:
            print('TERM_CAP_UNDECIDED',lev,flush=True);return
    stem=ROOT/'runs'/f'{args.tag}_p{args.prime}_L{args.stage}'
    M.export(stem,True)
    cubic=M.cubic();target=cubic['003']
    meta_path=Path(str(stem)+'.json');meta=json.loads(meta_path.read_text())
    meta['retained_level']=5
    meta['line_dG_degree']=args.stage-3 if args.full_final else args.stage-4
    meta['jet_snapshot_scope']=('Full reconstructed jet' if args.full_final else
        'Final MHS cokernel model; all final coefficients existentially free. Saved X above level5 are placeholders, not imposed zeros.')
    meta['target']='Ordinary coefficient [y^0 z^3] G(0,y,z), G=B.grad(B.B)'
    meta['target_polynomial']=str(target)
    meta['cubic_normal_coefficients']={k:str(f) for k,f in cubic.items()}
    meta['finite_jet_scope']='Target vanishing on this finite variety does not prove G vanishes in a germ without a separate pressure propagation theorem.'
    meta_path.write_text(json.dumps(meta,indent=2)+'\n')
    test_stem=str(stem)+'_G003';test_meta=write_test(M,test_stem,target,False)
    record=dict(stage=args.stage,prime=args.prime,pars=args.pars,free=M.free,
                full_final=args.full_final,line_dG_degree=meta['line_dG_degree'],
                target=str(target),cubic={k:str(f) for k,f in cubic.items()},tests={})
    if args.seconds and args.prime and test_meta['bytes']<1900000:
        ts=time.monotonic()
        with open(test_stem+'.solver.txt','w') as out:
            run=subprocess.run(['timeout',str(args.seconds),'msolve','-f',test_stem+'.ms',
                                '-o',test_stem+'.answer','-t','6','-g','1'],stdout=out,stderr=subprocess.STDOUT)
        answer=Path(test_stem+'.answer').read_text() if Path(test_stem+'.answer').exists() else ''
        record['tests']=dict(returncode=run.returncode,seconds=time.monotonic()-ts,
                            unit=run.returncode==0 and bool(re.search(r'\[\s*1\s*\]\s*:\s*$',answer)),
                            answer=answer[-1000:])
    (ROOT/'runs'/f'{args.tag}_p{args.prime}_L{args.stage}_result.json').write_text(json.dumps(record,indent=2)+'\n')
    print('CUBIC_G_RESULT',json.dumps(record),flush=True)

if __name__=='__main__':main()
