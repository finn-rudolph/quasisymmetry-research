"""M296: raw coefficients c_0, c_1 of the degree-d curl in X312's metric recurrence (V), before the algebraic
solve of c_1.  R_{d+1,0} = c_0 + D f - (2p+dX) f with f = c_1/d  (b=1).  Prints d=1 explicitly."""
import sys
from swarm.X312 import metric as M
r,m=M.rankone("V")
raw={}
orig_step=M.Metric.step
def step(self,d):
    r=self.r
    E=self.E(self.block(),d-1)
    self.high=d
    h=self.h
    h[0,0][d]=self.solve11(d,E)
    det=(self.det(self.block())-self.volume*self.volume)[d]
    h[1,1][d]=-r.red(self.K*det)
    pv=r.red(self.ik*E[1,1]+r.diff(h[1,1][d],self.znames[0])/2)
    h[0,1][d]=pv.integral(r.idx[self.znames[1]])
    G=self.F(self.block(),d)
    def coef(f,j):
        return r.coeff(f,**{self.znames[0]:d-1-j,self.znames[1]:j})
    row=[coef(G[0],0)/d]+[coef(G[1],j-1)/j for j in range(1,d+1)]
    raw[d]=(row[0],row[1])
    for k in h: h[k].pop(d,None)
    return orig_step(self,d)
M.Metric.step=step
rows=m.run()
for d,(c0,c1) in raw.items():
    print('d',d,'c0 terms',len(c0),'c1 terms',len(c1))
print('c1(d=1) =',raw[1][1])
print('c0(d=1) =',raw[1][0])
f=raw[1][1]
chk=r.red(raw[1][0]+r.D(f)-(2*r.g['p0']+r.X)*f-rows[2,0])
print('check R20 = c0 + Df-(2p+X)f :',chk==0)
print('c1(d=2) =',raw[2][1])
