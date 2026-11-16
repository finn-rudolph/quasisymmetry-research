"""Invariant MHS prolongation with bounded, early modular Groebner reduction.

Run only through swarm/sw run X32.  This is exact finite-field computation,
recorded as CLAIM evidence.  No coefficient is fixed and no guard inverted.
On solver timeout, bad output or failed inclusion checks the original model
is retained.  Characteristic-zero prolongation is deliberately unsupported.
"""
import argparse
import json
from pathlib import Path
import re
import time

from flint import fmpq_mpoly, fmpq_mpoly_ctx

from reduced_model import ReducedModel
from mhs_model import ROOT, tracked_eliminate
from solve_export import prepare, run_solver, chunks, bounded_write, digest


def full_remainder(polynomial, divisors, deadline=None, max_passes=1000):
    """Iterate exact one-divisor remainders to a simultaneous normal form.

    Each changed polynomial differs by an explicit multiple of a divisor.
    If divisors form a Groebner basis, the fixed point is its unique normal
    form.  The function never returns an unfinished remainder as complete.
    """
    if not polynomial: return polynomial
    for _ in range(max_passes):
        previous = polynomial
        for divisor in divisors:
            if deadline is not None and time.monotonic() > deadline:
                raise TimeoutError('normal-form reduction budget expired')
            if polynomial and divisor:
                polynomial = divmod(polynomial, divisor)[1]
                if not polynomial: return polynomial
        if polynomial == previous: return polynomial
    raise TimeoutError('normal-form reduction pass cap reached')


def parse_full_basis(status, expected_names, prime, ctx):
    if status['returncode'] != 0 or not status['expected_completed_basis_format']:
        raise ValueError('No completed expected basis output')
    if status.get('groebner_output') != 2:
        raise ValueError('Full coefficients, not a leading ideal, are required')
    raw = b''.join(Path(path).read_bytes() for path in status['answer_parts'])
    assert digest(raw) == status['answer_sha256']
    text = raw.decode()
    header = re.search(r'^#variable order:\s*(.*)$',text,re.M)
    if not header or [v.strip() for v in header[1].split(',')] != expected_names:
        raise ValueError('Unexpected solver variable order')
    characteristic = re.search(r'field characteristic:\s*(\d+)',text)
    if not characteristic or int(characteristic[1]) != prime:
        raise ValueError('Unexpected solver field')
    body = ''.join(line.strip() for line in text.splitlines() if not line.lstrip().startswith('#'))
    if body.endswith(':'): body=body[:-1]
    if not (body.startswith('[') and body.endswith(']')):
        raise ValueError('Malformed full-basis body')
    entries = [entry.strip() for entry in body[1:-1].split(',') if entry.strip()]
    count = re.search(r'length of basis:\s*(\d+)',text)
    if count and int(count[1]) != len(entries):
        raise ValueError('Incomplete basis element list')
    if any('[' in entry or ']' in entry for entry in entries):
        raise ValueError('Parametrization output is not a polynomial basis')
    CQ = fmpq_mpoly_ctx.get([str(g) for g in ctx.gens()],ordering='degrevlex')
    basis=[]
    for entry in entries:
        terms={}
        for m,c in fmpq_mpoly(entry,CQ).to_dict().items():
            den=int(c.denominator)%prime
            if not den: raise ValueError('Singular output denominator')
            terms[m]=int(c.numerator)*pow(den,-1,prime)%prime
        f=ctx.from_dict(terms)
        if f: basis.append(f)
    if any(f.is_constant() for f in basis):
        return [ctx.constant(1)]
    return basis


class GroebnerModel(ReducedModel):
    def __init__(self,*args,gb_from=7,gb_seconds=30,reduction_seconds=60,
                 tag='groebner_generic',**kwargs):
        super().__init__(*args,**kwargs)
        if not self.prime: raise ValueError('Early Groebner mode requires a finite prime field')
        self.gb_from,self.gb_seconds=gb_from,gb_seconds
        self.reduction_seconds=reduction_seconds
        self.gb_tag=tag
        self.gb_history=[]

    def export(self,stem,savejet=False):
        super().export(stem,savejet)
        path=Path(str(stem)+'.json')
        data=json.loads(path.read_text())
        data['early_groebner_history']=self.gb_history
        data['evidence_level']='Exact modular CLAIM; accepted full bases use trusted msolve with independent forward inclusion checks.'
        bounded_write(path,json.dumps(data,indent=2)+'\n')

    def groebner_reduce(self,lev):
        started=time.monotonic()
        source_stem=ROOT/'runs'/f'{self.gb_tag}_p{self.prime}_L{lev}_beforeGB'
        self.export(source_stem,False)
        source=Path(str(source_stem)+'.json')
        prepared,manifest=prepare(source,self.prime,'')
        solve_stem=ROOT/'runs'/f'{self.gb_tag}_p{self.prime}_L{lev}_GB'
        manifest['input_parts']=chunks(solve_stem,'input',prepared)
        bounded_write(str(solve_stem)+'.manifest.json',json.dumps(manifest,indent=2)+'\n')
        status=run_solver(prepared,solve_stem,self.gb_seconds,self.prime,groebner=2)
        manifest.update(status)
        status_path=Path(str(solve_stem)+'.status.json')
        bounded_write(status_path,json.dumps(manifest,indent=2)+'\n')
        record=dict(level=lev,status=str(status_path),solver_outcome=status['outcome'],
                    applied=False,source_equations=len(self.eqs),
                    source_terms=sum(len(f) for f in self.eqs))
        try:
            basis=parse_full_basis(status,manifest['variables'],self.prime,self.ctx)
            deadline=time.monotonic()+self.reduction_seconds
            # This verifies I_old is contained in I_returned.  The reverse
            # inclusion is independently certified when direct division by
            # the original generators succeeds; otherwise it relies on the
            # declared exact Groebner output of the trusted algebra tool.
            for index,f in enumerate(self.eqs):
                if full_remainder(f,basis,deadline):
                    raise ValueError('Original generator does not reduce to zero: '+str(index))
            record['all_old_generators_reduce_to_zero']=True
            reverse_deadline=min(deadline,time.monotonic()+10)
            reverse=True
            try:
                for f in basis:
                    if full_remainder(f,self.eqs,reverse_deadline):
                        reverse=False;break
                record['reverse_direct_division_completed']=True
            except TimeoutError:
                reverse=False
                record['reverse_direct_division_completed']=False
            record['reverse_inclusion_independently_certified']=reverse
            record['evidence_level']=('Exact modular ideal equality by both division checks.' if reverse else
                'Exact modular CLAIM: forward inclusion checked; reverse inclusion uses trusted msolve full-basis output.')
            # Work on a separate vector until all requested reductions finish.
            # On budget failure the model remains unchanged.
            old_terms=sum(len(f) for f in self.X)
            newX=[]
            changed=0
            for f in self.X:
                rem=full_remainder(f,basis,deadline)
                # Either representative is valid in the quotient. Avoid
                # increasing an individual expression solely for normal form.
                if len(rem)<=len(f):
                    newX.append(rem);changed+=int(rem!=f)
                else:newX.append(f)
            self.eqs,self.X,n=tracked_eliminate(
                basis,newX,self.ctx,[self.names.index(v) for v in self.free],[],self.pivots,lev)
            self.compact()
            record.update(applied=True,basis_elements=len(basis),
                          basis_terms=sum(len(f) for f in basis),
                          affine_substitutions=n,jet_coefficients_changed=changed,
                          jet_terms_saved=old_terms-sum(len(f) for f in self.X),
                          equations=len(self.eqs),equation_terms=sum(len(f) for f in self.eqs),
                          context=len(self.names))
        except (ValueError,AssertionError,TimeoutError) as error:
            record['reason_original_model_retained']=str(error)
        record['seconds']=time.monotonic()-started
        self.gb_history.append(record)
        print('EARLY_GROEBNER',json.dumps(record),flush=True)
        return record

    def step(self,lev,final=False):
        info=super().step(lev,final)
        if lev>=self.gb_from and self.eqs:
            record=self.groebner_reduce(lev)
            info['early_groebner_applied']=record['applied']
            info['equations']=len(self.eqs)
            info['terms']=sum(len(f) for f in self.eqs)
            info['Xterms']=sum(len(f) for f in self.X)
            info['context']=len(self.names)
            info['active']=len({n for e in self.eqs for n,d in zip(self.names,e.degrees()) if d>0})
            info['maxdegree']=int(max([e.total_degree() for e in self.eqs] or [0]))
            info['seconds']+=record['seconds']
        return info


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--stage',type=int,default=12)
    ap.add_argument('--prime',type=int,default=32003)
    ap.add_argument('--pars',default='1,2,1,1,2,1,3')
    ap.add_argument('--free',default='')
    ap.add_argument('--tag',default='groebner_generic')
    ap.add_argument('--gb-from',type=int,default=7)
    ap.add_argument('--gb-seconds',type=int,choices=[30,60],default=30)
    ap.add_argument('--reduction-seconds',type=int,default=60)
    ap.add_argument('--full-final',action='store_true')
    ap.add_argument('--stop-terms',type=int,default=1000000)
    ap.add_argument('--savejet',action='store_true')
    a=ap.parse_args()
    assert re.fullmatch(r'[A-Za-z0-9_-]+',a.tag)
    assert a.gb_from>=3 and a.reduction_seconds>0
    model=GroebnerModel(a.stage,a.pars.split(','),a.prime,list(filter(None,a.free.split(','))),
                        gb_from=a.gb_from,gb_seconds=a.gb_seconds,
                        reduction_seconds=a.reduction_seconds,tag=a.tag)
    assert not any(model.residual(2,True)[1])
    print('Z2_PASS',flush=True)
    for lev in range(3,a.stage+1):
        info=model.step(lev,lev==a.stage and not a.full_final)
        model.export(ROOT/'runs'/f'{a.tag}_p{a.prime}_L{lev}',a.savejet)
        if any(f.is_constant() and f for f in model.eqs):
            print('UNIT_IDEAL_CONSTANT_MODULAR_CLAIM',flush=True);break
        if info['terms']+info['Xterms']>a.stop_terms:
            print('TERM_CAP_UNDECIDED',flush=True);break


if __name__=='__main__':main()
