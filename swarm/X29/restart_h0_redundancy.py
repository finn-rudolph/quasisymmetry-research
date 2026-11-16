"""Verify/remove redundant quartics in the exact h=0,W=-2 Q model.

Only exact scalar linear algebra and polynomial identities; no Groebner
basis, polynomial division/localization, or new guard. Run via sw run X29.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
from flint import fmpq,fmpq_mat,fmpq_mpoly,fmpq_mpoly_ctx
sys.path.insert(0,'swarm/X13')
from artifacts import equations,read_json
from compact_model import write_model

EXPECTED_HASH='39a3d0ec827a69cd107785d52e46da4e0443f2fd0840f023694c00dab995744e'


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('model',nargs='?',default='swarm/X29/runs/restart_cert_h0_Wm2_Q_L10.json')
    ap.add_argument('--tag',default='restart_h0_redundant_reduced')
    ap.add_argument('--four-only',action='store_true',help='Skip the optional tiny affine-span solve')
    args=ap.parse_args();assert re.fullmatch(r'[A-Za-z0-9_-]+',args.tag)
    source=Path(args.model)
    assert source.resolve().is_relative_to(Path('swarm/X29').resolve())
    data=read_json(source);texts=equations(data)
    source_hash=hashlib.sha256(json.dumps(texts).encode()).hexdigest()
    assert source_hash==EXPECTED_HASH, 'This is a concrete audited fiber, not an arbitrary model'
    assert data['prime']==0 and data['stage']==10
    assert data['invariant_chart']['physical_low_map']==dict(a='1',h='0',k='1',r='1',t='1')
    assert data['fixed_rank_fiber']['W']=='-2' and data['ranktwo']=='-2'
    names=data['variables'];C=fmpq_mpoly_ctx.get(names,ordering='degrevlex')
    fs=[fmpq_mpoly(text,C) for text in texts]
    cubic_indices=[i for i,f in enumerate(fs) if int(f.total_degree())==3]
    quartic_indices=[i for i,f in enumerate(fs) if int(f.total_degree())==4]
    assert cubic_indices==[20,21] and quartic_indices==list(range(12,20))
    x=lambda name:C.gen(names.index(name))
    zero=C.constant(0)
    memberships={
        15:{20:x('k4v4'),21:zero},
        17:{20:zero,21:x('k3v2')},
        18:{20:zero,21:x('k3v3')-C.constant(fmpq(27,16))},
        19:{20:zero,21:x('k4v4')},
    }
    for target,multipliers in memberships.items():
        assert sum((h*fs[i] for i,h in multipliers.items()),zero)==fs[target]
    explicit_four_verified=True
    span_report=dict(attempted=not args.four_only)
    if not args.four_only:
        affine=[C.constant(1)]+list(C.gens())
        basis=[h*fs[i] for i in cubic_indices for h in affine]
        descriptions=[(i,h) for i in cubic_indices for h in affine]
        union=set().union(*(set(f.to_dict()) for f in basis+[fs[i] for i in quartic_indices]))
        mons=sorted(union,key=lambda m:(sum(m),m),reverse=True)
        bd=[f.to_dict() for f in basis];td=[fs[i].to_dict() for i in quartic_indices]
        matrix=fmpq_mat([[d.get(m,0) for d in bd]+[d.get(m,0) for d in td] for m in mons])
        R,_=matrix.rref();nbase=len(basis);piv=[]
        for row in range(R.nrows()):
            left=next((j for j in range(nbase) if R[row,j]),None)
            if left is None:break
            assert R[row,left]==1
            piv.append(left)
        rank=len(piv);consistent=[];not_spanned=[]
        for k,target in enumerate(quartic_indices):
            if any(R[row,nbase+k] for row in range(rank,R.nrows())):
                not_spanned.append(target);continue
            multipliers={i:C.constant(0) for i in cubic_indices}
            for row,j in enumerate(piv):
                i,h=descriptions[j]
                multipliers[i]+=R[row,nbase+k]*h
            assert sum((h*fs[i] for i,h in multipliers.items()),zero)==fs[target]
            memberships[target]=multipliers;consistent.append(target)
        span_report.update(coefficient_rows=len(mons),basis_columns=nbase,basis_rank=rank,
                           target_quartics=quartic_indices,exact_memberships_found=consistent,
                           targets_retained_if_unresolved=not_spanned)
        assert {15,17,18,19}<=set(consistent), 'Known identities must be recovered by affine span'
    # Every removed generator has a literal affine-multiplier expression
    # in the retained cubics, so all original ideals and bounded Macaulay
    # column spans are preserved, wherever the coefficient denominators exist.
    witnesses=[];denominators=set()
    for target,multipliers in sorted(memberships.items()):
        assert target not in cubic_indices and int(fs[target].total_degree())==4
        assert all(not h or int(h.total_degree())<=1 for h in multipliers.values())
        assert sum((h*fs[i] for i,h in multipliers.items()),zero)==fs[target]
        for h in multipliers.values():
            denominators.update(int(c.denominator) for c in h.to_dict().values())
        witnesses.append(dict(deleted_original_index=target,deleted_degree=4,
                              retained_cubic_multipliers={str(i):str(h) for i,h in multipliers.items()},
                              multiplier_degrees={str(i):int(h.total_degree()) if h else -1
                                                  for i,h in multipliers.items()},
                              exact_Q_identity_verified=True))
    for f in fs:
        denominators.update(int(c.denominator) for c in f.to_dict().values())
    prime_checks={str(p):all(d%p for d in denominators) for p in [32003,32009]}
    assert all(prime_checks.values()), 'Do not transfer deletion to a bad denominator prime'
    keep=[i for i in range(len(fs)) if i not in memberships]
    assert all(i in keep for i in cubic_indices)
    output_text=[str(fs[i]) for i in keep]
    certificate=dict(source=str(source),source_equation_sha256=source_hash,
        coefficient_field='Q',input_equations=len(fs),output_equations=len(keep),
        explicit_four_identities_verified=explicit_four_verified,
        retained_original_indices=keep,deleted_original_indices=sorted(memberships),
        memberships=witnesses,affine_span_solve=span_report,
        retained_cubic_indices=cubic_indices,all_membership_target_degrees_four=True,
        all_multiplier_degrees_at_most_one=True,
        source_and_witness_denominators_valid_at_primes=prime_checks,
        reduced_equation_sha256=hashlib.sha256(json.dumps(output_text).encode()).hexdigest(),
        no_new_guards=True,no_polynomial_division=True,all_original_nonredundant_rows_retained=True,
        ideal_equality_over_Q=True,
        exact_Macaulay_column_span_equality_for_D_at_least_4=True,
        scope='Same fixed secondjet (1,0,1,1,1) and additional W=-2 thirdjet fiber; no exclusion result by itself')
    result={k:v for k,v in data.items() if k not in ['equations','equation_files','long_equations']}
    result['equations']=output_text
    result['generator_redundancy']=certificate
    stem=Path('swarm/X29/runs')/args.tag
    write_model(result,stem)
    Path(str(stem)+'.certificate.json').write_text(json.dumps(certificate,indent=2))
    print(json.dumps(dict(model=str(stem)+'.json',input_equations=len(fs),output_equations=len(keep),
                          deleted_original_indices=sorted(memberships),
                          affine_span_solve=span_report,ideal_equality_over_Q=True,
                          same_bounded_Macaulay_span=True,denominator_prime_checks=prime_checks),indent=2))


if __name__=='__main__':main()
