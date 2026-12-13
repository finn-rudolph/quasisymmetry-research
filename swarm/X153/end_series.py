from iso_end import *
class Curve(End):
 def solve(self,N=6,case=0):
    g=self.g
    t,X,Y,B,V,A,C,W=[g[k] for k in 'c u m z n ni Pi J'.split()]
    # use n,ni for distinct coefficients, without red
    # change variables to avoid multiplication of n*ni
    V=g['b20'];A=g['b11'];W=g['b02']
    self.par='u m z b20 b11 Pi b02 d H'.split()
    self.wt=dict(c=1)
    fs=[self.ff[k] for k in self.vars]
    assert all(not f.degrees()[self.idx['J']]>0 for f in fs+[self.R])
    sol={k:self.zero for k in self.vars}
    self.rows={}
    for i in range(1,N+1):
        def val(f):
            out=self.zero
            for mon,co in f.to_dict().items():
                num=self.ctx.constant(co)
                for k,p in zip(self.names,mon):
                    if p:num=self.cut(num*sol.get(k,g[k])**int(p),i)
                out+=num
            return self.parts(out).get(i,self.zero)//(t**i)
        rhs=[-val(f) for f in fs]
        M=self.M-sp.eye(7)*2*i
        eqs={1:[('x',X),('y',Y),('s',B)],2:[('v',V),('a',A),('b',C)],3:[('K',W)]}.get(i,[])
        for nm,h in eqs:
            M=M.col_join(sp.Matrix([[int(k==nm) for k in self.vars]]))
            rhs.append(h)
        ind=M.T.rref()[1]
        inv=M[ind,:].inv()
        def dot(co,V):return sum((fmpq(int(e.p),int(e.q))*f for e,f in zip(co,V)),self.zero)
        result=[dot(row,[rhs[j] for j in ind]) for row in inv.tolist()]
        for j,(row,h) in enumerate(zip(M.tolist(),rhs)):
            f=dot(row,result)-h
            if f:
                print('resonance',i,j,f,flush=True);self.rows['T',i,j]=f
        for k,h in zip(self.vars,result):sol[k]+=h*t**i
        f=val(self.R)
        self.rows['R',i]=f
        print('res',i,len(f),f if len(f)<41 else '-',flush=True)
    self.sol=sol
if __name__=='__main__':
 q=Curve('u');q.init();q.solve(int(sys.argv[1]))
