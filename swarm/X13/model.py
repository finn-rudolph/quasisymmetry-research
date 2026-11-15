"""Exact vacuum-jet elimination. Imports reference assemblies read-only.

Every substitution divides only by a nonzero constant in the coefficient
field. No nonlinear coefficient is inverted, so no component is lost.
"""
import argparse, json, sys, time
from pathlib import Path
from fractions import Fraction
import numpy as np
from flint import fmpq, fmpq_mat, fmpq_mpoly_ctx,nmod_mpoly_ctx,nmod_mat
sys.path.insert(0, 'swarm/X12')
from rational import assemble

def q(x):
    x=Fraction(x)
    return fmpq(x.numerator,x.denominator)

def laurent_reduce(f,pairs,ctx):
    if not pairs or not f:return f
    data={}
    for m,c in f.to_dict().items():
        mm=list(m)
        for a,b in pairs:
            k=min(mm[a],mm[b]);mm[a]-=k;mm[b]-=k
        mm=tuple(mm);data[mm]=data.get(mm,0)+c
    if hasattr(ctx,'modulus'):
        p=ctx.modulus();data={m:c%p for m,c in data.items() if c%p}
    else:data={m:c for m,c in data.items() if c}
    return ctx.from_dict(data)

def span_reduce(eqs,ctx,prime=0,cap=12000):
    """Exact row operations on coefficient vectors (no ideal enlargement)."""
    eqs=[e for e in eqs if e]
    if not eqs:return eqs
    dd=[e.to_dict() for e in eqs];mons=set().union(*(set(d) for d in dd))
    if len(mons)>cap:return eqs
    mons=sorted(mons,key=lambda m:(sum(m),m),reverse=True)
    A=[[d.get(m,0) for m in mons] for d in dd]
    mat=nmod_mat(A,prime) if prime else fmpq_mat(A)
    rr,rank=mat.rref()
    return [ctx.from_dict({m:rr[i,j] for j,m in enumerate(mons) if rr[i,j]}) for i in range(rank)]

def constant_eliminate(eqs, X, ctx, protected=(),invert=(),pairs=()):
    """Use an equation c*x+f(other)=0 with constant c !=0."""
    count=0; zero=ctx.constant(0); n=ctx.nvars()
    while True:
        eqs=[e for e in eqs if e]
        for ei,e in enumerate(eqs):
            mm=e.monoms()
            for j in invert:
                power=min(m[j] for m in mm)
                if power:e=e/(ctx.gen(j)**power)
            eqs[ei]=e
        # Choose cheapest substitution, preferring recently introduced vars.
        best=None
        for ei,e in enumerate(eqs):
            if pairs:
                units={j for ab in pairs for j in ab};d=e.to_dict();candidates={};bad=set()
                for m,c in d.items():
                    if not c:continue
                    support=[j for j,v in enumerate(m) if v and j not in units]
                    if len(support)==1 and m[support[0]]==1:
                        j=support[0];mm=list(m);mm[j]=0
                        candidates.setdefault(j,[]).append((tuple(mm),c))
                    else:bad.update(support)
                for j,terms in candidates.items():
                    if j in bad or j in protected or len(terms)!=1:continue
                    key=(len(d),-j)
                    if best is None or key<best[0]:best=(key,ei,j,terms[0])
                continue
            dd=e.to_dict(); candidates={}; bad=set()
            for m,c in dd.items():
                if not c:continue
                support=[j for j,v in enumerate(m) if v]
                if len(support)==1 and m[support[0]]==1:
                    candidates[support[0]]=c
                else: bad.update(support)
            for j,c in candidates.items():
                if j in bad or j in protected: continue
                key=(len(dd),-j)
                if best is None or key<best[0]:best=(key,ei,j,c)
        if best is None:break
        _,ei,j,c=best; e=eqs.pop(ei)
        if pairs:
            m,coef=c;mm=list(m)
            for a,b in pairs:mm[a],mm[b]=mm[b],mm[a]
            cp=ctx.from_dict({m:coef});ip=ctx.from_dict({tuple(mm):1})/coef
            rhs=laurent_reduce(-(e-cp*ctx.gen(j))*ip,pairs,ctx)
        else:rhs=-(e-c*ctx.gen(j))/c
        # subs only supports scalar substitution; compose handles polynomials.
        subst=list(ctx.gens()); subst[j]=rhs
        eqs=[laurent_reduce(e.compose(*subst),pairs,ctx) if e.degrees()[j]>0 else e for e in eqs]
        X=[laurent_reduce(e.compose(*subst),pairs,ctx) if e.degrees()[j]>0 else e for e in X]
        count+=1
    return eqs,X,count

class Model:
    def __init__(self,L,pars,free2=False,prime=0,localize=(),rankchart=False):
        self.L=L; self.pars=pars; self.free2=free2;self.prime=prime;self.invert=[];self.span=False
        self.S,self.terms,self.linear=assemble(L)
        self.names=([f'p{i}' for i in range(6)] if free2 else [])
        self.kvars={}
        for lev in range(3,L+1):
            self.kvars[lev]=list(range(len(self.names),len(self.names)+lev+5))
            self.names.extend(f'k{lev}v{i}' for i in range(lev+5))
        self.rankchart=rankchart
        if rankchart:
            self.names.append('rankW');localize=list(localize)+['rankW']
        self.pairs=[]
        for name in localize:
            j=self.names.index(name);k=len(self.names);self.names.append('iv_'+name);self.pairs.append((j,k))
        self.ctx=nmod_mpoly_ctx.get(self.names,prime,ordering='degrevlex') if prime else fmpq_mpoly_ctx.get(self.names,ordering='degrevlex')
        C=self.ctx; self.X=[C.constant(0) for _ in range(self.S.nunk)]
        a,h,b,d,s,t,w=map(self.scalar,pars)
        if free2:h,b,d,s,t,w=C.gens()[:6]
        self.a=a
        H=[[h,b,1],[b,-h+a,d],[1,d,-a]]
        U=[[s,t+w,a*h+1],[t-w,-s,a*b+d],[-a*h-1,-a*b-d,0]]
        free=self.S.R.harmonic_basis()[2]
        for j,col in enumerate(self.S.cols):
            kind,lev=col[:2]
            if lev>2:continue
            if kind=='chi':
                m=free[col[2]]
                if lev==1:v=int(m==(0,0,1))
                else:
                    ii=[i for i in range(3) for _ in range(m[i])]
                    v=H[ii[0]][ii[1]]*self.scalar(Fraction(1,2 if ii[0]==ii[1] else 1))
            elif lev==1:v=[a,0,1][col[2]]
            else:v=U[col[2]][self.S.R.mons[col[3]].index(1)]
            self.X[j]=v if hasattr(v,'compose') else C.constant(self.scalar(v))
        self.eqs=[]; self.stats=[]
        self.kernel_coordinates={}

    def scalar(self,x):
        if isinstance(x,fmpq):x=Fraction(int(x.numerator),int(x.denominator))
        else:x=Fraction(x)
        return x.numerator*pow(x.denominator,-1,self.prime)%self.prime if self.prime else q(x)

    def fix3(self,keep,values=None):
        """Fix selected free symbol coordinates at level 3 (a true slice)."""
        values=values or [0]*8
        keep=set(keep);sub=list(self.ctx.gens())
        for i,k in enumerate(self.kvars[3]):
            if i not in keep:sub[k]=self.ctx.constant(self.scalar(values[i]))
        self.X=[f.compose(*sub) for f in self.X]
        self.fixed3={str(i):str(values[i]) for i in range(8) if i not in keep}

    def use_rank_chart(self):
        """Replace one third-jet coordinate by W using a constant pivot."""
        W=self.ranktwo();C=self.ctx
        for j in self.kvars[3][::-1]:
            coeff=W.derivative(j)
            if coeff and coeff.is_constant():break
        else:raise ValueError('No constant rank-chart pivot')
        coeff=coeff.coefficient(0);wg=C.gen(self.names.index('rankW'))
        rhs=(wg-W+coeff*C.gen(j))/coeff;sub=list(C.gens());sub[j]=rhs
        self.X=[f.compose(*sub) for f in self.X]
        self.chart_substitution={self.names[j]:str(rhs)}
        assert self.ranktwo()==wg

    def ranktwo(self):
        # B0=e_z and u0=(a,0,1), so rank two is exactly W=e_z.(dF x dG)!=0.
        # Calculate derivatives directly from harmonic coefficients.
        S=self.S; R=S.R;free=R.harmonic_basis()[2];C=self.ctx
        from math import factorial,comb
        chi={}
        for j,col in enumerate(S.cols):
            if col[0]!='chi' or col[1]>3:continue
            a,b,c=free[col[2]]
            for i in range(a//2+1):
                for k in range(b//2+1):
                    m=(a-2*i,b-2*k,c+2*(i+k))
                    fac=Fraction((-1)**(i+k)*comb(i+k,i)*factorial(a)*factorial(b)*factorial(c),
                                 factorial(m[0])*factorial(m[1])*factorial(m[2]))
                    chi[m]=chi.get(m,C.constant(0))+self.scalar(fac)*self.X[j]
        def deriv(inds):
            m=tuple(inds.count(i) for i in range(3))
            return chi.get(m,C.constant(0))*int(np.prod([factorial(k) for k in m]))
        H=[[deriv([i,j]) for j in range(3)] for i in range(3)]
        df=[2*H[i][2] for i in range(3)]
        dg=[4*sum((H[i][j]*H[j][2] for j in range(3)),C.constant(0))+2*deriv([i,2,2]) for i in range(3)]
        return df[0]*dg[1]-df[1]*dg[0]

    def residual(self,lev):
        S=self.S; inds=np.flatnonzero(S.rowlev==lev); ii={int(v):i for i,v in enumerate(inds)}
        b=[self.ctx.constant(0) for _ in inds]
        for (r,c,u),v in self.terms.items():
            if r in ii:b[ii[r]]+=self.scalar(v)*self.X[c]*self.X[u]
        for r,c,v in self.linear:
            if r in ii:b[ii[r]]+=self.scalar(v)*self.X[c]
        if lev==1:b[0]-=1
        return b

    def symbol(self,lev):
        S=self.S; ri=np.flatnonzero(S.rowlev==lev);ci=np.flatnonzero(S.collev==lev)
        rm={int(v):i for i,v in enumerate(ri)};cm={int(v):i for i,v in enumerate(ci)}
        A=[[fmpq(0) for _ in ci] for _ in ri]
        for (r,c,u),v in self.terms.items():
            if r not in rm:continue
            if c in cm and S.collev[u]==1:
                uq=[q(self.pars[0]),fmpq(0),fmpq(1)][S.cols[u][2]]
                A[rm[r]][cm[c]]+=q(v)*uq
            if u in cm and S.collev[c]==1:
                bq=int(S.R.harmonic_basis()[2][S.cols[c][2]]==(0,0,1))
                A[rm[r]][cm[u]]+=q(v)*bq
        for r,c,v in self.linear:
            if r in rm and c in cm:A[rm[r]][cm[c]]+=q(v)
        # Augment by identity: record row transformations, including cokernel.
        rows=len(ri);cols=len(ci)
        M=fmpq_mat([row+[fmpq(int(i==j)) for j in range(rows)] for i,row in enumerate(A)])
        M,_=M.rref(); piv=[]
        for i in range(rows):
            for j in range(cols):
                if M[i,j]:piv.append(j);break
            else:break
        assert cols-len(piv)==lev+5,(lev,cols,len(piv))
        return M,piv,ci

    def step(self,lev,compatibility_only=False):
        ts=time.time(); b=self.residual(lev);M,piv,ci=self.symbol(lev)
        rank=len(piv);nc=len(ci);nr=len(b);C=self.ctx
        free=[j for j in range(nc) if j not in piv]
        self.kernel_coordinates[lev]=[dict(name=self.names[k],column=int(ci[j]),descriptor=list(self.S.cols[ci[j]]),monomial=list(self.S.R.mons[self.S.cols[ci[j]][3]]) if self.S.cols[ci[j]][0]=='u' else list(self.S.R.harmonic_basis()[2][self.S.cols[ci[j]][2]])) for j,k in zip(free,self.kvars[lev])]
        if not compatibility_only:
            for j,k in zip(free,self.kvars[lev]):self.X[ci[j]]=C.gen(k)
            for i,p in enumerate(piv):
                value=-sum((self.scalar(M[i,nc+j])*b[j] for j in range(nr) if M[i,nc+j]),C.constant(0))
                value-=sum((self.scalar(M[i,j])*self.X[ci[j]] for j in free if M[i,j]),C.constant(0))
                self.X[ci[p]]=value
        self.eqs.extend(sum((self.scalar(M[i,nc+j])*b[j] for j in range(nr) if M[i,nc+j]),C.constant(0)) for i in range(rank,nr))
        if compatibility_only:
            # No later equations will be formed. Only the 3-jet is needed
            # for W, so do not compose millions of unused high coefficients
            # during the final compatibility eliminations.
            self.X=[f if self.S.collev[j]<=3 else C.constant(0) for j,f in enumerate(self.X)]
        protected=self.invert+[j for ab in self.pairs for j in ab]
        self.eqs,self.X,nsub=constant_eliminate(self.eqs,self.X,C,protected,self.invert,self.pairs)
        if self.span:
            while True:
                self.eqs=span_reduce(self.eqs,C,self.prime)
                self.eqs,self.X,ns=constant_eliminate(self.eqs,self.X,C,protected,self.invert,self.pairs)
                nsub+=ns
                if not ns:break
        active=sorted(set(j for e in self.eqs for j,d in enumerate(e.degrees()) if d>0))
        info=dict(level=lev,compatibility_only=compatibility_only,equations=len(self.eqs),active=len(active),substitutions=nsub,
                  max_degree=max([int(e.total_degree()) for e in self.eqs] or [0]),
                  terms=sum(len(e) for e in self.eqs),Xterms=sum(len(e) for e in self.X),seconds=time.time()-ts)
        self.stats.append(info);print(json.dumps(info),flush=True)
        return info

    def export(self,stem):
        # Export only variables appearing in equations. Variables absent from
        # every equation are arbitrary and irrelevant to emptiness.
        active=sorted(set(j for e in self.eqs for j,d in enumerate(e.degrees()) if d>0))
        names=[self.names[j] for j in active]
        if not names:names=['dummy']
        lines=[str(e) for e in self.eqs]
        for a,b in self.pairs:lines.append(str(self.ctx.gen(a)*self.ctx.gen(b)-1))
        W=self.ranktwo(); extra=set(j for j,d in enumerate(W.degrees()) if d>0)
        active=sorted(set(active)|extra|{j for ab in self.pairs for j in ab});names=[self.names[j] for j in active] or ['dummy']
        data=dict(prime=self.prime,pars=self.pars,free2=self.free2,chart_substitution=getattr(self,'chart_substitution',{}),invert=[self.names[j] for j in self.invert],fixed3=getattr(self,'fixed3',{}),kernel_coordinates=self.kernel_coordinates,stage=self.stats[-1]['level'],stats=self.stats,variables=names,equations=lines,ranktwo=str(W))
        if sum(map(len,lines))>1700000:
            data.pop('equations');data['equation_files']=[];chunk=[];size=0
            for line in lines:
                if len(line)>1700000:
                    data.setdefault('long_equations',[]);parts=[]
                    for pos in range(0,len(line),1500000):
                        out=stem+f'.long_{len(data["long_equations"])}_{len(parts)}.json'
                        Path(out).write_text(json.dumps(line[pos:pos+1500000]));parts.append(out)
                    data['long_equations'].append(parts)
                    continue
                if size+len(line)>1700000:
                    out=stem+f'.equations_{len(data["equation_files"])}.json'
                    Path(out).write_text(json.dumps(chunk));data['equation_files'].append(out);chunk=[];size=0
                chunk.append(line);size+=len(line)
            if chunk:
                out=stem+f'.equations_{len(data["equation_files"])}.json'
                Path(out).write_text(json.dumps(chunk));data['equation_files'].append(out)
        Path(stem+'.json').write_text(json.dumps(data,indent=2))

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--stage',type=int,default=10)
    ap.add_argument('--pars',default='1,0,0,0,1,0,0');ap.add_argument('--free2',action='store_true')
    ap.add_argument('--tag',default='fixed2');ap.add_argument('--keep3',default=None)
    ap.add_argument('--prime',type=int,default=0)
    ap.add_argument('--invert',default='')
    ap.add_argument('--localize',default='')
    ap.add_argument('--span',action='store_true')
    ap.add_argument('--rankchart',action='store_true')
    ap.add_argument('--values3',default='0,0,0,0,0,0,0,0');args=ap.parse_args()
    pars=args.pars.split(',');M=Model(args.stage,pars,args.free2,args.prime,[v for v in args.localize.split(',') if v],args.rankchart)
    M.invert=[M.names.index(v) for v in args.invert.split(',') if v]
    M.span=args.span
    for lev in (1,2):assert not any(M.residual(lev))
    for lev in range(3,args.stage+1):
        M.step(lev,lev==args.stage and lev>=4)
        if lev==3 and args.keep3 is not None:
            M.fix3([int(v) for v in args.keep3.split(',') if v],args.values3.split(','))
        if lev==3 and args.rankchart:M.use_rank_chart()
        M.export(f'swarm/X13/runs/{args.tag}_L{lev}')

if __name__=='__main__':main()
