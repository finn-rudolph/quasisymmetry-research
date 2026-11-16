"""Complete invariant MHS chart W!=0, using explicit Laurent coordinates.
W is never assigned a numerical value. Inverse relation accompanies export.
"""
import argparse,json
from mhs_model import MHSModel,ROOT,tracked_eliminate,span_reduce
from model import laurent_reduce

class RankModel(MHSModel):
    def __init__(self,*a,**kw):
        super().__init__(*a,**kw)
        self.master_names=self.free+['rankW','ivW']+[n for lev in self.knames for n in self.knames[lev]]
        self.compact(3)
    def compact(self,nextlev=None):
        keep=self.free
        self.free=keep+['rankW','ivW']
        try:super().compact(nextlev)
        finally:self.free=keep
    def pairs(self):return [(self.names.index('rankW'),self.names.index('ivW'))]
    def red(self,f):return laurent_reduce(f,self.pairs(),self.ctx)
    def residual(self,lev,alllevels=False):
        ri,v=super().residual(lev,alllevels)
        return ri,[self.red(f) for f in v]
    def eliminate(self,lev):
        count=0
        while True:
            self.eqs=[self.red(f) for f in self.eqs]
            self.X=[self.red(f) for f in self.X]
            protected=[self.names.index(n) for n in self.free+['rankW','ivW']]
            self.eqs,self.X,n=tracked_eliminate(self.eqs,self.X,self.ctx,protected,self.pairs(),self.pivots,lev)
            count+=n;before=len(self.eqs)
            self.eqs=span_reduce(self.eqs,self.ctx,self.prime,cap=12000)
            if len(self.eqs)==before:break
        return count
    def rank_chart(self):
        R,f=self.fields(3);G=R.dot(f['B'],R.grad(f['F']),1)
        delta=f['B'][2].get((1,0,0),self.ctx.constant(0))
        W=2*delta*G.get((0,1,0),self.ctx.constant(0))
        self.eqs.append(W-self.ctx.gen(self.names.index('rankW')))
        n=self.eliminate(3);self.compact()
        print('RANK_CHART',json.dumps(dict(substitutions=n,equations=len(self.eqs),W_fixed=False)),flush=True)
    def export(self,stem,savejet=False):
        guard=self.ctx.gen(self.names.index('rankW'))*self.ctx.gen(self.names.index('ivW'))-1
        self.eqs.append(guard)
        super().export(stem,savejet)
        self.eqs.pop()
        path=__import__('pathlib').Path(str(stem)+'.json');data=json.loads(path.read_text())
        data['coverage']='All higher coefficients free on the COMPLETE W!=0 chart; constant/explicit-W-unit pivots only, W never fixed.'
        data['rank_chart']=dict(W='B0 dot (grad F cross grad(B.grad F))',inverse_relation='rankW*ivW-1',W_fixed=False)
        path.write_text(json.dumps(data,indent=2)+'\n')

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--stage',type=int,default=12);ap.add_argument('--prime',type=int,default=32003)
    ap.add_argument('--pars',default='1,2,1,1,2,1,3');ap.add_argument('--free',default='');ap.add_argument('--tag',default='rank_generic')
    ap.add_argument('--full-final',action='store_true');ap.add_argument('--stop-terms',type=int,default=1000000);ap.add_argument('--savejet',action='store_true')
    a=ap.parse_args();M=RankModel(a.stage,a.pars.split(','),a.prime,list(filter(None,a.free.split(','))))
    assert not any(M.residual(2,True)[1]);print('Z2_PASS',flush=True)
    for lev in range(3,a.stage+1):
        info=M.step(lev,lev==a.stage and not a.full_final)
        if lev==3:M.rank_chart()
        M.export(ROOT/'runs'/f'{a.tag}_p{a.prime}_L{lev}',a.savejet)
        if any(e.is_constant() and e for e in M.eqs):print('UNIT_IDEAL_CONSTANT',flush=True);break
        if info['terms']+info['Xterms']>a.stop_terms:print('TERM_CAP_UNDECIDED',flush=True);break
if __name__=='__main__':main()
