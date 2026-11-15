"""Exact invariant vacuum stage exporter, with a fixed rational first jet.

Only reads previous lanes.  All output is under swarm/X29/runs.  Invoke only
through swarm/sw run X29.  Constant-pivot elimination preserves every
component of the selected (possibly free-second-jet) slice.
"""
import argparse
import json
import sys
import resource
import os
import subprocess
import time
from fractions import Fraction
from pathlib import Path
import numpy as np
from flint import fmpq, fmpq_mat, fmpq_mpoly_ctx, nmod_mpoly_ctx
resource.setrlimit(resource.RLIMIT_CORE,(0,0))

sys.path.insert(0, 'swarm/X13')
from model import Model, q, assemble


def parity(m):
    return (m[1] + m[2]) % 2


class InvariantModel(Model):
    def __init__(self, L, pars, free2=False, prime=0, rankchart=False,
                 freea=False, unit_k=False, localize_rank=False,
                 strain_coords=False, localize_generic=False, zero_h=False):
        # pars=(a,h,k,r,t), B0=e_z, u0=(0,a,1).
        self.L=L; self.pars=pars; self.free2=free2; self.prime=prime
        rankchart=rankchart or localize_rank
        self.invert=[]; self.span=False; self.rankchart=rankchart; self.pairs=[]
        self.freea=freea; self.unit_k=unit_k; self.strain_coords=strain_coords
        self.localize_generic=localize_generic
        self.zero_h=zero_h
        self.S,self.terms,self.linear=assemble(L)
        S=self.S; R=S.R; free=R.harmonic_basis()[2]
        self.cm=np.array([parity(free[c[2]])==1 if c[0]=='chi'
                          else parity(R.mons[c[3]])==(1 if c[2]==0 else 0)
                          for c in S.cols])
        self.rm=np.array([parity(R.mons[r[3]])==(1 if r[0]=='div'
                         else (0 if r[0]=='dot' or r[2]==0 else 1))
                         for r in S.rows])
        self.names=(['a','ia'] if freea else [])
        if freea:self.pairs=[(0,1)]
        if free2:
            if not zero_h:self.names.append('h')
            if not unit_k:self.names.append('k')
            self.names+=['s','omega'] if strain_coords else ['r','t']
        if localize_generic:
            assert free2 and strain_coords
            for name in (('s',) if zero_h else ('h','s')):
                j=self.names.index(name); k=len(self.names)
                self.names.append('iv_'+name);self.pairs.append((j,k))
        self.kvars={}
        for lev in range(3,L+1):
            self.kvars[lev]=list(range(len(self.names),len(self.names)+lev//2+3))
            self.names.extend(f'k{lev}v{i}' for i in range(lev//2+3))
        if rankchart:self.names.append('rankW')
        if localize_rank:
            j=self.names.index('rankW'); k=len(self.names)
            self.names.append('iv_rankW'); self.pairs.append((j,k))
        self.ctx=(nmod_mpoly_ctx.get(self.names,prime,ordering='degrevlex')
                  if prime else fmpq_mpoly_ctx.get(self.names,ordering='degrevlex'))
        C=self.ctx; self.X=[C.constant(0) for _ in range(S.nunk)]
        a,h,k,r,t=map(self.scalar,pars)
        if freea:a=C.gen(self.names.index('a'))
        if free2:
            h=C.constant(0) if zero_h else C.gen(self.names.index('h'))
            if strain_coords:
                s=C.gen(self.names.index('s'));omega=C.gen(self.names.index('omega'))
                r=s+omega;t=s-omega
            else:
                r=C.gen(self.names.index('r'));t=C.gen(self.names.index('t'))
            k=C.constant(1) if unit_k else C.gen(self.names.index('k'))
        self.a=a
        H=[[0,h,k],[h,0,0],[k,0,0]]
        U=[[0,r,a*h+k],[t,0,0],[-a*h-k,0,0]]
        for j,col in enumerate(S.cols):
            if col[1]>2 or not self.cm[j]:continue
            if col[0]=='chi':
                m=free[col[2]]
                if col[1]==1:v=int(m==(0,0,1))
                else:
                    ii=[i for i in range(3) for _ in range(m[i])]
                    v=H[ii[0]][ii[1]]
                    if ii[0]==ii[1]:v=v*self.scalar(Fraction(1,2))
            elif col[1]==1:v=[0,a,1][col[2]]
            else:v=U[col[2]][R.mons[col[3]].index(1)]
            self.X[j]=v if hasattr(v,'compose') else C.constant(self.scalar(v))
        # Discard identically-zero anti-invariant terms, making high stages smaller.
        self.terms={key:v for key,v in self.terms.items()
                    if self.rm[key[0]] and self.cm[key[1]] and self.cm[key[2]]}
        self.linear=[(r,c,v) for r,c,v in self.linear if self.rm[r] and self.cm[c]]
        self.eqs=[]; self.stats=[]; self.kernel_coordinates={}

    def residual(self,lev):
        inds=np.flatnonzero((self.S.rowlev==lev)&self.rm)
        ii={int(v):i for i,v in enumerate(inds)}
        b=[self.ctx.constant(0) for _ in inds]
        for (r,c,u),v in self.terms.items():
            if r in ii:b[ii[r]]+=self.scalar(v)*self.X[c]*self.X[u]
        for r,c,v in self.linear:
            if r in ii:b[ii[r]]+=self.scalar(v)*self.X[c]
        if lev==1:b[0]-=1
        return b

    def symbol(self,lev):
        S=self.S; ri=np.flatnonzero((S.rowlev==lev)&self.rm)
        ci=np.flatnonzero((S.collev==lev)&self.cm)
        rm={int(v):i for i,v in enumerate(ri)}; cm={int(v):i for i,v in enumerate(ci)}
        A=[[fmpq(0) for _ in ci] for _ in ri]
        for (r,c,u),v in self.terms.items():
            if r not in rm:continue
            if c in cm and S.collev[u]==1:
                uq=[fmpq(0),q(self.pars[0]),fmpq(1)][S.cols[u][2]]
                A[rm[r]][cm[c]]+=q(v)*uq
            if u in cm and S.collev[c]==1:
                bq=int(S.R.harmonic_basis()[2][S.cols[c][2]]==(0,0,1))
                A[rm[r]][cm[u]]+=q(v)*bq
        for r,c,v in self.linear:
            if r in rm and c in cm:A[rm[r]][cm[c]]+=q(v)
        nr=len(ri); nc=len(ci)
        M=fmpq_mat([row+[fmpq(int(i==j)) for j in range(nr)] for i,row in enumerate(A)])
        M,_=M.rref(); piv=[]
        for i in range(nr):
            for j in range(nc):
                if M[i,j]:piv.append(j);break
            else:break
        assert nc-len(piv)==lev//2+3,(lev,nc,len(piv))
        return M,piv,ci

    def export(self,stem):
        super().export(stem)
        path=Path(stem+'.json');data=json.loads(path.read_text())
        data['invariant_chart']=dict(
            involution='(x,y,z)->(x,-y,-z); chi odd; u anti-invariant',
            B0=[0,0,1],u0=[0,'a' if self.freea else self.pars[0],1],
            freea=self.freea,free2=self.free2,unit_k=self.unit_k,zero_h=self.zero_h,
            strain_coordinates=self.strain_coords,generic_localization=self.localize_generic,
            low_parameter_names=(['a'] if self.freea else [])+
                ((([] if self.zero_h else ['h'])+([] if self.unit_k else ['k']))+
                 (['s','omega'] if self.strain_coords else ['r','t']) if self.free2 else []),
            low_parameter_note='pars entries corresponding to free variables are placeholders, not fixed values',
            localized_units=[self.names[j] for j,k in self.pairs],
            inverse_relations=[f'{self.names[j]}*{self.names[k]}=1' for j,k in self.pairs])
        path.write_text(json.dumps(data,indent=2))

    def use_rank_chart(self):
        # On a=0 the rank invariant can already be fixed by the second jet.
        # Keep its defining equation if there is no invertible cubic pivot.
        try:
            return super().use_rank_chart()
        except ValueError as e:
            if str(e) != 'No constant rank-chart pivot':
                raise
            self.eqs.append(self.ranktwo()-self.ctx.gen(self.names.index('rankW')))
            self.chart_substitution={'description':'W definition retained as equation; no cubic pivot'}


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--stage',type=int,default=10)
    ap.add_argument('--pars',default='1,1,1,1,1',help='a,h,k,r,t')
    ap.add_argument('--free2',action='store_true')
    ap.add_argument('--prime',type=int,default=0)
    ap.add_argument('--tag',default='inv_fixed2')
    ap.add_argument('--span',action='store_true')
    ap.add_argument('--rankchart',action='store_true')
    ap.add_argument('--localize-rank',action='store_true')
    ap.add_argument('--stop-terms',type=int,default=300000)
    args=ap.parse_args()
    # Optional one-shot audit, consumed only at a serial model boundary.
    # The outer model has not allocated its arrays yet, so this preserves
    # the lane's single-heavy-job rule. It never changes the model equations.
    queued=Path('swarm/X29/runs/queued_serial_audit.json')
    if queued.exists():
        running=queued.with_name('queued_serial_audit.running.json')
        queued.rename(running)
        job=json.loads(running.read_text())
        assert job['script'].startswith('swarm/X29/')
        assert job['log'].startswith('swarm/X29/runs/')
        seconds=min(int(job.get('seconds',60)),60)
        start=time.time()
        env=dict(os.environ,SW_TIMEOUT=str(seconds),SW_MEM_GB='4')
        with open(job['log'],'w') as out:
            try:
                rc=subprocess.run(['swarm/sw','run','X29',job['script']]+job.get('args',[]),
                                  stdout=out,stderr=subprocess.STDOUT,env=env,
                                  timeout=seconds+5).returncode
            except subprocess.TimeoutExpired:
                rc=124
        job.update(returncode=rc,elapsed_seconds=time.time()-start)
        running.with_name('queued_serial_audit.done.json').write_text(json.dumps(job,indent=2))
        running.unlink()
        print(json.dumps(dict(serial_audit=job)),flush=True)
    M=InvariantModel(args.stage,args.pars.split(','),args.free2,args.prime,
                     args.rankchart,localize_rank=args.localize_rank)
    M.span=args.span
    for lev in (1,2):assert not any(M.residual(lev))
    Path('swarm/X29/runs').mkdir(exist_ok=True)
    for lev in range(3,args.stage+1):
        info=M.step(lev,lev==args.stage and lev>=4)
        if lev==3 and M.rankchart:M.use_rank_chart()
        M.export(f'swarm/X29/runs/{args.tag}_L{lev}')
        if info['terms']+info['Xterms']>args.stop_terms:
            print('Stopped at explicit term cap; this is not an emptiness result.',flush=True)
            break


if __name__=='__main__':main()
