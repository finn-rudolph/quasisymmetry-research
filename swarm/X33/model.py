"""X33 exact constant-pivot MHS elimination at X24's generic fixed Z2.

Run through swarm/sw run X33. All outputs under swarm/X33.
Uses division-free equations; no polynomial coefficient is ever divided out.
"""
from __future__ import annotations
import argparse, json, sys, time, hashlib, gzip
from pathlib import Path
from fractions import Fraction
import numpy as np
from flint import nmod_mpoly_ctx, nmod_mat, fmpq_mpoly_ctx, fmpq_mat, fmpq
sys.path.insert(0,'swarm/M19')
from cart import Cart

HERE=Path(__file__).resolve().parent

def mons(n):
    return [(a,b,d-a-b) for d in range(n+1) for a in range(d,-1,-1) for b in range(d-a,-1,-1)]

class Series:
    def __init__(self,ctx,n):
        self.C,self.n=ctx,n
    def add(self,*fs):
        o={};z=self.C.constant(0)
        for f in fs:
            for m,v in f.items():o[m]=o.get(m,z)+v
        return {m:v for m,v in o.items() if v}
    def neg(self,f):return {m:-v for m,v in f.items()}
    def mul(self,f,g,n=None):
        n=self.n if n is None else n;o={};z=self.C.constant(0)
        for m,a in f.items():
            for k,b in g.items():
                if sum(m)+sum(k)>n:continue
                t=tuple(m[i]+k[i] for i in range(3));o[t]=o.get(t,z)+a*b
        return {m:v for m,v in o.items() if v}
    def d(self,f,j):
        o={}
        for m,v in f.items():
            if m[j]:
                k=list(m);k[j]-=1;o[tuple(k)]=int(m[j])*v
        return o
    def grad(self,f):return [self.d(f,j) for j in range(3)]
    def dot(self,a,b,n=None):return self.add(*(self.mul(a[j],b[j],n) for j in range(3)))
    def div(self,a):return self.add(*(self.d(a[j],j) for j in range(3)))
    def curl(self,a):return [self.add(self.d(a[2],1),self.neg(self.d(a[1],2))),self.add(self.d(a[0],2),self.neg(self.d(a[2],0))),self.add(self.d(a[1],0),self.neg(self.d(a[0],1)))]
    def cross(self,a,b,n=None):return [self.add(self.mul(a[1],b[2],n),self.neg(self.mul(a[2],b[1],n))),self.add(self.mul(a[2],b[0],n),self.neg(self.mul(a[0],b[2],n))),self.add(self.mul(a[0],b[1],n),self.neg(self.mul(a[1],b[0],n)))]

def span_reduce(eqs,ctx,prime,cap=15000):
    eqs=[e for e in eqs if e]
    if not eqs:return []
    dd=[e.to_dict() for e in eqs];ms=set().union(*(set(d) for d in dd))
    if len(ms)>cap:return eqs
    ms=sorted(ms,key=lambda m:(sum(m),m),reverse=True)
    a=[[d.get(m,0) for m in ms] for d in dd]
    rr,r=(nmod_mat(a,prime) if prime else fmpq_mat(a)).rref()
    return [ctx.from_dict({m:rr[i,j] for j,m in enumerate(ms) if rr[i,j]}) for i in range(r)]

def choose_constant_pivot(equations, variable_count, allowed=None, excluded=()):
    """Find the same shortest-row constant pivot without Python term scans.

    Degree one in x_j and a constant derivative are equivalent to f=c*x_j+g
    with c nonzero and g independent of x_j, in every characteristic.
    """
    candidates = [j for j in (range(variable_count) if allowed is None else allowed)
                  if j not in excluded]
    best = None
    for ei, equation in enumerate(equations):
        size = len(equation)
        if best is not None and size > best[0][0]:
            continue
        degrees = equation.degrees()
        for j in candidates:
            if degrees[j] != 1:
                continue
            derivative = equation.derivative(j)
            if not derivative or derivative.total_degree() != 0:
                continue
            key = (size, -j)
            if best is None or key < best[0]:
                coefficient = next(iter(derivative.to_dict().values()))
                best = key, ei, j, coefficient
    return best


class Model:
    def __init__(self,stage=10,prime=32003,fix=None,span=True,compact=False,latest=False,gauge=False):
        self.stage,self.prime,self.span=stage,prime,span
        self.compact,self.latest,self.gauge=compact,latest,gauge
        assert not gauge or stage<=10,'The pressure-tail gauges are proved only through stage10.'
        self.skip_jet_export=False
        chart=json.loads(Path('swarm/X24/runs/chart29_generic.json').read_text())
        self.names=chart['parameters'][:];self.kvars={}
        for lev in range(6,stage):
            self.kvars[lev]=list(range(len(self.names),len(self.names)+lev+7))
            self.names.extend(f'k{lev}_{i}' for i in range(lev+7))
        self.C=(nmod_mpoly_ctx.get(self.names,prime,ordering='degrevlex') if prime else fmpq_mpoly_ctx.get(self.names,ordering='degrevlex'))
        self.S=Cart(stage,p=prime or None);self.X=[self.C.constant(0) for _ in self.S.cols]
        self.eqs=[];self.stats=[];self.substitutions=[];self.kernel_coordinates={};self.fix=fix or {}
        for d in chart['coefficients']:
            terms={tuple(m+[0]*(len(self.names)-29)):self.scalar(c) for m,c in d['terms']}
            self.X[d['column']]=self.C.from_dict(terms)
        self.W=self.C.from_dict({tuple(m+[0]*(len(self.names)-29)):self.scalar(c) for m,c in chart['ranktwo_W']})
        self.chart_map=[self.C.gen(i) for i in range(29)]
        if fix:
            sub=list(self.C.gens())
            for name,v in fix.items():sub[self.names.index(name)]=self.C.constant(self.scalar(v))
            self.X=[v.compose(*sub) for v in self.X]
            self.W=self.W.compose(*sub);self.chart_map=[v.compose(*sub) for v in self.chart_map]

    def scalar(self,v):
        f=Fraction(str(v));return f.numerator*pow(f.denominator,-1,self.prime)%self.prime if self.prime else fmpq(f.numerator,f.denominator)

    def compress(self):
        """Drop dead generators, preserving all named live coordinates exactly."""
        polys=self.X+self.eqs+[self.W]+self.chart_map
        active=sorted(set(j for f in polys if f for j,d in enumerate(f.degrees()) if d>0))
        if len(active)==len(self.names):return
        # Retain not-yet-introduced symbol coordinates.
        oldindex={n:i for i,n in enumerate(self.names)}
        newest=self.stats[-1]['level'] if self.stats else 5
        active=sorted(set(active)|{j for l,ii in self.kvars.items() if l>newest for j in ii})
        names=[self.names[j] for j in active];ren={j:i for i,j in enumerate(active)}
        ctx=nmod_mpoly_ctx.get(names,self.prime,ordering='degrevlex') if self.prime else fmpq_mpoly_ctx.get(names,ordering='degrevlex')
        images=[ctx.gen(ren[j]) if j in ren else ctx.constant(0) for j in range(len(self.names))]
        def cv(f):return f.compose(*images)
        self.X=[cv(f) for f in self.X];self.eqs=[cv(f) for f in self.eqs];self.W=cv(self.W);self.chart_map=[cv(f) for f in self.chart_map]
        self.kvars={l:[ren[j] for j in ii if j in ren] for l,ii in self.kvars.items()}
        self.names,self.C=names,ctx
        print(json.dumps({'phase':'compress','variables':len(names)}),flush=True)

    def unpack(self,lev):
        fs={'p':{},'B':[{}, {}, {}],'c':{},'d':{}}
        for v,(kind,l,co,mi) in zip(self.X,self.S.cols):
            if l>lev or not v:continue
            m=self.S.R.mons[mi] if kind in ('p','B') else mi
            if kind=='B':fs[kind][co][m]=v
            else:fs[kind][m]=v
        return fs

    def residual(self,lev):
        C=self.C;R=Series(C,lev-1);z=C.constant(0);fs=self.unpack(lev)
        p,B=fs['p'],fs['B'];gp=R.grad(p)
        pp=[{(0,0,0):C.constant(1)}]
        for i in range(1,lev-1):pp.append(R.mul(pp[-1],p,lev-2))
        pr={}
        for name in ('c','d'):
            pr[name]=R.add(*({m:v*a for m,a in pp[k].items()} for k,v in fs[name].items() if k<len(pp)))
        F=R.dot(B,B);N=R.cross(gp,B,lev-2)
        N=[R.add(N[j],R.mul(pr['c'],B[j],lev-2)) for j in range(3)]
        J=R.curl(B);DF=R.mul(pr['d'],F,lev-2)
        E1=[R.add(R.mul(F,J[j],lev-2),N[j],R.mul(DF,B[j],lev-2)) for j in range(3)]
        fsr={'E1':E1,'E2':R.div(B),'E3':R.dot(B,gp,lev-1),'Q':R.dot(N,R.grad(F),lev-2)}
        out=[]
        for ri in self.S.level_rows(lev):
            kind,l,co,mi=self.S.rows[ri];f=fsr[kind][co] if kind=='E1' else fsr[kind]
            out.append(f.get(self.S.R.mons[mi],z))
        return out

    def symbol(self,lev):
        rr=self.S.level_rows(lev);cc=self.S.level_cols(lev);R=self.S.R
        rows={(self.S.rows[r][0],self.S.rows[r][2],R.mons[self.S.rows[r][3]]):i for i,r in enumerate(rr)}
        nr,nc=len(rr),len(cc);A=[[0]*nc for _ in rr]
        def add(kind,co,m,j,v):A[rows[(kind,co,tuple(m))]][j]+=v
        def deriv(kind,co,m,j,axis,v):
            if m[axis]:k=list(m);k[axis]-=1;add(kind,co,k,j,v*m[axis])
        for j,ci in enumerate(cc):
            name,l,co,mi=self.S.cols[ci]
            if name=='p':deriv('E3',0,R.mons[mi],j,2,1)
            elif name=='B':
                m=R.mons[mi];deriv('E2',0,m,j,co,1)
                if co==0:
                    deriv('E1',1,m,j,2,1);deriv('E1',2,m,j,1,-1);add('E3',0,m,j,1)
                elif co==1:deriv('E1',0,m,j,2,-1);deriv('E1',2,m,j,0,1)
                else:
                    deriv('E1',0,m,j,1,1);deriv('E1',1,m,j,0,-1)
                    deriv('Q',0,m,j,1,-2);deriv('Q',0,m,j,2,4)
            elif name=='d':add('E1',2,(lev-2,0,0),j,1)
        M=[row+[int(i==j) for j in range(nr)] for i,row in enumerate(A)]
        M,_=(nmod_mat(M,self.prime) if self.prime else fmpq_mat(M)).rref()
        piv=[]
        for i in range(nr):
            pp=next((j for j in range(nc) if M[i,j]),None)
            if pp is None:break
            piv.append(pp)
        assert nc-len(piv)==lev+7
        return M,piv,cc

    def eliminate(self,allowed=None):
        C=self.C;count=0
        while True:
            self.eqs=[v for v in self.eqs if v]
            best=choose_constant_pivot(self.eqs,len(self.names),allowed)
            if best is None:break
            _,ei,j,c=best;e=self.eqs.pop(ei);rhs=-(e-c*C.gen(j))/c
            sub=list(C.gens());sub[j]=rhs
            def comp(e):return e.compose(*sub) if e and e.degrees()[j]>0 else e
            self.eqs=[comp(e) for e in self.eqs];self.X=[comp(e) for e in self.X]
            self.W=comp(self.W);self.chart_map=[comp(v) for v in self.chart_map]
            self.substitutions.append({'variable':self.names[j],'rhs':str(rhs)})
            count+=1
        return count

    def step(self,lev,final=False):
        t=time.time();b=self.residual(lev);M,piv,ci=self.symbol(lev);nr,nc=len(b),len(ci);rank=len(piv);C=self.C;z=C.constant(0)
        free=[j for j in range(nc) if j not in piv]
        if not final:
            for j,k in zip(free,self.kvars[lev]):self.X[ci[j]]=C.gen(k)
            self.kernel_coordinates[lev]=[{'name':self.names[k],'column':int(ci[j])} for j,k in zip(free,self.kvars[lev])]
            for i,p in enumerate(piv):
                v=-sum((self.scalar(M[i,nc+j])*b[j] for j in range(nr) if M[i,nc+j]),z)
                v-=sum((self.scalar(M[i,j])*self.X[ci[j]] for j in free if M[i,j]),z)
                self.X[ci[p]]=v
        if self.compact:
            # On earlier zero loci cleared and original level-L rows agree.
            A=self.S.ccal_matrix([0,0,1],[0,-1,2],lev)
            new=[sum((self.scalar(int(A[i,j]))*b[j] for j in range(nr) if A[i,j]),z) for i in range(A.shape[0])]
        else:
            new=[sum((self.scalar(M[i,nc+j])*b[j] for j in range(nr) if M[i,nc+j]),z) for i in range(rank,nr)]
        self.eqs.extend(e for e in new if e)
        print(json.dumps({'phase':'raw','level':lev,'equations':len(self.eqs),'terms':sum(len(e) for e in self.eqs),'seconds':round(time.time()-t,2)}),flush=True)
        if final and lev == 10 and self.skip_jet_export:
            # The complete terminal compatibility equations are now formed.
            # No later symbol solve, pressure gauge, or jet export reads X.
            # Avoid substituting into millions of unused reconstruction terms.
            self.X=[]
            print('TERMINAL_RECONSTRUCTION_RELEASED',lev,flush=True)
        allowed={i for i,n in enumerate(self.names) if n.startswith(f'k{lev-1}_')} if self.latest else None
        nsub=self.eliminate(allowed)
        if self.span:
            while True:
                self.eqs=span_reduce(self.eqs,C,self.prime)
                ns=self.eliminate(allowed);nsub+=ns
                if not ns:break
        if self.gauge and lev in (8,9):
            # Universal stage10 homogeneous pressure tails starting at7,8.
            # Impose c6=0 after level8 transfer, c7=0 after level9 transfer.
            old=lev-1
            ci0=next(i for i,c in enumerate(self.S.cols) if c[0]=='c' and c[1]==old)
            self.eqs.append(self.X[ci0]);ns=self.eliminate(allowed)
            assert ns==1,('pressure gauge not solved',lev,ns)
            nsub+=ns
        active=set(j for e in self.eqs+[self.W] for j,d in enumerate(e.degrees()) if d>0)
        stat={'level':lev,'final':final,'equations':len(self.eqs),'active':len(active),'substitutions':nsub,'max_degree':max([int(e.total_degree()) for e in self.eqs] or [0]),'terms':sum(len(e) for e in self.eqs),'Xterms':sum(len(e) for e in self.X),'seconds':round(time.time()-t,3)}
        self.stats.append(stat);print(json.dumps(stat),flush=True)

    def export(self,tag):
        assert '/' not in tag and '..' not in tag
        out=HERE/'runs';out.mkdir(exist_ok=True)
        eq=[str(e) for e in self.eqs];active=sorted(set(j for e in self.eqs+[self.W] for j,d in enumerate(e.degrees()) if d>0))
        data={'format':'X33 constant-pivot MHS polynomial system v1','prime':self.prime,'stage':self.stats[-1]['level'],'seed':'X24 generic rational Z2','variables':[self.names[j] for j in active],'all_variables':self.names,'fixed':self.fix,'compact':self.compact,'latest':self.latest,'pressure_gauge':self.gauge,'equations':eq,'ranktwo':str(self.W),'constant_guards':{'F0':1,'C0':2,'G0':2,'dp_norm2':1,'normalized_strain_norm2':34},'minor_guard':'None needed: this lifted model preserves all high-matrix rank strata. X24 minor restriction is a subset.','stats':self.stats,'kernel_coordinates':self.kernel_coordinates,'limits':'Finite jets only. Constant-pivot elimination preserves algebraic zero sets over stated coefficient field.'}
        parts=[];chunk=[];size=0;longs=[]
        for line in eq:
            if len(line)>1500000:
                pp=[]
                for start in range(0,len(line),1500000):
                    fn=f'{tag}.long_{len(longs):03d}_{len(pp):03d}.txt';(out/fn).write_text(line[start:start+1500000]);pp.append(fn)
                longs.append(pp);continue
            if size+len(line)>1500000:
                fn=f'{tag}.eq_{len(parts):03d}.json';(out/fn).write_text(json.dumps(chunk));parts.append(fn);chunk=[];size=0
            chunk.append(line);size+=len(line)
        if parts or longs:
            fn=f'{tag}.eq_{len(parts):03d}.json';(out/fn).write_text(json.dumps(chunk));parts.append(fn);data.pop('equations');data['equation_files']=parts
        if longs:data['long_equations']=longs
        (out/f'{tag}.json').write_text(json.dumps(data,indent=2)+'\n')
        if self.skip_jet_export:
            print('EXPORTED',str(out/f'{tag}.json'),flush=True)
            return
        # Checkpoints retain reconstruction for validation, split into small chunks.
        blocks=[];buf=[];size=0
        for i,v in enumerate(self.X):
            line=[i,str(v)];n=len(line[1])
            if n>1400000:break
            if size+n>1400000:
                fn=f'{tag}.jet_{len(blocks):03d}.json';(out/fn).write_text(json.dumps(buf));blocks.append(fn);buf=[];size=0
            buf.append(line);size+=n
        else:
            fn=f'{tag}.jet_{len(blocks):03d}.json';(out/fn).write_text(json.dumps(buf));blocks.append(fn)
            raw=json.dumps({'all_variables':self.names,'jet_files':blocks,'chart_map':[str(v) for v in self.chart_map],'substitutions':self.substitutions})
            if len(raw)>1800000:(out/f'{tag}.reconstruction.json.gz').write_bytes(gzip.compress(raw.encode(),mtime=0))
            else:(out/f'{tag}.reconstruction.json').write_text(raw)
        print('EXPORTED',str(out/f'{tag}.json'),flush=True)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--stage',type=int,default=10);ap.add_argument('--prime',type=int,default=32003);ap.add_argument('--tag',default='generic');ap.add_argument('--fix',default='{}');ap.add_argument('--no-span',action='store_true');ap.add_argument('--compact',action='store_true');ap.add_argument('--latest',action='store_true');ap.add_argument('--gauge',action='store_true');ap.add_argument('--skip-jet-export',action='store_true');ap.add_argument('--compress',action='store_true')
    a=ap.parse_args();m=Model(a.stage,a.prime,json.loads(a.fix),not a.no_span,a.compact,a.latest,a.gauge)
    m.skip_jet_export=a.skip_jet_export
    for l in range(3,6):assert not any(m.residual(l)),f'chart residual level{l}'
    print('CHART verified identically',flush=True)
    for l in range(6,a.stage+1):
        m.step(l,l==a.stage)
        if a.compress:m.compress()
        m.export(f'{a.tag}_L{l}')

if __name__=='__main__':main()
