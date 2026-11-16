"""Bounded total-degree Macaulay census/rank, no Singular lift.

Run only through swarm/sw run X34. Census is default. --rank-degree D
is a HEAVY serial job and is gated before any dense allocation.
"""
import argparse
from collections import Counter
from functools import lru_cache
import hashlib
import json
from math import comb
from pathlib import Path
import re
import sys
import time
from flint import fmpq_mpoly,fmpq_mpoly_ctx,nmod_mat,fmpz
sys.path.insert(0,'swarm/X13')
sys.path.insert(0,'swarm/X34/cert_tools')
from artifacts import equations,read_json
from modular_bezout import modular_polynomials,write_chunks
from fixed_support_rank import write_metadata


def homogeneous(n,d):
    if n==1:
        yield (d,);return
    for first in range(d+1):
        for tail in homogeneous(n-1,d-first):yield (first,)+tail


@lru_cache(None)
def monomials(n,d):
    if d<0:return ()
    return tuple(m for degree in range(d+1) for m in homogeneous(n,degree))


def census(polys,nvars,D,max_products,max_rows,max_columns):
    rows={(0,)*nvars};columns=[];products=0;details=[]
    for i,f in enumerate(polys):
        if not f:continue
        degree=int(f.total_degree())
        multiplier_degree=D-degree
        count=(comb(nvars+multiplier_degree,nvars) if multiplier_degree>=0 else 0)
        if len(columns)+count>max_columns:
            return dict(complete=False,stop='column cap before monomial enumeration',degree=D),None,None
        support=monomials(nvars,D-degree)
        details.append(dict(polynomial_index=i,total_degree=degree,terms=len(f),
                            multiplier_degree=D-degree,multiplier_monomials=len(support)))
        if len(columns)+len(support)>max_columns:
            return dict(complete=False,stop='column cap',degree=D),None,None
        products+=len(support)*len(f)
        if products>max_products:
            return dict(complete=False,stop='sparse product cap',degree=D),None,None
        fs=[tuple(map(int,mon)) for mon in f.to_dict()]
        for mon in support:
            columns.append((i,mon))
            rows.update(tuple(a+b for a,b in zip(mon,m)) for m in fs)
            if len(rows)>max_rows:
                return dict(complete=False,stop='row cap',degree=D),None,None
    ordered=sorted(rows,key=lambda m:(sum(m),m))
    cells=len(ordered)*(len(columns)+1)
    # Two native word matrices plus room for rank workspace and sparse
    # construction. Matrix entries are assigned directly, no Python dense
    # list of millions of boxed integers is ever materialized.
    estimated=24*cells+192*products+256*1024**2
    report=dict(complete=True,degree=D,rows=len(ordered),columns=len(columns),
                full_degree_monomial_bound=comb(nvars+D,nvars),
                sparse_products=products,augmented_cells=cells,
                one_dense_matrix_bytes=8*cells,estimated_peak_bytes=estimated,
                degree_histogram=dict(Counter(int(f.total_degree()) for f in polys if f)),
                polynomial_details=details)
    return report,ordered,columns


def rank_attempt(polys,names,prime,rows,columns,D,stem,source,input_hash):
    started=time.time();C,reduced=modular_polynomials(polys,names,prime)
    byrow={m:i for i,m in enumerate(rows)}
    A=nmod_mat(len(rows),len(columns)+1,prime)
    coeffs=[f.to_dict() for f in reduced]
    for j,(i,mon) in enumerate(columns):
        for term,coefficient in coeffs[i].items():
            product=tuple(a+int(b) for a,b in zip(mon,term))
            A[byrow[product],j]=coefficient
    rhsrow=byrow[(0,)*len(names)];A[rhsrow,len(columns)]=1
    print(json.dumps(dict(phase='dense_filled',rows=len(rows),columns=len(columns),
                          seconds=time.time()-started)),flush=True)
    R,rank_augmented=A.rref();del A
    pivot_cols=[];cursor=0
    for i in range(rank_augmented):
        while cursor<=len(columns) and not R[i,cursor]:cursor+=1
        assert cursor<=len(columns)
        pivot_cols.append(cursor);cursor+=1
    consistent=len(columns) not in pivot_cols
    rank_A=rank_augmented-(not consistent)
    record=dict(prime=prime,degree=D,source_Q_model=str(source),input_sha256=input_hash,
                names=names,rows=len(rows),column_count=len(columns),row_monomials=rows,
                columns=columns,constant_rhs_row=rhsrow,rank_mod_prime=rank_A,
                augmented_rank_mod_prime=rank_augmented,pivot_column_indices=pivot_cols,
                degree_bounded_identity_exists_mod_prime=consistent,
                verified_characteristic_zero=False,Q_unit_ideal_certified=False)
    if consistent:
        hdicts=[{} for _ in polys]
        for i,j in enumerate(pivot_cols):
            value=int(R[i,len(columns)])
            if value:
                source_index,mon=columns[j]
                hdicts[source_index][mon]=value
        hs=[C.from_dict(d) for d in hdicts]
        total=sum((h*f for h,f in zip(hs,reduced)),C.constant(0))
        assert total.is_one(), 'Recovered degree-bounded modular identity failed exact verification'
        files=[write_chunks(str(stem)+f'_p{prime}_multiplier{i+1}',str(h)) for i,h in enumerate(hs)]
        lifted=dict(prime=prime,input_sha256=input_hash,multipliers=files,
                    verified_modular_identity=True,method='exact degree-bounded Macaulay RREF',
                    degree=D,names=names,source_Q_model=str(source),
                    multiplier_terms=sum(map(len,hs)),seconds=time.time()-started)
        Path(str(stem)+f'_p{prime}.json').write_text(json.dumps(lifted,indent=2))
        manifest=dict(model=str(source),names=names,input_sha256=input_hash,used_primes=[prime],
                      verified_characteristic_zero=False,source='degree-bounded Macaulay RREF',
                      degree=D,notes='Verified modular multiplier support only; no Q identity inferred.')
        Path(str(stem)+'.lift_manifest.json').write_text(json.dumps(manifest,indent=2))
        # The existing support-census helper expects <manifeststem>_pP.json.
        Path(str(stem)+f'.lift_manifest_p{prime}.json').write_text(json.dumps(lifted,indent=2))
        record.update(verified_modular_identity=True,multiplier_terms=sum(map(len,hs)),
                      multiplier_files=files,lift_manifest=str(stem)+'.lift_manifest.json',
                      interpretation='A bounded-degree identity is verified over this finite field only; rational dual recovery is a separate next step.')
    else:
        record.update(verified_modular_identity=False,
            interpretation='No identity on this total-degree support over this prime. Does not prove a nonunit ideal or Q inconsistency; higher degree and characteristic-zero rank may differ.')
    del R
    record['seconds']=time.time()-started
    write_metadata(str(stem)+f'_D{D}_rank',record)
    print(json.dumps({k:v for k,v in record.items() if k not in
          ['row_monomials','columns','pivot_column_indices','multiplier_files']},indent=2),flush=True)
    return record


def main():
    ap=argparse.ArgumentParser();ap.add_argument('model')
    ap.add_argument('--tag',default='restart_h0_macaulay')
    ap.add_argument('--degrees',default='7,8,9')
    ap.add_argument('--rank-degree',type=int)
    ap.add_argument('--prime',type=int,default=32003)
    ap.add_argument('--max-products',type=int,default=3000000)
    ap.add_argument('--max-rows',type=int,default=20000)
    ap.add_argument('--max-columns',type=int,default=20000)
    ap.add_argument('--max-cells',type=int,default=90000000)
    ap.add_argument('--memory-mib',type=int,default=2800)
    args=ap.parse_args();assert re.fullmatch(r'[A-Za-z0-9_-]+',args.tag)
    assert fmpz(args.prime).is_prime()
    source=Path(args.model)
    assert source.resolve().is_relative_to(Path('swarm/X34').resolve())
    data=read_json(source);assert data.get('prime',0)==0
    names=data['variables'];texts=equations(data)
    C=fmpq_mpoly_ctx.get(names,ordering='degrevlex')
    polys=[fmpq_mpoly(text,C) for text in texts]
    h=hashlib.sha256(json.dumps(texts).encode()).hexdigest()
    degrees=sorted(set(int(v) for v in args.degrees.split(',')))
    if args.rank_degree is not None:degrees=sorted(set(degrees+[args.rank_degree]))
    assert all(0<=d<=12 for d in degrees)
    stem=Path('swarm/X34/runs')/args.tag
    records=[];selected=None
    for D in degrees:
        record,rows,columns=census(polys,len(names),D,args.max_products,args.max_rows,args.max_columns)
        if record['complete']:
            record['dense_rank_gate_passes']=(record['augmented_cells']<=args.max_cells and
                                             record['estimated_peak_bytes']<=args.memory_mib*1024**2)
        records.append(record)
        Path(str(stem)+'.census.json').write_text(json.dumps(dict(source=str(source),input_sha256=h,
            coefficient_field='Q',rank_prime=args.prime,censuses=records,
            memory_estimate_is_heuristic=True,runner_4GB_cap_still_required=True),indent=2))
        print(json.dumps({k:v for k,v in record.items() if k!='polynomial_details'}),flush=True)
        if D==args.rank_degree:selected=(record,rows,columns)
    if selected is not None:
        record,rows,columns=selected
        if not record['complete'] or not record['dense_rank_gate_passes']:
            print('Dense rank NOT attempted: explicit gate failed; no mathematical conclusion.',flush=True)
            return
        rank_attempt(polys,names,args.prime,rows,columns,args.rank_degree,stem,source,h)


if __name__=='__main__':main()
