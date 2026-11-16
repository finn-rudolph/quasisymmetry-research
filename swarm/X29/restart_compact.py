"""Dynamic polynomial contexts for X29 invariant parameter prolongation.

This changes only the representation: a variable is dropped iff absent
from EVERY reconstructed jet and residual and is not a protected unit or
low coordinate. Future symbol coordinates are reintroduced at their stage.
"""
import argparse
import gzip
import json
import time
from pathlib import Path
from flint import fmpq_mpoly_ctx, nmod_mpoly_ctx, fmpq_mpoly, nmod_mpoly
from restart_projected import ProjectedModel
from parametric_model import ParametricModel


class CompactProjectedModel(ProjectedModel):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.master_names = list(self.names)
        self.master_kernel_names = {lev: [self.names[j] for j in vv]
                                    for lev, vv in self.kvars.items()}
        self.context_history = []

    def compact_context(self, next_level=None):
        old_names = self.names
        retained = {old_names[j] for j in self.protected}
        for f in self.X + self.eqs:
            retained.update(old_names[j] for j,d in enumerate(f.degrees()) if d > 0)
        if hasattr(self.a, 'degrees'):
            retained.update(old_names[j] for j,d in enumerate(self.a.degrees()) if d > 0)
        if next_level is not None:
            retained.update(self.master_kernel_names[next_level])
        names = [n for n in self.master_names if n in retained]
        if names == old_names:
            return
        assert names, 'At least the protected W pair is present'
        start = time.time()
        C = (nmod_mpoly_ctx.get(names,self.prime,ordering='degrevlex') if self.prime
             else fmpq_mpoly_ctx.get(names,ordering='degrevlex'))
        old_index = {name:j for j,name in enumerate(old_names)}
        inds = [old_index.get(name) for name in names]
        omitted = [j for j,name in enumerate(old_names) if name not in retained]
        def convert(f):
            if not hasattr(f,'degrees'):
                return f
            assert all(f.degrees()[j] <= 0 for j in omitted)
            return C.from_dict({tuple(m[j] if j is not None else 0 for j in inds): c
                                for m,c in f.to_dict().items()})
        self.X = [convert(f) for f in self.X]
        self.eqs = [convert(f) for f in self.eqs]
        self.a = convert(self.a)
        self.protected = [names.index(old_names[j]) for j in self.protected]
        self.pairs = [(names.index(old_names[a]),names.index(old_names[b])) for a,b in self.pairs]
        self.kvars = {lev:[names.index(n) for n in vv if n in names]
                      for lev,vv in self.master_kernel_names.items()}
        if next_level is not None:
            assert len(self.kvars[next_level]) == len(self.master_kernel_names[next_level])
        self.ctx, self.names = C,names
        self.context_history.append(dict(next_level=next_level,old_variables=len(old_names),
                                         new_variables=len(names),seconds=time.time()-start))
        print('CONTEXT',json.dumps(self.context_history[-1]),flush=True)

    def step(self,lev,compatibility_only=False):
        self.compact_context(lev)
        result = super().step(lev,compatibility_only)
        self.compact_context()
        result['context_variables'] = len(self.names)
        return result

    def checkpoint(self,stem,kwargs):
        """Portable exact X checkpoint; each uncompressed JSON shard <1.6 MB."""
        fields = ['names','pairs','protected','kvars','kernel_coordinates','pivot_records',
                  'symbol_denominators','stats','context_history','chart_substitution']
        meta = {key:getattr(self,key) for key in fields if hasattr(self,key)}
        meta['constructor_kwargs'] = kwargs
        meta['equations'] = [str(f) for f in self.eqs]
        meta['a'] = str(self.a)
        meta['X_parts'] = []
        part, size = [], 0
        def save():
            name = stem+'.X_'+str(len(meta['X_parts']))+'.json.gz'
            encoded = json.dumps(part).encode()
            assert len(encoded) < 1900000
            with gzip.open(name,'wb') as f:
                f.write(encoded)
            meta['X_parts'].append(name)
        for j,polynomial in enumerate(self.X):
            if not polynomial:
                continue
            text = str(polynomial)
            for offset in range(0,len(text),1400000):
                fragment = text[offset:offset+1400000]
                if part and size+len(fragment)>1500000:
                    save(); part,size=[],0
                part.append([j,fragment]); size+=len(fragment)+24
        if part:
            save()
        # Equation metadata may also require chunking; do not exceed cap.
        encoded = json.dumps(meta)
        files=[]
        for i in range(0,len(encoded),1500000):
            path = stem+'.meta_'+str(len(files))+'.json.gz'
            with gzip.open(path,'wt') as stream:
                stream.write(encoded[i:i+1500000])
            files.append(path)
        Path(stem+'.checkpoint.json').write_text(json.dumps(dict(metadata_parts=files),indent=2))

    @classmethod
    def restore(cls,path):
        index=json.loads(Path(path).read_text())
        text=''
        for part in index['metadata_parts']:
            with gzip.open(part,'rt') as f: text+=f.read()
        meta=json.loads(text)
        obj=cls(**meta['constructor_kwargs'])
        obj.span=True
        obj.names=meta['names']
        obj.ctx=(nmod_mpoly_ctx.get(obj.names,obj.prime,ordering='degrevlex') if obj.prime
                 else fmpq_mpoly_ctx.get(obj.names,ordering='degrevlex'))
        Poly=nmod_mpoly if obj.prime else fmpq_mpoly
        texts={}
        for part in meta['X_parts']:
            with gzip.open(part,'rt') as f:
                for j,fragment in json.load(f): texts[j]=texts.get(j,'')+fragment
        obj.X=[Poly(texts.get(j,'0'),obj.ctx) for j in range(obj.S.nunk)]
        obj.eqs=[Poly(v,obj.ctx) for v in meta['equations']]
        obj.a=Poly(meta['a'],obj.ctx)
        for key in ['pairs','protected','kernel_coordinates','pivot_records','symbol_denominators',
                    'stats','context_history','chart_substitution']:
            if key in meta: setattr(obj,key,meta[key])
        obj.kvars={int(lev):vv for lev,vv in meta['kvars'].items()}
        return obj,meta['constructor_kwargs']


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--stage',type=int,default=11)
    ap.add_argument('--pars',default='1,1,1,1,1')
    ap.add_argument('--free',default='s')
    ap.add_argument('--localize',default='s')
    ap.add_argument('--relations',default='')
    ap.add_argument('--prime',type=int,default=32003)
    ap.add_argument('--tag',default='restart_compact_s')
    ap.add_argument('--check',action='store_true')
    ap.add_argument('--checkpoint-from',type=int,default=9)
    ap.add_argument('--resume')
    args=ap.parse_args()
    kw=dict(L=args.stage,pars=args.pars.split(','),free=list(filter(None,args.free.split(','))),
            prime=args.prime,localize=list(filter(None,args.localize.split(','))),
            relations=dict(s.split('=',1) for s in args.relations.split(';') if s))
    if args.resume:
        model,kw=CompactProjectedModel.restore(args.resume)
        first=model.stats[-1]['level']+1
        assert not args.check
    else:
        model=CompactProjectedModel(**kw);first=3
    model.span=True
    reference=ParametricModel(**kw) if args.check else None
    if reference: reference.span=True
    audit=[]
    for lev in range(first,kw['L']+1):
        final=lev==kw['L']
        model.step(lev,final)
        if reference: reference.step(lev,final)
        if lev==3:
            model.use_rank_chart()
            if reference: reference.use_rank_chart()
        if reference:
            # Names retain their relative order, so printed normal forms agree.
            assert list(map(str,model.X))==list(map(str,reference.X)),('X mismatch',lev)
            assert list(map(str,model.eqs))==list(map(str,reference.eqs)),('equation mismatch',lev)
            audit.append(dict(level=lev,equations_identical=True,jets_identical=True,
                              context_variables=len(model.names)))
        stem='swarm/X29/runs/'+args.tag+'_L'+str(lev)
        model.export(stem)
        if lev>=args.checkpoint_from and not final:
            model.checkpoint(stem,kw)
    if reference:
        Path('swarm/X29/runs/'+args.tag+'_audit.json').write_text(json.dumps(audit,indent=2))


if __name__=='__main__': main()
