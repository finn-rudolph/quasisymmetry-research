"""Same exact model with quotient reductions by already retained equations.
Each remainder replacement differs by an explicit ideal member; no divisor
other than field constants is inverted, no components excluded.
"""
import argparse,json,time
from mhs_model import MHSModel,ROOT,span_reduce,tracked_eliminate

class ReducedModel(MHSModel):
    def remainder(self,f,eqs):
        for g in eqs:
            if f and g and f.total_degree()>=g.total_degree():
                f=divmod(f,g)[1]
        return f
    def eliminate(self,lev):
        count=0
        for iteration in range(5):
            before=(len(self.eqs),sum(len(f) for f in self.eqs))
            self.eqs,self.X,n=tracked_eliminate(self.eqs,self.X,self.ctx,[self.names.index(n) for n in self.free],[],self.pivots,lev)
            count+=n
            self.eqs=span_reduce(self.eqs,self.ctx,self.prime,cap=8000)
            ordered=sorted(self.eqs,key=lambda f:(int(f.total_degree()),len(f)))
            eqs=[]
            for f in ordered:
                rem=self.remainder(f,eqs)
                if rem:eqs.append(rem)
            self.eqs=eqs
            after=(len(self.eqs),sum(len(f) for f in self.eqs))
            if before==after:break
        changed=saved=0
        for j,f in enumerate(self.X):
            if f and self.eqs:
                rem=self.remainder(f,self.eqs)
                if len(rem)<=len(f) and rem!=f:
                    saved+=len(f)-len(rem);changed+=1;self.X[j]=rem
        print('QUOTIENT',json.dumps(dict(level=lev,jet_coefficients_changed=changed,jet_terms_saved=saved,equations=len(self.eqs))),flush=True)
        return count

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--stage',type=int,default=12);ap.add_argument('--prime',type=int,default=32003)
    ap.add_argument('--pars',default='1,2,1,1,2,1,3');ap.add_argument('--free',default='');ap.add_argument('--tag',default='reduced_generic')
    ap.add_argument('--full-final',action='store_true');ap.add_argument('--stop-terms',type=int,default=1000000);ap.add_argument('--savejet',action='store_true')
    a=ap.parse_args();M=ReducedModel(a.stage,a.pars.split(','),a.prime,list(filter(None,a.free.split(','))))
    assert not any(M.residual(2,True)[1]);print('Z2_PASS',flush=True)
    for lev in range(3,a.stage+1):
        info=M.step(lev,lev==a.stage and not a.full_final)
        M.export(ROOT/'runs'/f'{a.tag}_p{a.prime}_L{lev}',a.savejet)
        if any(e.is_constant() and e for e in M.eqs):print('UNIT_IDEAL_CONSTANT',flush=True);break
        if info['terms']+info['Xterms']>a.stop_terms:print('TERM_CAP_UNDECIDED',flush=True);break
if __name__=='__main__':main()
