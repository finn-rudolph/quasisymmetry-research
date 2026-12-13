"""Exact elimination in the two moving families from the ten rows.
No saved profile substitutions. w=k', om=omega, A and I2 are symbolic.
"""
from swarm.X87.boozer import ellipse, Geometry, Sources, PROFILES
from flint import fmpq_mpoly_ctx
import sys
class Family:
    def __init__(self,j):
        self.mult=j
        self.r=r=ellipse(j)
        self.geo=Geometry(r,Sources(r))
        self.geo.first()
        self.names=['Ai','omi','A','om']+PROFILES
        self.ctx=c=fmpq_mpoly_ctx.get(self.names)
        self.g=g=dict(zip(self.names,c.gens()))
        self.idx={t:i for i,t in enumerate(self.names)}
        self.rules=[g['Ai']*g['A']-1,g['omi']*g['om']-1]
        self.Z,self.U=c.constant(0),c.constant(1)
        self.sub=dict(g)
        self.eqs={}
        self.raw={}
        self.moves=[]
    def red(self,p):
        for f in self.rules:p=divmod(p,f)[1]
        return p
    def invert(self,p):
        if len(p)!=1:return None
        (mon,c),=p.to_dict().items()
        if any(mon[4:]):return None
        return self.ctx.from_dict({mon[2:4]+mon[:2]+mon[4:]:1/c})
    def collect(self,nm,f):
        r=self.r
        assert all(d<=0 or n in self.names or n in ['w','L','k'] for d,n in zip(f.degrees(),r.names))
        tmp={}
        for mon,val in f.to_dict().items():
            j=mon[r.idx['k']]-mon[r.idx['L']]
            i=mon[r.idx['w']]
            assert i<2
            key=(nm,j,i)
            y=(0,)+tuple(mon[r.idx[n]] for n in self.names[1:])
            obj=tmp.setdefault(key,{})
            assert y not in obj
            obj[y]=val
        return {k:self.ctx.from_dict(h) for k,h in sorted(tmp.items())}
    def replace(self,p,d):
        return self.red(p.compose(*[d.get(v,self.g[v]) for v in self.names]))
    def add(self,m,keep=None):
        rows=self.geo.level(m)
        print('family',self.mult,'level',m,'raw terms',[(k,len(y)) for k,y in rows.items()],flush=True)
        for nm,f in rows.items():
            for key,u in self.collect(nm,f).items():
                self.raw[key]=u
                if keep and not keep(key):continue
                v=self.replace(u,self.sub)
                if v:self.eqs[key]=v
    def pivot(self,key,n):
        y=self.eqs[key]
        c=y.derivative(self.idx[n])
        t=self.invert(c)
        assert t is not None and self.red(t*c)==1
        f=self.red((self.g[n]*c-y)*t)
        assert f.degrees()[self.idx[n]]<=0
        print('pivot',key,n,c,'terms',len(f),flush=True)
        self.moves.append((key,n))
        self.sub={k:self.replace(p,{n:f}) for k,p in self.sub.items()}
        dd={k:self.replace(p,{n:f}) for k,p in self.eqs.items()}
        self.eqs={k:v for k,v in dd.items() if v}
        assert key not in self.eqs
    def auto(self,names):
        names=names.split()
        while names:
            best=None
            for key,u in self.eqs.items():
                for n in names:
                    c=u.derivative(self.idx[n])
                    if self.invert(c) is None:continue
                    score=(len(u),sum(c.degrees()),key,n)
                    if not best or score<best:best=score
            if not best:break
            _,_,key,n=best
            self.pivot(key,n)
            names.remove(n)
        print('unsolved',names,flush=True)
    def show(self,cap=440):
        for k,v in self.eqs.items():
            tags=[t for t in PROFILES if v.degrees()[self.idx[t]]>0]
            print('constraint',k,len(v),tags,str(v)[:cap],flush=True)
    def coefficient(self,nm,j,i=0):
        return self.eqs.get((nm,j,i),self.Z)
    def build4(self,detail=0):
        self.add(2)
        self.add(3)
        self.auto("b11 b20 b02 pp c21 c30 j2 I4 c12")
        if detail:self.show()
        self.add(4)
        self.auto("e31 e13 e22 e40 e04 pp2")
        if detail:self.show()
if __name__=='__main__':
    a=Family(int(sys.argv[1]))
    a.build4(1)
    if len(sys.argv)>2:
        a.add(5)
        a.show(200)
