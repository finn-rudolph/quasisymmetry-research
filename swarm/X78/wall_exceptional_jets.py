"""Exact stationary square-root wall jets in T and polynomial log(T) coefficients."""
import argparse
from functools import lru_cache
from collections import defaultdict
from flint import fmpq as Q, fmpq_mpoly_ctx
from wall_harmonics import Harmonics, PARAMS
from wall_exceptional import ROWS
from qslib import singular


class Jets:
    def __init__(self,B,R,order,logs):
        self.B,self.R,self.order=B,R,order
        self.harm=Harmonics(order+5)
        names=['b','invb','v',*sorted(set(PARAMS)-{'hF'})]
        if B is None:
            names.append('amp')
        for j in range(1,order+1):
            for stem in ('x','l','z'):
                names.extend(stem+str(j)+'_'+str(k) for k in range(logs.get(j,0)+1))
        ring=self.ring=fmpq_mpoly_ctx.get(tuple(names))
        self.g=dict(zip(names,ring.gens()))
        self.zero=ring.constant(0);self.one=ring.constant(1);self.zidx=2
        self.env={k:(v,) for k,v in self.g.items() if k in PARAMS or k=='b'}
        self.env['hF']=(self.one,)
        for stem,v0 in [('x',1),('l',R),('z',self.g['amp'] if B is None else 1 if B==1 else 2)]:
            vals=[v0*self.one]
            for j in range(1,order+1):
                vals.append(sum((self.g[stem+str(j)+'_'+str(k)]*self.g['v']**k for k in range(logs.get(j,0)+1)),self.zero))
            if stem=='x':self.env['x']=tuple(vals)
            else:
                for i in range(7):
                    self.env[stem+str(i)]=tuple(vals)
                    vals=[j*v+v.derivative(self.zidx) for j,v in enumerate(vals)]
        self.raw_names=self.harm.ring.names()

    @lru_cache(None)
    def product(self,vs):
        if not vs:return (self.one,)
        return self.mul(self.product(vs[:-1]),self.env[vs[-1]])

    def mul(self,a,b):
        out=[self.zero for j in range(min(self.order+1,len(a)+len(b)-1))]
        for i,x in enumerate(a):
            for j,y in enumerate(b[:len(out)-i]):
                if x and y:out[i+j]+=x*y
        return tuple(out)

    def slope(self):
        x,z,l=(self.env[k] for k in ('x','z0','l0'))
        dx=[j*v+v.derivative(self.zidx) for j,v in enumerate(x)]
        xx=self.mul(x,x);lp=self.mul(l,dx)
        return tuple((self.one if i==0 else self.g['b']*z[i-1])-xx[i]+lp[i]/2 for i in range(self.order+1))

    def evalrow(self,key):
        _,layers=self.harm.row(key)
        skip=next(i for i,f in enumerate(layers) if f)
        assert len(layers)>=skip+self.order+1,(key,skip)
        result=[self.zero]*(self.order+1)
        for i,f in enumerate(layers[skip:skip+self.order+1]):
            for ex,cf in f.terms():
                vs=tuple(name for name,power in zip(self.raw_names,ex) for _ in range(power))
                coeffs=self.product(vs)
                for j,term in enumerate(coeffs[:self.order-i+1]):
                    result[i+j]+=cf*term
        return result

    def coefficients(self,f):
        grouped=defaultdict(dict)
        for exp,cf in f.terms():
            exp=list(exp);power=exp[self.zidx];exp[self.zidx]=0
            grouped[power][tuple(exp)]=cf
        return {i:self.ring.from_dict(terms) for i,terms in grouped.items()}


def run(B,R,order,logs,keys,last=False):
    m=Jets(B,R,order,logs)
    eq={('guard',0,0):m.g['b']*m.g['invb']-1}
    for name in ('slope',*keys):
        arr=m.slope() if name=='slope' else m.evalrow(name)
        for i,p in enumerate(arr):
            for k,f in m.coefficients(p).items():
                if f:eq[(name,i,k)]=f
        print(name,'terms through order',order,[len(p) for p in arr],flush=True)
    # Substitute constant unit pivots before the exact Groebner / lift check.
    # Each substitution solves an actual equation for its variable.
    names=list(m.ring.names());g=list(m.ring.gens())
    elim=[]
    while True:
        best=None
        for key,f in eq.items():
            if f.is_constant():
                print('UNIT',key,f,'after',elim,flush=True);return
            for idx,dg in enumerate(f.degrees()):
                if dg==1:
                    unit=f.derivative(idx)
                    if unit.is_constant() and unit:
                        score=(len(f),-idx)
                        if best is None or score<best[0]:best=(score,key,idx,unit)
        if best is None:break
        _,key,idx,u=best
        f=eq.pop(key);den=u.leading_coefficient()
        env=list(g);env[idx]=g[idx]-f/den
        eq={k:h for k,v in eq.items() if (h:=v.compose(*env))}
        elim.append((str(key),names[idx]))
    if not eq:
        print('compatible after linear eliminations',elim,flush=True);return
    used=[i for i in range(len(g)) if any(f.degrees()[i]>0 for f in eq.values())]
    print('remaining equations',len(eq),'variables',[names[i] for i in used],'eliminated',elim,flush=True)
    print('remaining sizes',[(str(k),len(f)) for k,f in eq.items()],flush=True)
    cmd=singular.ring(0,[names[i] for i in used])+'\nideal I='+','.join(str(f) for f in eq.values())+'; ideal G=std(I);\n'
    if last and len(eq)>1:
        cmd+=f'ideal prev=I[1..{len(eq)-1}]; ideal prevG=std(prev); poly finalnf=reduce(I[{len(eq)}],prevG); short=0; print("LAST "+string(finalnf));\n'
    cmd+=singular.emit('dim','dim(G)')+'\n'+singular.emit('size','size(G)')+'\n'
    cmd+='if(reduce(1,G)==0){ideal one=1; matrix A=lift(I,one);matrix product=matrix(I)*A;\n'
    cmd+=singular.emit('unit','product[1,1]==1')+'\n}else{short=0;int i;for(i=1;i<=size(G);i++){print("BASIS "+string(G[i]));}}\n'
    out=singular.run(cmd,timeout=90,max_rss_gb=2)
    print(out.summary(),out.values,flush=True)
    if not out.ok:print(out.error_lines[:6]);raise SystemExit(3)
    for line in out.output.splitlines():
        if line.startswith(('BASIS ','LAST ')):print(line[:800],flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('B',type=int,choices=[1,4]);ap.add_argument('R',choices=['2','4/3'])
    ap.add_argument('order',type=int)
    ap.add_argument('--log',action='append',nargs=2,type=int,default=[],metavar=('ORDER','DEGREE'))
    ap.add_argument('--rows',nargs='+',default=ROWS)
    ap.add_argument('--last',action='store_true')
    args=ap.parse_args();run(args.B,Q(args.R),args.order,dict(args.log),args.rows,args.last)
