"""Adjoint of the order-five compatibility in X312/scalar.md.
Run in the repository root with SW_MEM_GB=2 swarm/sw run X313 -u swarm/X313/projection.py.
"""
from pathlib import Path
import sys
import traceback
from collections import defaultdict, Counter
from contextlib import redirect_stdout
import io
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"X312"))
from regular import Regular
from curl import Disk


def stencil(p, name):
    """Weights on unscaled Euler T, longitudinal X, determinant d and wedge f.
    A slot (i,k,e) denotes [v^i K^k b^e] in the indicated homogeneous part.
    c and s refer to (3) and its scalar, before division by six.
    """
    A, w, n, I, eps = p.A,p.om,p.n,p.I,p.m
    W = {h:defaultdict(lambda:p.O) for h in 'csxtTXdf'}
    def add(h,i,k,e,r):
        if r:
            W[h][i,k,e] += r
    def q(k):
        add('c',0,k,0,4*w)
        add('c',1,k,1,2*w*(2*k+1)*A)
        add('c',1,k-1,1,-2*w*k)
        add('c',1,k+1,1,-2*w*(k+1))
    if name=='H':
        q(-2)
    if name=='L':
        q(0)
        add('c',2,0,0,-2*w)
        add('c',2,1,0,4*A*w/3)
        add('c',2,2,0,8*(3*A*A+1)*w/3)
        add('c',3,0,1,-4*A*w)
    if name=='B':
        add('c',2,2,0,p.one)
        add('c',2,4,0,-5*A*A-1)
    def shift(h,i,r,l=0):
        """Multiply by K^l."""
        add(h,i,k-l,e,r)
    def odd(h,i,r,l=0):
        """Multiply by b K^l."""
        if e:
            add(h,i,k-l,0,r)
        else:
            add(h,i,k-l,1,-r)
            add(h,i,k-l-1,1,2*A*r)
            add(h,i,k-l-2,1,-r)
    def D(h,i,r):
        if e:
            add(h,i,k+1,0,2*w*(k+1)*r)
        else:
            add(h,i,k,1,2*w*(2*k+1)*A*r)
            add(h,i,k-1,1,-2*w*k*r)
            add(h,i,k+1,1,-2*w*(k+1)*r)
    def R(h,d,i,r):
        if i<d:
            shift(h,i+1,(i+1)*r)
        if i>0:
            shift(h,i-1,-(d+1-i)*r)
    for (i,k,e),r in W['c'].items():
        shift('f',i,r)
        shift('d',i,2*I*r)
        shift('t',i+1,-2*(i+1)*r)
        for l,h in [(0,A),(-1,-1)]:
            shift('d',i,2*eps*h*r,l)
            shift('x',i,-4*eps*(5-i)*h*r,l)
        odd('x',i+1,4*eps*A*(i+1)*r,-1)
        D('s',i,r)
        odd('s',i,2*eps*r,-1)
        R('s',4,i,n*r)
    for (i,k,e),r in W['s'].items():
        if i==0:
            assert not r
            continue
        shift('d',i-1,(5-i)*r/i,1)
        shift('x',i-1,-(6-i)*(5-i)*r/i,1)
        odd('x',i,2*(5-i)*r)
        odd('d',i,-r)
        shift('x',i+1,-2*A*(i+1)*r)
        shift('x',i+1,(i+1)*r,1)
    for (i,k,e),r in W['x'].items():
        shift('X',i,r/2)
        D('t',i,r)
        R('t',5,i,n*r/2)
    for (i,k,e),r in W['t'].items():
        shift('T',i,r/5)
    return {(h,i,k,e):r/6 for h in 'TXdf' for (i,k,e),r in W[h].items() if r}



class Project:
    """Contract low homogeneous products without forming even a fifth curl."""
    def __init__(self,p):
        self.p=p
        self.names = 'HL' if p.a==1 else 'B'
        self.weights = {name:stencil(p,name) for name in self.names}
        assert all(not (h=='X' and k==e==0) for w in self.weights.values()
                   for h,i,k,e in w)
        self.cache={}
        self.total=Counter()
        self.kept=Counter()
        self.slots=defaultdict(lambda:p.O)

    def split(self,f):
        # Use id but retain the input too.
        if id(f) not in self.cache:
            tab=defaultdict(dict)
            degree=None
            for m,c in f.to_dict().items():
                e,k,l,*_ = m
                i=m[8]
                assert e<=1 and not (k*l)
                if degree is None:
                    degree=m[7]+i
                assert degree==m[7]+i
                t=list(m)
                for j in (0,1,2,7,8):
                    t[j]=0
                t=tuple(t)
                assert t not in tab[i,k-l,e]
                tab[i,k-l,e][t]=c
            self.cache[id(f)]=f,[(key,self.p.ctx.from_dict(g)) for key,g in tab.items()]
        return self.cache[id(f)][1]

    def product(self,h,factors,sign=1):
        p=self.p
        one=p.one
        # The determinant has at most three factors. At most one b^2 reduces.
        import itertools
        for entries in itertools.product(*(self.split(f) for f in factors)):
            i,k,e=map(sum,zip(*(t[0] for t in entries)))
            assert e<=3
            self.total[h]+=1
            targets=[(k,one)] if e<2 else [(k,-one),(k+1,2*p.A),(k+2,-one)]
            value=None
            for j,c in targets:
                key=h,i,j,e%2
                if any(key in W for W in self.weights.values()):
                    if value is None:
                        value=sign*one
                        for _,x in entries:
                            value*=x
                        self.kept[h]+=1
                    self.slots[key]+=c*value

    def contract(self):
        p=self.p
        out={}
        self.slots={k:p.reduce(v) for k,v in self.slots.items() if v}
        for name,W in self.weights.items():
            out[name]=p.reduce(sum((w*self.slots.get(key,p.O) for key,w in W.items()),p.O))
        return out

    def sources(self,all_terms):
        p=self.p
        self.product('T',[p.reduce(p.q*p.Sb[3])])
        if not all_terms and p.a==2:
            return
        if all_terms:
            self.product('X',[p.SG[5]],-1)
        self.product('d',[p.density[4]])
        self.product('f',[p.R(p.Sb[4])])
        self.product('f',[p.SJ[4]],-6)

    def shapes(self,all_terms):
        p=self.p
        V,F,W=p.V,p.F,p.W
        du,dv=p.du,p.dv
        for i in range(1,5):
            for x,y,z in zip(p.flat(W[i]),V[5-i],F[5-i]):
                self.product('T',[x,y],i-5)
                self.product('X',[x,z])
            for j in range(1,min(5,7-i)):
                for l in range(3):
                    self.product('d',[du(V[i][l-2]),dv(V[j][l-1]),F[6-i-j][l]],-1)
                    self.product('d',[du(V[i][l-1]),dv(V[j][l-2]),F[6-i-j][l]])
        m=p.rotation(V if all_terms else {3:V[3]},5)
        self.product('X',[m[2]])
        for i in range(2,6):
            for x,y in zip(p.flat(W[i] if i<5 else m),V[6-i]):
                self.product('f',[du(x),dv(y)])
                self.product('f',[dv(x),du(y)],-1)

    def stats(self):
        for name,W in self.weights.items():
            print(name,'stencil / used / terms in used slots T X d f')
            for h in 'TXdf':
                vals=[self.slots.get(key,self.p.O) for key in W if key[0]==h]
                print(' ',h,len(vals),sum(bool(z) for z in vals),sum(len(z) for z in vals))
        print('products visited / evaluated',*(str(self.total[h])+'/'+str(self.kept[h]) for h in 'TXdf'))


def test(p,raw):
    if raw:
        p.prepare()
        for m in range(2,5):
            p.step(m)
    else:
        with redirect_stdout(io.StringIO()):
            p.complete3()
            p.complete4()
    print('speed',p.a,'raw' if raw else 'pivoted and pruned')
    p.forward(4)
    check=Project(p)
    check.sources(True)
    source=check.contract()
    print('source terms',*(len(t) for t in source.values()))
    if p.a==2:
        assert source['B']==-4*p.om**2*p.g['V']/5
        print('half source',source['B'])
    # Drop B_5, I_6, j4, both quartic oscillators. Compare to the original
    # completely unspecialized calculation after using the sparse recipe.
    old=p.source.copy()
    for key in p.source:
        if key.startswith("g") or key in ("I6","j4","a2","b2","a4","b4"):
            p.source[key]=p.O
    p.prepare()
    sparse=Project(p)
    sparse.sources(False)
    assert sparse.contract()==source
    sparse.slots=defaultdict(lambda:p.O,sparse.slots)
    sparse.shapes(False)
    out=sparse.contract()
    sparse.stats()
    p.source=old
    p.prepare()
    p.step(5)
    assert out==p.projections()
    print('verified vs scalar curl, projection terms',*(len(t) for t in out.values()))
    print('reference x t delta s forcing curl terms',*(len(t) for t in p.last))
    return out


def main():
    for a in (1,2):
        test(Disk(a),True)
        test(Regular(a),False)
    print('PASS. Sparse adjoints agree before all pivots and after pruning.')
if __name__ == '__main__':
    try:
        if not __debug__:
            raise RuntimeError("Run with assertions enabled")
        main()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)

