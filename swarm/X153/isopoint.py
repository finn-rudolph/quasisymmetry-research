"""At the singular point u=-1/2 on the isotropic branch."""
from hnormal import *
Q=sp.Rational
class IsoPoint(Horizon):
 def init(self):
    self.extend()
    j,u,v,a,b,s,y,w,d=[self.g[k] for k in 'J u v a b s y K d'.split()]
    mp=dict(u=u-fmpq(1,2),v=-j*(v-fmpq(1,2)),a=a-fmpq(1,2),b=j*(b-fmpq(3,2)),s=j*(s-fmpq(3,2)))
    self.vars='u v a b s y K'.split()
    self.wt={k:1 for k in self.vars}
    def shift(n,f):return self.map(f,**mp)*1 if n not in ['b','s','v'] else self.red(self.map(f,**mp)*(j if n=='v' else -j))
    self.ff=ff={k:shift(k,f) for k,f in self.field.items()}
    self.R=self.map(self.R,**mp)
    for k,f in {**ff,'R':self.R}.items():assert min(self.parts(f),default=1)>=1
    self.M=M=sp.Matrix([[expr(self,self.parts(ff[k])[1].derivative(self.idx[h]),{'J':sp.I}) for h in self.vars] for k in self.vars])
    self.L=L=sp.Matrix([[expr(self,self.parts(self.R)[1].derivative(self.idx[h]),{'J':sp.I}) for h in self.vars]])
    print('spec',sp.factor(M.charpoly().as_expr()),flush=True)
    V=L
    for i in range(6):V=V.col_join(L*M**(i+1))
    Z=V[:,[0,1,2,3,4,6]]
    print('rank w/o y',Z.rank(),Z.rref()[1],'ker',[list(h) for h in Z.nullspace()],flush=True)
    print('full d=-9/4',V.subs({'d':-Q(9,4)}).rank(),flush=True)
    print('full at 0',V.subs({'d':0}).rank(),flush=True)
 def series(self,N=12):
    d0=-Q(9,4)
    M=self.M.subs({'d':d0})
    g=self.g
    t,P,Y,W=[g[k] for k in 'c x m z'.split()]
    subs={'d':fmpq(-9,4)}
    F=[self.ff[k].subs(subs) for k in self.vars]
    R=self.R.subs(subs)
    self.wt=dict(c=1)
    sol={k:self.zero for k in self.vars}
    self.rems={}
    for i in range(1,N+1):
        def val(f):
            out=self.zero
            for mon,C in f.to_dict().items():
                num=self.ctx.constant(C)
                for k,p in zip(self.names,mon):
                    if p:num=self.cut(num*sol.get(k,g[k])**int(p),i)
                out+=num
            return self.parts(out).get(i,self.zero)//(t**i)
        rhs=[-val(f) for f in F]
        Q0=M+sp.eye(7)*i
        if i in (2,3,6):
            rule={2:{'y':1},3:{'u':1,'v':-1},6:{'K':1}}[i]
            Q0=Q0.col_join(sp.Matrix([[rule.get(k,0) for k in self.vars]]))
            rhs.append({2:Y,3:P,6:W}[i])
        ind=Q0.T.rref()[1]
        X=Q0[ind,:].inv()
        def dot(co,V):return sum((fmpq(int(e.p),int(e.q))*f for e,f in zip(co,V)),self.zero)
        result=[dot(row,[rhs[j] for j in ind]) for row in X.tolist()]
        for row,h in zip(Q0.tolist(),rhs):assert dot(row,result)==h
        for k,f in zip(self.vars,result):sol[k]+=f*t**i
        rem=val(R)
        self.rems[i]=rem
        if rem:print('res',i,rem,flush=True)
if __name__=='__main__':
 q=IsoPoint();q.init();q.series(int(sys.argv[1]))
