"""Invariant MHS exporter with exactly the automatic E1_z rows removed.

No coefficient column, profile, guard or genuine compatibility row is
discarded.  The exact cleared-equation proof is syzygy_reduction.md.
Run only through swarm/sw run X32; all output remains in this directory.
"""
import argparse
import json
from pathlib import Path
import random
import re
import time

import numpy as np
from flint import fmpq, fmpq_mat

from mhs_model import MHSModel, ROOT
from symbol import invariant_symbol, invariant_masks


class SyzygyModel(MHSModel):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.full_invariant_rm=self.rm.copy()
        self.dropped_rows=[]
        for i,(kind,level,component,index) in enumerate(self.S.rows):
            if self.rm[i] and kind=='E1' and component==2 and self.S.R.mons[index][2]>=1:
                self.rm[i]=False
                self.dropped_rows.append(i)
        self.syzygy_symbol_records={}

    def symbol(self,lev):
        if lev not in self.symbol_cache:
            full_ri,ci,A,_,full_piv=invariant_symbol(self.S,lev,self.pars[0])
            selected=[j for j,row in enumerate(full_ri) if self.rm[row]]
            ri=np.array([full_ri[j] for j in selected],dtype=int)
            nr,nc=len(ri),len(ci)
            entries=[[A[i,j] for j in range(nc)] for i in selected]
            reduced_A=fmpq_mat(entries)
            augmented=fmpq_mat([row+[fmpq(int(i==j)) for j in range(nr)]
                                for i,row in enumerate(entries)])
            M,_=augmented.rref()
            piv=[]
            for i in range(nr):
                for j in range(nc):
                    if M[i,j]: piv.append(j);break
                else: break
            assert len(piv)==len(full_piv),('syzygy deletion changed rank',lev,len(piv),len(full_piv))
            assert nr-len(piv)==sum((m[1]+m[2])%2==1 for m in self.S.R.mons if sum(m)==lev-4)
            self.symbol_cache[lev]=(ri,ci,reduced_A,M,piv)
            self.syzygy_symbol_records[lev]=dict(
                level=lev,full_invariant_rows=len(full_ri),kept_rows=nr,
                removed_automatic_rows=len(full_ri)-nr,all_invariant_columns=nc,
                rank=len(piv),kernel=nc-len(piv),genuine_cokernel=nr-len(piv),
                full_and_reduced_rank_agree=True)
        return self.symbol_cache[lev]

    def full_residual_check(self,lev):
        """Check ALL original cleared rows, including parity-zero/dropped rows."""
        previous=self.rm
        self.rm=np.ones(len(self.S.rows),dtype=bool)
        try: ri,values=MHSModel.residual(self,lev,alllevels=True)
        finally: self.rm=previous
        failures=[self.S.rows[ri[j]] for j,value in enumerate(values) if value]
        if failures: raise AssertionError(('full cleared residual is not identically zero',failures[:5]))
        return dict(stage=lev,full_original_rows=len(ri),all_identically_zero=True,
                    field='Q' if not self.prime else 'F_'+str(self.prime))

    def export(self,stem,savejet=False):
        super().export(stem,savejet)
        path=Path(str(stem)+'.json')
        data=json.loads(path.read_text())
        data['automatic_syzygy_reduction']=dict(
            dropped='E1_z cleared-row monomials with z exponent >=1',
            proof='swarm/X32/syzygy_reduction.md',
            all_columns_retained=True,
            records=[self.syzygy_symbol_records[k] for k in sorted(self.syzygy_symbol_records)],
            characteristic_condition='Q, or characteristic greater than target stage; symbol denominators must also remain units')
        data['coverage']='All invariant higher coefficients free. Exactly the automatic divergence syzygy rows are omitted, by an ideal-preserving triangular reconstruction. No rank-two guard imposed.'
        text=json.dumps(data,indent=2)+'\n'
        assert len(text.encode())<1900000
        path.write_text(text)


def scalar_identity_audit(stage=8,prime=32003,trial=0):
    """Off-shell identity plus reconstruction at an arbitrary invariant jet.

    This does not assume force balance, Q=0, or the level-two equations.
    Its valid audit range n<=stage-2 avoids every truncation-edge derivative.
    """
    from cart import Cart
    S=Cart(stage,p=prime);R=S.R
    cm,_=invariant_masks(S)
    rng=random.Random(87123+prime+trial)
    X=np.zeros(S.nunk,dtype=np.int64)
    for j,(kind,lev,comp,index) in enumerate(S.cols):
        if lev==1:
            if kind=='p': X[j]=int(R.mons[index]==(1,0,0))
            elif kind=='B': X[j]=int(comp==2)
            else: X[j]=1
        elif cm[j]: X[j]=rng.randrange(prime)
    f=S.fields(X)
    F=f['F'];F2=R.mul(F,F)
    E=[R.mul(F,e) for e in f['E1']]
    Qstar=R.mul(F,f['Q'])
    V=[(R.d(F,j)-f['gp'][j])%prime for j in range(3)]
    a2=(R.mul(F,f['C'])+R.mul(F2,f['D']))%prime
    a3=(R.mul(F,f['dC'])+R.mul(F,f['D'])+f['C']+R.mul(F2,f['dD']))%prime
    fixed=(-Qstar+R.mul(a2,f['E2'])+R.mul(a3,f['E3']))%prime
    rhs=(fixed+S.dot(V,E))%prime
    difference=(R.mul(F,S.div(E))-rhs)%prime
    valid=R.deg<=stage-3
    assert not difference[valid].any(),('cleared off-shell identity failed',prime,trial)

    # Keep E_z at z=0 and reconstruct every other coefficient by ascending
    # total degree from the literal identity, with all other residuals arbitrary.
    restored=R.zero()
    for i,m in enumerate(R.mons):
        if m[2]==0: restored[i]=E[2][i]
    transverse=(R.d(E[0],0)+R.d(E[1],1))%prime
    reconstructed=0
    for degree in range(1,stage-1):
        current=[E[0],E[1],restored]
        div_rhs=R.mul(f['Fi'],(fixed+S.dot(V,current))%prime)
        for i,m in enumerate(R.mons):
            if sum(m)!=degree or not m[2]: continue
            mm=(m[0],m[1],m[2]-1);index=R.idx[mm]
            restored[i]=(int(div_rhs[index])-int(transverse[index]))*pow(m[2],-1,prime)%prime
            reconstructed+=1
    valid=R.deg<=stage-2
    assert not ((restored-E[2])%prime)[valid].any(),('triangular reconstruction failed',prime,trial)
    return dict(stage=stage,prime=prime,trial=trial,arbitrary_invariant_off_shell=True,
                identity_through_degree=stage-3,identity_passed=True,
                reconstructed_E1z_coefficients=reconstructed,
                reconstruction_through_degree=stage-2,reconstruction_passed=True)


def audit():
    started=time.monotonic()
    model=SyzygyModel(6,('1','2','1','1','2','1','3'),0,())
    chart=[]
    for lev in range(3,7):
        model.step(lev,False)
        assert not model.eqs,('unexpected retained generic Q6 equation',lev)
        chart.append(model.full_residual_check(lev))
    scalar=[scalar_identity_audit(8,p,k) for p in (32003,32009) for k in range(2)]
    # Scalar symbol-only check includes the actual requested stage twelve.
    high=SyzygyModel(12,('1','2','1','1','2','1','3'),0,())
    high.symbol(12)
    data=dict(exact_Q_chart=chart,off_shell_scalar_checks=scalar,
              stage12_symbol=high.syzygy_symbol_records[12],seconds=time.monotonic()-started)
    (ROOT/'runs/syzygy_audit.json').write_text(json.dumps(data,indent=2)+'\n')
    print('SYZYGY_AUDIT_PASS',json.dumps(data),flush=True)


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--stage',type=int,default=12)
    ap.add_argument('--prime',type=int,default=32003)
    ap.add_argument('--pars',default='1,2,1,1,2,1,3')
    ap.add_argument('--free',default='')
    ap.add_argument('--tag',default='syzygy_generic')
    ap.add_argument('--full-final',action='store_true')
    ap.add_argument('--stop-terms',type=int,default=1000000)
    ap.add_argument('--savejet',action='store_true')
    ap.add_argument('--audit','--check',dest='audit',action='store_true')
    args=ap.parse_args()
    if args.audit: audit();return
    assert re.fullmatch(r'[A-Za-z0-9_-]+',args.tag)
    assert not args.prime or args.prime>args.stage
    model=SyzygyModel(args.stage,args.pars.split(','),args.prime,list(filter(None,args.free.split(','))))
    assert not any(model.residual(2,True)[1])
    print('Z2_PASS',flush=True)
    for lev in range(3,args.stage+1):
        final=lev==args.stage
        info=model.step(lev,final and not args.full_final)
        model.export(ROOT/'runs'/f'{args.tag}_p{args.prime}_L{lev}',final or args.savejet)
        if any(f.is_constant() and f for f in model.eqs):
            print('UNIT_IDEAL_CONSTANT',flush=True);break
        if info['terms']+info['Xterms']>args.stop_terms:
            print('TERM_CAP_UNDECIDED',flush=True);break


if __name__=='__main__':main()
