"""The beta0_sub chart W*(W-2/3)!=0, without fixing W.

Run only through swarm/sw run X32.  The fixed second jet is exactly
(c,alpha,delta,d,c1,r,q)=(1,1/2,-1,0,0,0,0).  The independent proof in
beta0_sub_boundary.md excludes W=2/3 for REAL stage-five completions.
Thus this chart covers every real rank-two stage-L jet for L>=5 on this
slice.  Over C or F_p it covers only the stated localized chart.

The unit ring has generators W, i=1/W, j=1/(W-a), a=2/3.  Its exact
relations are W*i=1, W*j=a*j+1, i*j=(j-i)/a.  With W,i,j first in
degrevlex order these three monic polynomials form a Groebner basis:
their leading monomials are Wi,Wj,ij; each of the three S-polynomials
reduces to zero using the displayed identities.  Reduction therefore
changes an expression only by a member of the explicitly exported ideal.

An affine pivot is inverted only after its coefficient is certified as
q*W^m*(W-a)^n in this localized ring, q a nonzero field scalar and m,n
integers.  Clearing i/j denominators and repeated exact polynomial
division supplies the certificate; a final inverse-product check is
mandatory.  No other polynomial factor is inverted.
"""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import re

from mhs_model import MHSModel, ROOT, span_reduce
from rank_model import RankModel


FIXED = ('1','1/2','-1','0','0','0','0')
UNIT_NAMES = ('rankW','ivW','jvW')


class ShiftRankModel(RankModel):
    def __init__(self,L=12,pars=FIXED,prime=0,free=()):
        if tuple(map(Fraction,map(str,pars))) != tuple(map(Fraction,FIXED)) or free:
            raise ValueError('ShiftRankModel is restricted to the fixed beta0_sub second jet')
        if prime in (2,3): raise ValueError('Characteristics 2 and 3 are excluded')
        self._relations_cache=None
        # Initialize the raw model directly: RankModel's constructor inserts
        # only two units, whereas this chart protects three from the outset.
        MHSModel.__init__(self,L,pars,prime,free)
        self.master_names=list(UNIT_NAMES)+[n for lev in self.knames for n in self.knames[lev]]
        self.compact(3)

    def compact(self,nextlev=None):
        actual_free=self.free
        self.free=list(actual_free)+list(UNIT_NAMES)
        try: MHSModel.compact(self,nextlev)
        finally: self.free=actual_free
        self._relations_cache=None

    def units(self):
        return tuple(self.ctx.gen(self.names.index(n)) for n in UNIT_NAMES)

    def relations(self):
        if self._relations_cache is None:
            W,iw,jw=self.units();a=self.scalar('2/3')
            self._relations_cache=(W*iw-1,W*jw-a*jw-1,iw*jw-(jw-iw)/a)
        return self._relations_cache

    def red(self,f):
        if not f or f.is_constant(): return f
        degrees=f.degrees()
        if sum(degrees[self.names.index(n)]>0 for n in UNIT_NAMES)<2:
            return f
        # Each replacement strictly lowers total degree of the changed unit
        # monomial, so iteration terminates; no assumed numerical tolerance.
        while True:
            before=f
            for g in self.relations():
                if f: f=divmod(f,g)[1]
            if f==before: return f

    def unit_inverse(self,coefficient):
        """Return inverse and factor certificate, or None for forbidden pivots."""
        coefficient=self.red(coefficient)
        if not coefficient: return None
        wi,ii,ji=(self.names.index(n) for n in UNIT_NAMES)
        allowed={wi,ii,ji}
        data=coefficient.to_dict()
        if any(any(exponent and k not in allowed for k,exponent in enumerate(m)) for m in data):
            return None
        imax=int(max(m[ii] for m in data))
        jmax=int(max(m[ji] for m in data))
        W,iw,jw=self.units();shift=W-self.scalar('2/3')
        numerator=self.red(coefficient*W**imax*shift**jmax)
        if any(m[ii] or m[ji] for m in numerator.to_dict()):
            raise AssertionError('Denominator clearing left inverse variables')
        powers=[]
        for factor in (W,shift):
            exponent=0
            while not numerator.is_constant():
                quotient,remainder=divmod(numerator,factor)
                if remainder: break
                numerator=quotient;exponent+=1
            powers.append(exponent)
        if not numerator or not numerator.is_constant(): return None
        scalar=next(iter(numerator.to_dict().values()))
        m,n=powers[0]-imax,powers[1]-jmax
        inverse=self.ctx.constant(1)/scalar
        inverse*=iw**m if m>=0 else W**(-m)
        inverse*=jw**n if n>=0 else shift**(-n)
        inverse=self.red(inverse)
        if self.red(coefficient*inverse)!=self.ctx.constant(1):
            raise AssertionError('Pivot inverse certificate failed')
        return inverse,dict(scalar=str(scalar),W_exponent=m,W_minus_shift_exponent=n,
                            denominator_clearing_powers=[imax,jmax],
                            inverse_product_verified=True)

    def affine_eliminate(self,lev):
        count=0
        unit_indices={self.names.index(n) for n in UNIT_NAMES}
        protected=unit_indices|{self.names.index(n) for n in self.free}
        while True:
            self.eqs=[f for f in self.eqs if f]
            best=None;inverse_cache={}
            for ei,equation in enumerate(self.eqs):
                data=equation.to_dict();candidates={};bad=set()
                for monomial,coefficient in data.items():
                    support=[j for j,d in enumerate(monomial) if d and j not in unit_indices]
                    if len(support)==1 and monomial[support[0]]==1:
                        j=support[0];m=list(monomial);m[j]=0
                        candidates.setdefault(j,{})[tuple(m)]=coefficient
                    else: bad.update(support)
                for j,terms in candidates.items():
                    if j in bad or j in protected: continue
                    cp=self.red(self.ctx.from_dict(terms));key=str(cp)
                    if key not in inverse_cache: inverse_cache[key]=self.unit_inverse(cp)
                    certified=inverse_cache[key]
                    if certified is None: continue
                    preference=(len(data),-j)
                    if best is None or preference<best[0]:
                        best=(preference,ei,j,cp,certified)
            if best is None: break
            _,ei,j,cp,(inverse,certificate)=best
            equation=self.eqs.pop(ei)
            rhs=self.red(-(equation-cp*self.ctx.gen(j))*inverse)
            substitution=list(self.ctx.gens());substitution[j]=rhs
            self.eqs=[self.red(f.compose(*substitution)) if f.degrees()[j]>0 else f for f in self.eqs]
            self.X=[self.red(f.compose(*substitution)) if f.degrees()[j]>0 else f for f in self.X]
            self.pivots.append(dict(level=lev,variable=self.names[j],coefficient=str(cp),
                                    inverse=str(inverse),rhs_terms=len(rhs),
                                    allowed_unit_factorization=certificate))
            count+=1
        return count

    def eliminate(self,lev):
        count=0
        while True:
            self.eqs=[self.red(f) for f in self.eqs]
            self.X=[self.red(f) for f in self.X]
            count+=self.affine_eliminate(lev)
            self.eqs=span_reduce(self.eqs,self.ctx,self.prime,cap=12000)
            self.eqs=[self.red(f) for f in self.eqs]
            n=self.affine_eliminate(lev)
            count+=n
            if not n: break
        return count

    def export(self,stem,savejet=False):
        relations=self.relations()
        self.eqs.extend(relations)
        try: MHSModel.export(self,stem,savejet)
        finally: del self.eqs[-len(relations):]
        path=Path(str(stem)+'.json');metadata=json.loads(path.read_text())
        metadata['coverage']=(
            'Every higher invariant field, pressure and profile coefficient remains free on '
            'W*(W-2/3)!=0 at the fixed beta0_sub second jet. All real rank-two stage-L '
            'completions for L>=5 lie in this chart by beta0_sub_boundary.md. '
            'Complex and finite-field coverage is only this explicit localized chart.')
        metadata['shift_rank_chart']=dict(
            fixed_second_jet=list(FIXED),shift='2/3',W_fixed=False,
            W_definition='B0 dot (grad F cross grad(B.grad F))',
            inverse_relations=['rankW*ivW-1','(rankW-2/3)*jvW-1'],
            reduction_relation='ivW*jvW-(jvW-ivW)/(2/3)',
            allowed_pivots='q*rankW^m*(rankW-2/3)^n, q nonzero field scalar, m,n integers; inverse checked exactly',
            real_boundary_proof='swarm/X32/beta0_sub_boundary.md',
            excluded_characteristics=[2,3],
            note='The real boundary theorem is not a finite-field or complex boundary exclusion.')
        text=json.dumps(metadata,indent=2)+'\n'
        assert len(text.encode())<1900000
        path.write_text(text)

    def check_unit_algebra(self):
        W,iw,jw=self.units();a=self.scalar('2/3');one=self.ctx.constant(1)
        for relation in self.relations(): assert not self.red(relation)
        examples=[one,W,W-a,8-12*W,W**2*(W-a)**3,iw,jw,(W-a)*iw**2]
        records=[]
        for cp in examples:
            inverse,certificate=self.unit_inverse(cp)
            assert self.red(cp*inverse)==one
            records.append(dict(coefficient=str(cp),inverse=str(inverse),certificate=certificate))
        assert self.unit_inverse(iw+jw) is None
        assert self.unit_inverse(self.ctx.gen(self.names.index(self.knames[3][0]))) is None
        print('SHIFT_UNIT_ALGEBRA_PASS',json.dumps(dict(prime=self.prime,examples=records)),flush=True)


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--stage',type=int,default=12)
    ap.add_argument('--prime',type=int,default=32003)
    ap.add_argument('--tag',default='shift_rank_beta0_sub')
    ap.add_argument('--full-final',action='store_true')
    ap.add_argument('--stop-terms',type=int,default=1000000)
    ap.add_argument('--savejet',action='store_true')
    ap.add_argument('--check-algebra',action='store_true')
    args=ap.parse_args()
    assert re.fullmatch(r'[A-Za-z0-9_-]+',args.tag)
    model=ShiftRankModel(args.stage,prime=args.prime)
    if args.check_algebra: model.check_unit_algebra()
    assert not any(model.residual(2,True)[1])
    print('Z2_PASS',flush=True)
    for lev in range(3,args.stage+1):
        info=model.step(lev,lev==args.stage and not args.full_final)
        if lev==3: model.rank_chart()
        model.export(ROOT/'runs'/f'{args.tag}_p{args.prime}_L{lev}',args.savejet)
        if any(f.is_constant() and f for f in model.eqs):
            print('UNIT_IDEAL_CONSTANT',flush=True);break
        if info['terms']+info['Xterms']>args.stop_terms:
            print('TERM_CAP_UNDECIDED',flush=True);break


if __name__=='__main__': main()
