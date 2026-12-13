"""R alone at the three points over Y=-4 after projecting J as in X159."""
from boundary import sp,expr
from end2 import Lift
from unstable import Expansion


class Project(Lift):
    def point(self,*args):
        return dict(super().point(*args),u=0,z=0)

    def section(self):
        self.lift()
        self.vars='y v a b s u z'.split()
        y,t,a,b,s,U,Z=(self.g[k] for k in self.vars)
        common=dict(x=0,K=0)
        self.FF=F={k:self.FF[k].subs(common) for k in self.vars[:5]}
        lam=a-b*t
        F.update(s=F['s']+Z/2,u=(2-2*a-3*lam)*U-2*t*Z,z=(-2*a-3*lam)*Z)
        self.R0=self.R0.subs(common)+2*U+(8*t-2*b)*Z
        self.N0=self.zero
        for gamma in [1,3]:
            mp=dict(y=-4*self.one,a=self.one,b=gamma*t,s=(3-3*gamma)*t,u=self.zero,z=self.zero)
            for f in [self.R0]+[F[k]-v.derivative(self.idx['v'])*F['v'] for k,v in mp.items()]:
                assert not self.map(f,**mp)


def check():
    q=Project('u')
    q.section()
    for g in (1,2,3):
        T=Expansion(q,10,g)
        M=T.M[:7,:]
        L=T.M[7:8,:]
        ker=sp.Matrix.vstack(*[L*M**i for i in range(7)]).nullspace()
        K=sp.Matrix.hstack(*ker)
        piv=K.T.rref()[1]
        P=K[piv,:].inv()*(M*K)[piv,:]
        assert K*P==M*K
        print('gamma',g,'allowed spectrum',sp.factor(P.charpoly().as_expr()),flush=True)
        print('positive',[(e,[list(K*v) for v in vec]) for e,_,vec in P.eigenvects() if e>0],flush=True)
        X,Y,V,W,d,h=T.ctx.gens()
        T.free={1:{1:[('v',V)]},2:{1:[('z',W)]},3:{1:[('y',Y)],2:[('z',W)],3:[('v',V)]}}[g]
        T.solve(False)
        for i,row in enumerate(T.by,1):
            assert all(not f.derivative(T.names.index('h')) and not f.derivative(T.names.index('d')) for f in row)
            if i<=6 and row:print(i,row,flush=True)
        if g==1:assert not T.rows
        if g==2:
            assert -857000641*W**6/110698168320 in T.by[5]
            print('orders',[(i+1,f) for i,r in enumerate(T.by) for f in r][:1],flush=True)
        if g==3:
            assert all(not f.subs(dict(Y=0,W=0)) for f in T.rows)
            for mp,vars in [(dict(Y=1),'W V'),(dict(Y=0,W=1),'V')]:
                for i in range(4,T.N+1):
                    eq=[expr(T,f.subs(mp)) for row in T.by[:i] for f in row]
                    B=list(sp.groebner(eq,*sp.symbols(vars,seq=True),domain=sp.QQ,order='grevlex'))
                    print('at',mp,'through',i, 'basis', list(map(sp.factor,B)),flush=True)
                    if B==[1]:break
                assert B==[1]


if __name__=='__main__':check()
