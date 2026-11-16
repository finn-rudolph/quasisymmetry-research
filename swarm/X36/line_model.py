"""Pressure line jets; all writes X36; Python via swarm/sw run X36.

All original invariant MHS coefficients and profiles remain free. Add
the entire available line strain, with only constant-pivot substitutions.
"""
import argparse
import json
import re
import subprocess
import time
from pathlib import Path

from syzygy_model import SyzygyModel
from mhs_model import Series, ROOT


class LineModel(SyzygyModel):
    def raw(self, lev):
        C=self.ctx; z=C.constant(0); R=Series(C,lev-1)
        p={}; B=[{},{},{}]; cv={}; dv={}
        for j,(kind,n,comp,mi) in enumerate(self.S.cols):
            v=self.X[j]
            if not v or n>lev: continue
            if kind=='p': p[self.S.R.mons[mi]]=v
            elif kind=='B': B[comp][self.S.R.mons[mi]]=v
            elif kind=='c': cv[mi]=v
            else: dv[mi]=v
        powers=[{(0,0,0):C.constant(1)}]
        for k in range(1,lev): powers.append(R.mul(powers[-1],p))
        cp=R.add(*(R.scale(powers[k],v) for k,v in cv.items()))
        dp=R.add(*(R.scale(powers[k],v) for k,v in dv.items()))
        cprime=R.add(*(R.scale(powers[k-1],k*v) for k,v in cv.items() if k))
        F=R.dot(B,B); gp=R.grad(p)
        N=[R.add(R.mul(cp,b),v) for b,v in zip(B,R.cross(gp,B))]
        return R,dict(p=p,B=B,C=cp,D=dp,Cprime=cprime,F=F,N=N,cv=cv,dv=dv)

    def strain_numerator(self,lev):
        R,f=self.raw(lev); F,N,C=f['F'],f['N'],f['C']
        gp=R.grad(f['p']); gF=R.grad(F)
        k_num=R.add(f['Cprime'],R.scale(f['D'],-1))
        out={}
        for i,j in ((0,1),(0,2)):
            a=R.add(R.mul(F,R.add(R.d(N[j],i),R.d(N[i],j))),
                    R.scale(R.add(R.mul(N[j],gF[i]),R.mul(N[i],gF[j])),-1))
            b=R.mul(F,R.mul(k_num,R.add(R.mul(N[j],gp[i]),R.mul(N[i],gp[j]))))
            out[i,j]=R.add(R.mul(C,a),R.scale(b,-1))
        return R,out

    def line_conditions(self,lev):
        _,H=self.strain_numerator(lev)
        # Include both off-diagonal components; the second is redundant
        # on solution jets but this avoids assuming a truncated identity.
        return [v for f in H.values() for m,v in f.items()
                if m[1:]==(0,0) and m[0]<=lev-2 and v]

    def targets(self):
        R,f=self.raw(3); C=self.ctx; z=C.constant(0); one={(0,0,0):C.constant(1)}
        F=f['F']; h=R.add(F,R.scale(one,-1))
        inv=R.add(one,R.scale(h,-1),R.mul(h,h))
        u=[R.mul(n,inv) for n in f['N']]
        cv,dv=f['cv'],f['dv']; c=cv[0]; c1=cv.get(1,z); d=dv.get(0,z)
        # C0 is fixed and nonzero, so all these are constant divisions.
        k=(c1-d)/c
        kp=(2*cv.get(2,z)-dv.get(1,z))/c-(c1-d)*c1/(c*c)
        r=2*f['p'].get((2,0,0),z)
        return {f'v{"yz"[j-1]}xx':2*u[j].get((2,0,0),z)-2*k*u[j].get((1,0,0),z)
                +(k*k-kp-k*r)*u[j].get((0,0,0),z) for j in (1,2)}

    def W(self):
        R,f=self.raw(3); G=R.dot(f['B'],R.grad(f['F']))
        return R.cross(R.grad(f['F']),R.grad(G))[2].get((0,0,0),self.ctx.constant(0))

    def line_step(self,lev):
        super().step(lev,False)
        self.eqs+=self.line_conditions(lev)
        n=self.eliminate(lev);self.compact()
        info=dict(level=lev,line=True,equations=len(self.eqs),substitutions=n,
                  terms=sum(map(len,self.eqs)),Xterms=sum(map(len,self.X)),context=len(self.names),
                  targets={k:str(v) for k,v in self.targets().items()})
        print(json.dumps(info),flush=True)
        self.line_through=lev-(3 if isinstance(self,WLineModel) else 2)
        return info

    def export(self,stem,savejet=False):
        super().export(stem,savejet)
        path=Path(str(stem)+'.json');meta=json.loads(path.read_text())
        meta['line_conditions']=dict(kind='grad_G' if isinstance(self,WLineModel) else 'normalized_strain',
                                    through_x_degree=getattr(self,'line_through',0),
                                    last_stage_compatibility_only=self.stats[-1]['final'])
        path.write_text(json.dumps(meta,indent=2)+'\n')


class WLineModel(LineModel):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.retain_level=3

    def line_conditions(self,lev):
        if lev<3:return []
        R,f=self.raw(lev);G=R.dot(f['B'],R.grad(f['F']))
        return [v for j in (1,2) for m,v in R.d(G,j).items()
                if m[1:]==(0,0) and m[0]<=lev-3 and v]

    def targets(self):
        _,f=self.raw(2);z=self.ctx.constant(0)
        alpha=f['B'][0].get((0,1,0),z)
        beta=f['B'][0].get((0,0,1),z)
        q=2*f['p'].get((0,2,0),z)
        out=dict(cylinder_cone=alpha*alpha+beta*q)
        # For p_x(0)=1, the finite cylinder matching equations are
        # H_x+H^2=0 and B_ab=H_ab(B_x-H B0), H=p_ab/p_x.
        R,f=self.raw(3);p=f['p'];B=f['B']
        H=[[R.d(R.d(p,i),j).get((0,0,0),z) for j in (1,2)] for i in (1,2)]
        px2=R.d(R.d(p,0),0).get((0,0,0),z)
        V=[R.d(B[i],0).get((0,0,0),z)-H[i-1][1] for i in (1,2)]
        for ai,i in enumerate((1,2)):
            for aj,j in enumerate((1,2)):
                if j<i:continue
                hprime=R.d(R.d(R.d(p,i),j),0).get((0,0,0),z)-px2*H[ai][aj]
                out[f'riccati_{i}{j}']=hprime+sum(H[ai][k]*H[k][aj] for k in (0,1))
                for k in (1,2):
                    out[f'match_B{k}_{i}{j}']=R.d(R.d(B[k],i),j).get((0,0,0),z)-H[ai][aj]*V[k-1]
        return out


def write_test(M,stem,target=None,rank=False):
    eq=list(M.eqs); names=list(M.names); extras=[]
    if target is not None and target: extras.append(('T',target))
    elif target is not None: eq.append(M.ctx.constant(1))
    if rank:extras.append(('RW',M.W()))
    for name in getattr(M,'test_guards',[]):
        _,f=M.raw(2);z=M.ctx.constant(0)
        if name=='pressure':factor=f['B'][0].get((0,0,1),z)
        elif name=='flux':factor=f['B'][2].get((1,0,0),z)
        elif name=='strain':factor=M.strain_numerator(2)[1][(0,1)].get((0,0,0),z)
        else:raise ValueError(name)
        extras.append(('guard_'+name,factor))
    used=sorted({j for f in eq+[v for _,v in extras] for j,d in enumerate(f.degrees()) if d>0},reverse=True)
    vs=[n for n,_ in extras]+[names[j] for j in used]
    if not vs:vs=['dummy']
    def expr(f,prefix=None):
        out=[]
        for m,c in f.to_dict().items():
            cc=int(c)%M.prime if M.prime else c
            term=[str(cc)]+([prefix] if prefix else [])
            term += [names[j]+('^'+str(m[j]) if m[j]>1 else '') for j in used if m[j]]
            out.append('*'.join(term))
        return '+'.join(out) or '0'
    minus_one='+'+str(M.prime-1) if M.prime else '-1'
    es=[expr(f) for f in eq]+[expr(v,n)+minus_one for n,v in extras]
    text=','.join(vs)+'\n'+str(M.prime)+'\n'+',\n'.join(es or ['0'])+'\n'
    parts=[]
    for i in range(0,len(text),1500000):
        fn=str(stem)+'.ms.part'+str(len(parts));Path(fn).write_text(text[i:i+1500000]);parts.append(fn)
    # Small direct inputs are convenient for bounded local solver runs.
    if len(text)<1900000:Path(str(stem)+'.ms').write_text(text)
    meta=dict(prime=M.prime,variables=vs,equations=len(es),parts=parts,rank_guard=rank,guards=getattr(M,'test_guards',[]),
              target=str(target) if target is not None else None,bytes=len(text))
    Path(str(stem)+'.input.json').write_text(json.dumps(meta,indent=2)+'\n')
    print('EXPORTED '+str(stem)+'.input.json',flush=True)
    return meta


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--stage',type=int,default=8)
    ap.add_argument('--prime',type=int,default=32003)
    ap.add_argument('--pars',default='1,0,1,0,0,0,0')
    ap.add_argument('--free',default='');ap.add_argument('--tag',default='B')
    ap.add_argument('--mode',choices=['B','R'],default='B')
    ap.add_argument('--solve',type=int,default=0);ap.add_argument('--rank',action='store_true')
    ap.add_argument('--compat-final',action='store_true',help='Final MHS compatibility only; line constraints stop at L-3')
    ap.add_argument('--solve-final-only',action='store_true')
    ap.add_argument('--tests',default='',help='Comma-separated target names; default all')
    ap.add_argument('--zero-param',action='store_true',help='In mode B set q=r-delta-(c1-d)/c-c*(2alpha-c-d), including free parameters')
    ap.add_argument('--guards',default='',help='Optional explicit nonzero guards: pressure,flux,strain')
    ap.add_argument('--cap',type=int,default=1500000)
    args=ap.parse_args();assert re.fullmatch(r'[A-Za-z0-9_-]+',args.tag)
    cls=LineModel if args.mode=='B' else WLineModel
    M=cls(args.stage,args.pars.split(','),args.prime,list(filter(None,args.free.split(','))))
    M.test_guards=list(filter(None,args.guards.split(',')))
    if args.zero_param:
        assert args.mode=='B' and 'q' not in M.free
        _,f=M.raw(2);z=M.ctx.constant(0)
        c=f['cv'][0];c1=f['cv'].get(1,z);d=f['dv'].get(0,z)
        alpha=f['B'][0].get((0,1,0),z);delta=f['B'][2].get((1,0,0),z)
        r=2*f['p'].get((2,0,0),z)
        q=r-delta-(c1-d)/c-c*(2*alpha-c-d)
        for j,col in enumerate(M.S.cols):
            if col[0]=='p' and M.S.R.mons[col[3]]==(0,2,0):M.X[j]=q*M.scalar('1/2')
        M.history.append(dict(zero_strain_parameterization='q=r-delta-(c1-d)/c-c*(2alpha-c-d)',q=str(q)))
    assert not any(M.residual(2,True)[1]);assert not M.line_conditions(2),'Z2 must have normalized t=0 in mode B'
    records=[]
    for lev in range(3,args.stage+1):
        if args.compat_final and lev==args.stage:
            info=M.step(lev,True)
        else:
            info=M.line_step(lev)
        stem=ROOT/'runs'/f'{args.tag}_p{args.prime}_L{lev}'
        M.export(stem,True)
        targets=M.targets()
        item=dict(stage=lev,targets={k:str(v) for k,v in targets.items()},W=str(M.W()),tests={})
        for name,target in targets.items():
            if args.tests and name not in args.tests.split(','):continue
            ss=str(stem)+'_'+name;meta=write_test(M,ss,target,args.rank)
            if args.solve and (not args.solve_final_only or lev==args.stage) and meta['bytes']<1900000 and args.prime:
                ts=time.monotonic()
                with open(ss+'.solver.txt','w') as log:
                    result=subprocess.run(['timeout',str(args.solve),'msolve','-f',ss+'.ms','-o',ss+'.answer','-t','6','-g','1'],stdout=log,stderr=subprocess.STDOUT)
                answer=Path(ss+'.answer').read_text() if Path(ss+'.answer').exists() else ''
                item['tests'][name]=dict(returncode=result.returncode,seconds=time.monotonic()-ts,
                                        unit=result.returncode==0 and bool(re.search(r'\[\s*1\s*\]\s*:\s*$',answer)),answer=answer[-300:])
                print('SOLVE',name,json.dumps(item['tests'][name]),flush=True)
        records.append(item)
        (ROOT/'runs'/f'{args.tag}_p{args.prime}_results.json').write_text(json.dumps(records,indent=2)+'\n')
        if info['terms']+info['Xterms']>args.cap:print('TERM_CAP_UNDECIDED',flush=True);break
    print('FINISHED',flush=True)

if __name__=='__main__':main()
