"""Inspect ALL coefficients of saved h0 liftstd CRT prefixes.

Run only through swarm/sw run X29. Reads saved data; invokes no solver,
matrix, or new prime. Reconstruction counts and held-out predictions
are diagnostics only. A literal exact-Q Bezout identity remains required.
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import time

from flint import fmpq_mpoly, fmpq_mpoly_ctx, nmod_mpoly, nmod_mpoly_ctx, fmpz
from modular_bezout import crt_merge, rational_reconstruct, read_chunks
from artifacts import equations, read_json


def height(value):
    return max(abs(int(value.numerator)).bit_length(), int(value.denominator).bit_length())


def prediction(value,residue,prime):
    denominator=int(value.denominator)
    if not denominator%prime:
        return None
    return (int(value.numerator)-denominator*residue)%prime==0


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('manifest',nargs='?',default='swarm/X29/runs/restart_h0_reduced_liftstd.json')
    ap.add_argument('--tag',default='restart_h0_crt_progress')
    args=ap.parse_args()
    assert re.fullmatch(r'restart_[A-Za-z0-9_-]+',args.tag)
    path=Path(args.manifest)
    assert path.resolve().is_relative_to(Path('swarm/X29').resolve())
    started=time.time()
    manifest=json.loads(path.read_text())
    names=manifest['names'];primes=manifest['used_primes']
    assert len(primes)==len(set(primes)) and primes
    assert all(fmpz(p).is_prime() and p<2**31 for p in primes)
    proposed=[1000000021,1000000033,1000000087,1000000093]
    next_prime_checks=[dict(value=p,flint_is_prime=bool(fmpz(p).is_prime()),
                            within_signed_31_bit=p<2**31,already_used=p in primes)
                       for p in proposed]
    assert all(record['flint_is_prime'] and record['within_signed_31_bit']
               for record in next_prime_checks)
    model=read_json(manifest['model'])
    assert model.get('prime',0)==0
    texts=equations(model)
    assert hashlib.sha256(json.dumps(texts).encode()).hexdigest()==manifest['input_sha256']
    Q=fmpq_mpoly_ctx.get(names,ordering='degrevlex')
    input_degrees=[int(fmpq_mpoly(text,Q).total_degree()) for text in texts]
    stem=str(path.with_suffix(''))
    crt=[{} for _ in texts];modulus=1
    previous_candidates={};previous_supports=None;first_supports=None
    prefixes=[];prime_reports=[]
    for prime in primes:
        saved_path=Path(f'{stem}_p{prime}.json')
        saved=json.loads(saved_path.read_text())
        assert saved['verified_modular_identity']
        assert saved['input_sha256']==manifest['input_sha256']
        assert saved['names']==names and len(saved['multipliers'])==len(texts)
        P=nmod_mpoly_ctx.get(names,prime,ordering='degrevlex')
        residues=[{tuple(map(int,m)):int(c) for m,c in
                   nmod_mpoly(read_chunks(files),P).to_dict().items()}
                  for files in saved['multipliers']]
        supports=[set(d) for d in residues]
        if first_supports is None:first_supports=supports
        changes_first=[len(a^b) for a,b in zip(first_supports,supports)]
        changes_previous=([len(a^b) for a,b in zip(previous_supports,supports)]
                          if previous_supports is not None else [0]*len(texts))
        degree_profiles=[]
        for i,dictionary in enumerate(residues):
            degrees=[sum(m) for m in dictionary]
            degree_profiles.append(dict(multiplier=i+1,terms=len(dictionary),
                minimum_degree=min(degrees,default=None),maximum_degree=max(degrees,default=None),
                degree_histogram=dict(sorted(Counter(degrees).items())),
                maximum_product_degree=(max(degrees)+input_degrees[i] if degrees else None)))
        predictions=Counter()
        for (i,mon),candidate in previous_candidates.items():
            if candidate is None:continue
            agreed=prediction(candidate,residues[i].get(mon,0),prime)
            predictions['undefined_denominator' if agreed is None else 'pass' if agreed else 'fail']+=1
        crt,modulus,_=crt_merge(crt,modulus,residues,prime)
        candidates={};reconstructed_by_multiplier=[];height_histogram=Counter()
        for i,dictionary in enumerate(crt):
            good=0
            for mon,residue in dictionary.items():
                candidate=rational_reconstruct(residue,modulus)
                candidates[(i,mon)]=candidate
                if candidate is not None:
                    good+=1;height_histogram[height(candidate)]+=1
            reconstructed_by_multiplier.append(dict(multiplier=i+1,
                union_support_terms=len(dictionary),reconstructed=good,
                not_reconstructed=len(dictionary)-good))
        comparisons=Counter()
        if previous_candidates:
            for key in set(previous_candidates)|set(candidates):
                if key not in previous_candidates:
                    comparisons['new_support_coordinate']+=1;continue
                if key not in candidates:
                    comparisons['vanished_CRT_coordinate']+=1;continue
                old,new=previous_candidates[key],candidates[key]
                if old is None and new is None:comparisons['both_unreconstructable']+=1
                elif old is None:comparisons['newly_reconstructable']+=1
                elif new is None:comparisons['lost_reconstruction']+=1
                elif old==new:comparisons['same_rational_candidate']+=1
                else:comparisons['changed_rational_candidate']+=1
        good=sum(item['reconstructed'] for item in reconstructed_by_multiplier)
        record=dict(prime_just_added=prime,prefix_primes=primes[:len(prefixes)+1],
                    modulus_bits=modulus.bit_length(),all_coefficient_coordinates_scanned=len(candidates),
                    reconstructed=good,not_reconstructed=len(candidates)-good,
                    all_coefficients_reconstructable=(good==len(candidates)),
                    comparisons_with_previous_prefix=dict(comparisons),
                    previous_prefix_candidates_tested_at_new_prime=dict(predictions),
                    reconstructed_max_height_bits=max(height_histogram,default=0),
                    reconstructed_height_bit_histogram=dict(sorted(height_histogram.items())),
                    reconstructed_by_multiplier=reconstructed_by_multiplier)
        prefixes.append(record)
        prime_reports.append(dict(prime=prime,modular_manifest=str(saved_path),
            modular_manifest_sha256=hashlib.sha256(saved_path.read_bytes()).hexdigest(),
            total_multiplier_terms=sum(map(len,residues)),
            support_changes_vs_first=sum(changes_first),
            support_changes_vs_previous=sum(changes_previous),
            per_multiplier_support_changes_vs_first=changes_first,
            per_multiplier_support_changes_vs_previous=changes_previous,
            multiplier_degree_profiles=degree_profiles))
        print(json.dumps({k:v for k,v in record.items() if k not in
                          ['reconstructed_by_multiplier','reconstructed_height_bit_histogram']}),flush=True)
        previous_candidates=candidates;previous_supports=supports
    result=dict(source_manifest=str(path),input_sha256=manifest['input_sha256'],
                source_Q_model=manifest['model'],names=names,input_degrees=input_degrees,
                primes=primes,proposed_next_prime_checks=next_prime_checks,
                prime_profiles=prime_reports,CRT_prefixes=prefixes,
                all_saved_coefficients_scanned=True,no_solver_or_dense_matrix=True,
                no_Q_identity_test_performed=True,seconds=time.time()-started,
                interpretation=(
                    'Diagnostic only. Small-bound rational reconstruction often returns spurious '
                    'fractions, so reconstructable counts alone are not convergence evidence. '
                    'Unchanged candidates and new-prime prediction are more informative, but '
                    'neither replaces exact verification of sum(h_i*f_i)=1 over Q. '
                    'Support stability does not remove nonuniqueness of Bezout representations.'))
    output=Path('swarm/X29/runs')/(args.tag+'.json')
    output.write_text(json.dumps(result,indent=2))
    print('CRT DIAGNOSTIC SAVED',output,'seconds',result['seconds'],flush=True)


if __name__=='__main__':main()
