"""First-pair signed section at P, keeping quadratic U. R only."""
from boundary import sp,expr
from end2 import Lift
from unstable import Expansion


class First(Lift):
    def point(self,*args):
        return dict(super().point(*args) if not self.P else super().point(),u=0,z=0)

    def section(self,atP=True,second=''):
        self.P=atP
        self.lift()
        self.vars='y v a b s u z'.split()
        y,t,a,b,s,U,F=(self.g[k] for k in self.vars)
        common=dict(x=0,K=0)
        self.FF=V={k:self.FF[k].subs(common) for k in self.vars[:5]}
        lam=a-b*t
        V.update(u=(2-2*a-3*lam)*U,z=(2-2*a-lam)*F)
        Omega=t*t*b*y/4-t*a*a-t*a*y/4+t*b*b-2*a*b+2*b-s
        self.R0=self.R0.subs(common)+2*U+Omega*F
        jets=[t]
        for i in (1,2,3):
            jets.append(self.D(jets[-1],V)+i*lam*jets[-1])
        _,T1,T2,T3=jets
        assert T1==a*t-b
        S=self.N0.subs(common)+4*(lam-2)*U/15+2*((4-2*lam)*T1-4*T2+T3)*F/15
        self.N0={'':self.zero,'N':S,'H':self.D(S,V)+(2*a+5*lam)*S}[second]

    def spec(self,g):
        T=Expansion(self,1,g)
        M=T.M[:7,:]
        L=T.M[7:,:]
        ker=sp.Matrix.vstack(*[L*M**i for i in range(7)]).nullspace()
        K=sp.Matrix.hstack(*ker)
        piv=K.T.rref()[1]
        P=K[piv,:].inv()*(M*K)[piv,:]
        assert K*P==M*K
        print('gamma',g,'allowed spectrum',sp.factor(P.charpoly().as_expr()),flush=True)
        print('positive',[(e,[list(K*v) for v in vec]) for e,_,vec in P.eigenvects() if e>0],flush=True)

def check(N=12,second=''):
    q=First('u')
    q.section(second=second)
    q.spec(3)
    q.P=False
    for j in [1,2,3]:q.spec(j)
    q.P=True
    T=Expansion(q,N,3)
    X,Y,V,W,d,h=T.ctx.gens()
    T.free={1:[('y',Y),('s',X)],2:[('v',V),('a',W),('b',d)]}
    T.solve(False)
    for i,row in enumerate(T.by,1):
        if row:print(i,[f.factor() if len(f)<22 else len(f) for f in row],flush=True)
    print('F2,U4',T.xs['z'][2],T.xs['u'][4],flush=True)
    return T

if __name__=='__main__':check()
