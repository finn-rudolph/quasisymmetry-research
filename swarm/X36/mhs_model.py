"""Exact invariant pressure jets. All writes X36; run via swarm/sw run X36.
Uses cleared M19 rows and complete constant top symbol, no variable pivots.
"""
import argparse, gzip, json, sys, time, resource
resource.setrlimit(resource.RLIMIT_CORE,(0,0))
from fractions import Fraction
from pathlib import Path
import numpy as np
from flint import fmpq, fmpq_mpoly_ctx, nmod_mpoly_ctx
sys.path.insert(0,'swarm/M19')
from cart import Cart
sys.path.insert(0,'swarm/X29')
from parametric_model import tracked_eliminate
from model import span_reduce as reference_span_reduce
from symbol import invariant_symbol, invariant_masks

ROOT=Path('swarm/X36')
def span_reduce(eqs,ctx,prime=0,cap=12000):
    # Avoid eagerly converting millions of terms to Python tuples merely
    # to discover that the dense row-reduction cap is exceeded.
    if sum(len(f) for f in eqs)>4*cap:return [f for f in eqs if f]
    return reference_span_reduce(eqs,ctx,prime,cap)


def fq(x):
    q=Fraction(str(x));return fmpq(q.numerator,q.denominator)

class Series:
    def __init__(self,ctx,order):self.C,self.N=ctx,order;self.z=ctx.constant(0)
    def add(self,*fs):
        o={}
        for f in fs:
            for m,v in f.items():o[m]=o.get(m,self.z)+v
        return {m:v for m,v in o.items() if v}
    def scale(self,f,v):return {m:a*v for m,a in f.items() if a*v}
    def mul(self,f,g,cap=None):
        n=self.N if cap is None else cap;o={}
        for m,a in f.items():
            for k,b in g.items():
                mm=tuple(m[j]+k[j] for j in range(3))
                if sum(mm)<=n:o[mm]=o.get(mm,self.z)+a*b
        return {m:v for m,v in o.items() if v}
    def d(self,f,j):
        o={}
        for m,a in f.items():
            if m[j]:
                mm=list(m);mm[j]-=1;o[tuple(mm)]=a*m[j]
        return o
    def grad(self,f):return [self.d(f,j) for j in range(3)]
    def dot(self,a,b,cap=None):return self.add(*(self.mul(x,y,cap) for x,y in zip(a,b)))
    def cross(self,a,b,cap=None):return [self.add(self.mul(a[j],b[k],cap),self.scale(self.mul(a[k],b[j],cap),-1)) for j,k in ((1,2),(2,0),(0,1))]
    def curl(self,a):return [self.add(self.d(a[k],j),self.scale(self.d(a[j],k),-1)) for j,k in ((1,2),(2,0),(0,1))]
    def div(self,a):return self.add(*(self.d(a[j],j) for j in range(3)))

class MHSModel:
    def __init__(self,L=12,pars=('1','0','1','0','0','0','0'),prime=0,free=()):
        # c,alpha,delta,d,c1,r,q ; c fixed to keep the symbol constant
        assert len(pars)==7
        self.L,self.pars,self.prime=L,list(map(str,pars)),prime
        self.free=list(free);assert set(free)<=set(['alpha','delta','d','c1','r','q'])
        self.S=Cart(L,p=None);self.cm,self.rm=invariant_masks(self.S)
        self.master_names=list(self.free)
        self.knames={lev:[f'k{lev}v{i}' for i in range(lev//2+5)] for lev in range(3,L+1)}
        for vv in self.knames.values():self.master_names+=vv
        self.names=list(self.free)+self.knames[3]
        self.ctx=self.context(self.names)
        C=self.ctx;z=C.constant(0)
        self.X=[z for _ in self.S.cols];self.eqs=[];self.stats=[];self.pivots=[];self.history=[]
        vals={n:(C.gen(self.names.index(n)) if n in free else C.constant(self.scalar(v))) for n,v in zip(['c','alpha','delta','d','c1','r','q'],pars)}
        c,a,de,d,c1,r,q=(vals[n] for n in ['c','alpha','delta','d','c1','r','q'])
        beta=de+1;gamma=a-c-d
        fields={'p':{(1,0,0):C.constant(1),(2,0,0):r*self.scalar('1/2'),(0,2,0):q*self.scalar('1/2'),(0,1,1):-a,(0,0,2):-beta*self.scalar('1/2')},
                'B':[{(0,1,0):a,(0,0,1):beta},{(1,0,0):gamma},{(0,0,0):C.constant(1),(1,0,0):de}],
                'c':{0:c,1:c1},'d':{0:d}}
        for j,(kind,lev,comp,mi) in enumerate(self.S.cols):
            if lev<=2:
                f=fields[kind][comp] if kind=='B' else fields[kind]
                self.X[j]=f.get(self.S.R.mons[mi] if kind in ('p','B') else mi,z)
        self.symbol_cache={}
    def context(self,names):return nmod_mpoly_ctx.get(names,self.prime,ordering='degrevlex') if self.prime else fmpq_mpoly_ctx.get(names,ordering='degrevlex')
    def scalar(self,v):
        v=fq(v)
        return (int(v.numerator)*pow(int(v.denominator),-1,self.prime))%self.prime if self.prime else v
    def compact(self,nextlev=None):
        retained=set(self.free)
        for f in self.X+self.eqs:retained.update(n for n,d in zip(self.names,f.degrees()) if d>0)
        if nextlev:retained.update(self.knames[nextlev])
        names=[n for n in self.master_names if n in retained]
        if not names:names=['dummy']
        if names==self.names:return
        old=self.names;C=self.context(names);inds=[old.index(n) if n in old else None for n in names]
        def cv(f):return C.from_dict({tuple(m[j] if j is not None else 0 for j in inds):c for m,c in f.to_dict().items()})
        self.X=list(map(cv,self.X));self.eqs=list(map(cv,self.eqs));self.ctx,self.names=C,names
        self.history.append(dict(next_level=nextlev,old=len(old),new=len(names)))
    def fields(self,lev):
        C=self.ctx;R=Series(C,lev-1);z=C.constant(0)
        p={};B=[{},{},{}];cv={};dv={}
        for j,(kind,n,comp,mi) in enumerate(self.S.cols):
            v=self.X[j]
            if not v or n>lev:continue
            if kind=='p':p[self.S.R.mons[mi]]=v
            elif kind=='B':B[comp][self.S.R.mons[mi]]=v
            elif kind=='c':cv[mi]=v
            else:dv[mi]=v
        prof={};powers=[{(0,0,0):C.constant(1)}]
        for k in range(1,max([*cv,*dv,0])+1):powers.append(R.mul(powers[-1],p,lev-2))
        for name,co in [('c',cv),('d',dv)]:prof[name]=R.add(*(R.scale(powers[k],v) for k,v in co.items() if k<=lev-2))
        F=R.dot(B,B);gp=R.grad(p);cr=R.cross(gp,B,lev-2)
        N=[R.add(R.mul(prof['c'],b,lev-2),v) for b,v in zip(B,cr)]
        J=R.curl(B);DF=R.mul(prof['d'],F,lev-2)
        E1=[R.add(R.mul(F,j,lev-2),n,R.mul(DF,b,lev-2)) for j,n,b in zip(J,N,B)]
        E2=R.div(B);E3=R.dot(B,gp);Q=R.dot(N,R.grad(F),lev-2)
        return R,dict(E1=E1,E2=E2,E3=E3,Q=Q,F=F,B=B,p=p,N=N)
    def residual(self,lev,alllevels=False):
        _,f=self.fields(lev);z=self.ctx.constant(0)
        ri=np.flatnonzero(self.rm & ((self.S.rowlev<=lev) if alllevels else (self.S.rowlev==lev)))
        return ri,[ (f[k][comp] if k=='E1' else f[k]).get(self.S.R.mons[mi],z) for k,_,comp,mi in (self.S.rows[j] for j in ri)]
    def symbol(self,lev):
        if lev not in self.symbol_cache:self.symbol_cache[lev]=invariant_symbol(self.S,lev,self.pars[0])
        return self.symbol_cache[lev]
    def eliminate(self,lev):
        count=0
        while True:
            self.eqs,self.X,n=tracked_eliminate(self.eqs,self.X,self.ctx,[self.names.index(n) for n in self.free],[],self.pivots,lev)
            count+=n
            before=len(self.eqs)
            self.eqs=span_reduce(self.eqs,self.ctx,self.prime,cap=8000)
            if len(self.eqs)==before:break
        return count
    def step(self,lev,final=False):
        start=time.time();self.compact(lev)
        data=self.symbol(lev);ri,ci,A,M,piv=data
        nr,nc=len(ri),len(ci);rank=len(piv);free=[j for j in range(nc) if j not in piv]
        assert len(free)==len(self.knames[lev]),(lev,len(free))
        _,base=self.residual(lev);z=self.ctx.constant(0)
        transformed=[]
        for i in range(rank if final else 0,nr):
            transformed.append(sum((self.scalar(M[i,nc+j])*base[j] for j in range(nr) if M[i,nc+j] and base[j]),z))
        if final:self.eqs+=transformed
        else:
            for j,n in zip(free,self.knames[lev]):self.X[ci[j]]=self.ctx.gen(self.names.index(n))
            for i,j in enumerate(piv):self.X[ci[j]]=-transformed[i]-sum((self.scalar(M[i,k])*self.X[ci[k]] for k in free if M[i,k]),z)
            self.eqs+=transformed[rank:]
        del base, transformed
        if final:self.X=[v if self.S.collev[j]<=getattr(self,'retain_level',3) else z for j,v in enumerate(self.X)]
        n=self.eliminate(lev)
        if final:self.X=[v if self.S.collev[j]<=getattr(self,'retain_level',3) else z for j,v in enumerate(self.X)]
        self.compact()
        info=dict(level=lev,final=final,rows=nr,cols=nc,symbol_rank=rank,kernel=nc-rank,equations=len(self.eqs),substitutions=n,
                  active=len({n for e in self.eqs for n,d in zip(self.names,e.degrees()) if d>0}),context=len(self.names),
                  terms=sum(len(e) for e in self.eqs),Xterms=sum(len(e) for e in self.X),maxdegree=int(max([e.total_degree() for e in self.eqs] or [0])),seconds=time.time()-start)
        self.stats.append(info);print(json.dumps(info),flush=True);return info
    def export(self,stem,savejet=False):
        stem=str(stem);eqs=[e for e in self.eqs if e]
        active=sorted({j for e in eqs for j,d in enumerate(e.degrees()) if d>0})
        if not active:active=[0]
        names=[self.names[j] for j in active]
        def expr(f):
            parts=[]
            for m,c in f.to_dict().items():
                coef=int(c)%self.prime if self.prime else c
                term=str(coef)
                for j in active:
                    if m[j]:term+='*'+self.names[j]+('^'+str(m[j]) if m[j]!=1 else '')
                parts.append(term)
            return '+'.join(parts).replace('+-','-') or '0'
        text=','.join(names)+'\n'+str(self.prime)+'\n'+',\n'.join(map(expr,eqs or [self.ctx.constant(0)]))+'\n'
        # Chunk large solver inputs to preserve the protocol artifact cap.
        chunks=[]
        for i in range(0,len(text),1500000):
            fn=stem+'.ms.part'+str(len(chunks));Path(fn).write_text(text[i:i+1500000]);chunks.append(fn)
        meta=dict(stage=self.stats[-1]['level'],target=self.L,pars=self.pars,free=self.free,prime=self.prime,
                  variables=names,equation_count=len(eqs),stats=self.stats,pivots=self.pivots,history=self.history,
                  input_parts=chunks,coverage='All invariant higher jet/profile coefficients free; constant pivots only; no rank-two guard imposed.')
        meta['jet_snapshot_scope']=('Final compatibility-only model: saved X entries above level3 are placeholders, not zero constraints; low entries recover the guards. All higher coordinates in the equations remain free.'
            if self.stats[-1]['final'] else 'Full reconstructed jet through the listed stage; entries at future uncomputed stages are placeholders.')
        Path(stem+'.json').write_text(json.dumps(meta,indent=2)+'\n')
        if savejet:
            # Stream the same JSON format: avoid a second whole-jet string
            # alongside millions of polynomial terms in memory.
            def pieces():
                yield '{"names":'+json.dumps(self.names)+',"X":['
                for i,f in enumerate(self.X):
                    yield (',' if i else '')+json.dumps(str(f))
                yield '],"equations":['
                for i,f in enumerate(eqs):
                    yield (',' if i else '')+json.dumps(str(f))
                yield ']}'
            buf='';part=0
            for piece in pieces():
                while piece:
                    take=min(1500000-len(buf),len(piece))
                    buf+=piece[:take];piece=piece[take:]
                    if len(buf)==1500000:
                        with gzip.open(stem+'.jet'+str(part)+'.json.gz','wt') as f:f.write(buf)
                        buf='';part+=1
            if buf:
                with gzip.open(stem+'.jet'+str(part)+'.json.gz','wt') as f:f.write(buf)
        print('EXPORTED '+stem+'.json',flush=True)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--stage',type=int,default=12);ap.add_argument('--prime',type=int,default=32003)
    ap.add_argument('--pars',default='1,0,1,0,0,0,0');ap.add_argument('--free',default='');ap.add_argument('--tag',default='generic')
    ap.add_argument('--full-final',action='store_true');ap.add_argument('--stop-terms',type=int,default=300000);ap.add_argument('--savejet',action='store_true')
    args=ap.parse_args();M=MHSModel(args.stage,args.pars.split(','),args.prime,list(filter(None,args.free.split(','))))
    assert not any(M.residual(2,True)[1]);print('Z2_PASS',flush=True)
    for lev in range(3,args.stage+1):
        info=M.step(lev,lev==args.stage and not args.full_final)
        M.export(ROOT/'runs'/f'{args.tag}_p{args.prime}_L{lev}',args.savejet)
        if any(e.is_constant() and e for e in M.eqs):print('UNIT_IDEAL_CONSTANT',flush=True);break
        if info['terms']+info['Xterms']>args.stop_terms:print('TERM_CAP_UNDECIDED',flush=True);break
if __name__=='__main__':main()
