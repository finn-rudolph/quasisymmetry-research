"""Resume an exact saved complete-stage jet, retaining all coordinates."""
import argparse,gzip,json,re
from pathlib import Path
from flint import fmpq_mpoly,nmod_mpoly
from mhs_model import MHSModel,ROOT
from rank_model import RankModel
from reduced_model import ReducedModel

ap=argparse.ArgumentParser();ap.add_argument('model',type=Path);ap.add_argument('--tag',required=True)
ap.add_argument('--reduce',action='store_true');ap.add_argument('--stop-terms',type=int,default=10000000)
a=ap.parse_args();meta=json.loads(a.model.read_text());assert not meta['stats'][-1]['final']
assert not meta.get('checkpoint_status'), 'This snapshot is explicitly marked incomplete; do not restore partial chunks.'
assert not meta.get('shift_rank_chart'), 'The shifted unit ring requires a dedicated restorer.'
base=a.model.with_suffix('');paths=sorted(base.parent.glob(base.name+'.jet*.json.gz'),key=lambda p:int(re.search(r'\.jet(\d+)\.',p.name)[1]))
assert paths
raw=''.join(gzip.open(p,'rt').read() for p in paths);jet=json.loads(raw);del raw
cls=RankModel if meta.get('rank_chart') else ReducedModel if a.reduce else MHSModel
M=cls(meta['target'],meta['pars'],meta['prime'],meta['free']);M.names=jet['names'];M.ctx=M.context(M.names)
Poly=nmod_mpoly if M.prime else fmpq_mpoly
M.X=[Poly(f,M.ctx) for f in jet['X']];M.eqs=[Poly(f,M.ctx) for f in jet['equations']]
M.stats=meta['stats'];M.pivots=meta['pivots'];M.history=meta['history']
if meta.get('rank_chart'):M.eqs=[M.red(f) for f in M.eqs if M.red(f)]
del jet
print('RESTORED',json.dumps(dict(source=str(a.model),stage=meta['stage'],target=M.L,coefficients=len(M.X),terms=sum(len(f) for f in M.X))),flush=True)
for lev in range(meta['stage']+1,M.L+1):
    info=M.step(lev,lev==M.L)
    stem=ROOT/'runs'/f'{a.tag}_p{M.prime}_L{lev}'
    M.export(stem,savejet=True)
    if any(e.is_constant() and e for e in M.eqs):print('UNIT_IDEAL_CONSTANT',flush=True);break
    if info['terms']+info['Xterms']>a.stop_terms:print('TERM_CAP_UNDECIDED',flush=True);break
