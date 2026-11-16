"""Exact redundant rank-coordinate removal W=c*w, W!=0, w!=0.

Run through swarm/sw run X29. Only W and its inverse are substituted;
all low coordinates and all nonzero original equation pullbacks remain.
"""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import re
import sys
from flint import fmpq,fmpq_mpoly,fmpq_mpoly_ctx,nmod_mpoly,nmod_mpoly_ctx
sys.path.insert(0,'swarm/X13')
from artifacts import equations,read_json
from compact_model import write_model


def compact(data,coefficient='4',parameter='w',parameter_inverse='iv_w',
            rank='rankW',rank_inverse='iv_rankW'):
    prime=int(data.get('prime',0));names=data['variables']
    C=(nmod_mpoly_ctx.get(names,prime,ordering='degrevlex') if prime
       else fmpq_mpoly_ctx.get(names,ordering='degrevlex'))
    Poly=nmod_mpoly if prime else fmpq_mpoly
    q=Fraction(coefficient)
    scalar=(q.numerator*pow(q.denominator,-1,prime)%prime if prime
            else fmpq(q.numerator,q.denominator))
    assert scalar, 'c must be nonzero in the source field'
    W,iW,w,iw=[C.gen(names.index(n)) for n in [rank,rank_inverse,parameter,parameter_inverse]]
    source_strings=equations(data);source=[Poly(text,C) for text in source_strings]
    targets=[W-scalar*w,W*iW-1,w*iw-1]
    def locate(target):
        terms=target.to_dict();mon=next(iter(terms))
        for i,f in enumerate(source):
            if len(f)!=len(target):continue
            dd=f.to_dict()
            if mon not in dd:continue
            factor=(dd[mon]*pow(int(terms[mon]),-1,prime)%prime if prime
                    else dd[mon]/terms[mon])
            if factor and f==factor*target:return i,factor
        raise ValueError('Required exact scalar-multiple source relation not found: '+str(target))
    locations=[locate(target) for target in targets]
    (ir,cr),(iR,cR),(iwrow,cw)=locations
    multipliers={ir:-(iw*iW)/cr,iR:iw/cR,iwrow:-(scalar*iW)/cw}
    consequence=sum((a*source[i] for i,a in multipliers.items()),C.constant(0))
    expected=scalar*iW-iw
    assert consequence==expected
    sub=list(C.gens())
    sub[names.index(rank)]=scalar*w
    sub[names.index(rank_inverse)]=iw/scalar
    assert not targets[0].compose(*sub) and not expected.compose(*sub)
    pulled=[f.compose(*sub) if f.degrees()[names.index(rank)]>0 or
            f.degrees()[names.index(rank_inverse)]>0 else f for f in source]
    survivors=[(i,f) for i,f in enumerate(pulled) if f]
    chart=dict(data.get('invariant_chart',{}))
    lows=chart.get('independent_low_coordinates',chart.get('low_parameter_names',[]))
    assert rank not in lows and rank_inverse not in lows
    assert all(sub[names.index(n)]==C.gen(names.index(n)) for n in lows if n in names)
    assert all(f.degrees()[names.index(rank)]<=0 and f.degrees()[names.index(rank_inverse)]<=0
               for _,f in survivors)
    # The source's other inverse rows persist. Normalize the descriptive
    # metadata too, so no declared output inverse uses an eliminated name.
    original_guards=chart.get('inverse_relations',[])
    guards=[]
    for text in original_guards:
        lhs,rhs=text.split('=',1)
        lhs=Poly(lhs,C).compose(*sub);rhs=Poly(rhs,C).compose(*sub)
        if lhs!=rhs:
            transformed=str(lhs)+'='+str(rhs)
            if transformed not in guards:guards.append(transformed)
    chart['source_inverse_relations_before_rank_compaction']=original_guards
    chart['inverse_relations']=guards
    chart['localized_units']=[n for n in chart.get('localized_units',[]) if n not in [rank,rank_inverse]]
    chart['rank_coordinate_reconstruction']={rank:str(scalar*w),rank_inverse:str(iw/scalar)}
    result={k:v for k,v in data.items() if k not in
            ['equations','equation_files','long_equations','compaction','compaction_files']}
    result['variables']=[n for n in names if n not in [rank,rank_inverse]]
    result['equations']=[str(f) for _,f in survivors]
    result['ranktwo']=str(Poly(data.get('ranktwo','0'),C).compose(*sub))
    result['invariant_chart']=chart
    result['compaction']=dict(kind='two protected constant-affine rank-coordinate substitutions',
        coefficient_requested=str(q),coefficient_in_field=str(scalar),field=prime or 'Q',
        parameter=parameter,parameter_inverse=parameter_inverse,
        eliminated_variables=[rank,rank_inverse],low_parameters=lows,low_parameters_unchanged=True,
        original_equation_sha256=hashlib.sha256(json.dumps(source_strings).encode()).hexdigest(),
        source_relations=[dict(input_equation_index=i,scale=str(c),normalized_relation=str(t))
                          for (i,c),t in zip(locations,targets)],
        redundant_affine_consequence=str(expected),
        consequence_multipliers={str(i):str(a) for i,a in multipliers.items()},
        literal_consequence_identity_verified=True,
        reconstruction={n:str(f) for n,f in zip(names,sub)},
        surviving_original_equation_indices=[i for i,_ in survivors],
        vanishing_original_equation_indices=[i for i,f in enumerate(pulled) if not f],
        all_original_pullbacks_retained_or_identically_zero=True,
        input_equations=len(source),output_equations=len(survivors),
        input_terms=sum(map(len,source)),output_terms=sum(len(f) for _,f in survivors),
        no_new_guards=True,extra_rows_added_only_as_verified_ideal_consequences=True,
        dimension_note='Exactly two graph coordinates removed; no unconstrained coordinate is dropped.',
        interpretation='Isomorphic localized solution schemes; no field or characteristic change; no existence claim')
    return result


def main():
    ap=argparse.ArgumentParser();ap.add_argument('model',nargs='?')
    ap.add_argument('--tag',default='restart_rank_compact')
    ap.add_argument('--coefficient',default='4')
    ap.add_argument('--self-test',action='store_true')
    args=ap.parse_args();assert re.fullmatch(r'[A-Za-z0-9_-]+',args.tag)
    if args.self_test:
        reports=[]
        for prime in [0,32003,32009]:
            data=dict(prime=prime,variables=['s','w','iv_s','iv_w','x','rankW','iv_rankW'],
                equations=['3*rankW-12*w','5*rankW*iv_rankW-5','7*w*iv_w-7',
                           's*iv_s-1','x^2+rankW*iv_rankW+s'],ranktwo='4*w',
                invariant_chart=dict(independent_low_coordinates=['s','w'],
                    inverse_relations=['s*iv_s=1','w*iv_w=1','rankW*iv_rankW=1'],
                    localized_units=['s','w','rankW']))
            result=compact(data)
            assert result['variables']==['s','w','iv_s','iv_w','x']
            assert result['compaction']['literal_consequence_identity_verified']
            assert result['compaction']['low_parameters_unchanged']
            reports.append(dict(prime=prime,result='PASS',output_equations=result['equations'],
                                guards=result['invariant_chart']['inverse_relations']))
        Path('swarm/X29/runs/'+args.tag+'_selftest.json').write_text(json.dumps(reports,indent=2))
        print(json.dumps(reports,indent=2));return
    if not args.model:ap.error('model or --self-test required')
    source=Path(args.model)
    assert source.resolve().is_relative_to(Path('swarm/X29').resolve())
    result=compact(read_json(source),args.coefficient)
    result['compaction']['source']=str(source)
    stem=Path('swarm/X29/runs')/args.tag
    write_model(result,stem)
    print(json.dumps(dict(model=str(stem)+'.json',variables=len(result['variables']),
        equations=result['compaction']['output_equations'],terms=result['compaction']['output_terms'],
        all_original_pullbacks_retained_or_zero=True,literal_ideal_consequence_verified=True),indent=2))


if __name__=='__main__':main()
