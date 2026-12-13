"""Exact angular subvariety at x=0 under the k=infinity compactification."""
from end_fast import *
class AngularVariety(End):
 def angular(self,case=0):
    self.init()
    g=self.g
    v,a,b,s,y,k,z=[g[i] for i in 'v a b s y K z'.split()]
    t=v+1; r=b-2*v;B=b+2
    P=16*r*r-(3*y*y+16*y+32)*t*t+2*(y+4)**2
    S=(y/4-2)*b-t*y*y/16-v*y-y/2
    mp=dict(x=self.zero,a=-y/4,s=S)
    FF=self.ff
    def red(f):return divmod(self.map(f,**mp),P)[1]
    for f in [self.R]+[self.D(f,FF) for f in [P,a+y/4,s-S,g['x']]]:
        h=red(f)
        assert not h,h
    print('angular invariant graph PASS',flush=True)
    print('r evol',red(self.D(r,FF)),flush=True)
    for pt in [0,1]:
        for val in ([1,3] if pt else [0]):
            # y=-4, a=1, B=val, s_actual=-3B+3t
            env=dict(x=0,v=pt-1,b=val-2,s=4-3*val+3*pt,y=-4,a=1,K=0)
            vs=self.vars
            assert all(not h.subs(env) for h in FF.values())
            M=sp.Matrix([[sp.expand(expr(self,h.derivative(self.idx[i]).subs(env))) for i in vs] for h in [FF[k] for k in vs]])
            L=sp.Matrix([[expr(self,self.R.derivative(self.idx[i]).subs(env)) for i in vs]])
            V=sp.Matrix.vstack(*[L*M**i for i in range(8)])
            print('point',pt,val,'matrix',M,flush=True)
            print('spec',sp.factor(M.charpoly().as_expr()),'R',L,'rank',V.rank(),flush=True)
            for lam,m,U in M.eigenvects():
                if lam.is_Rational:print('eig',lam,m,[(list(h),(L*h)[0]) for h in U],flush=True)
if __name__=='__main__':AngularVariety('u').angular()
