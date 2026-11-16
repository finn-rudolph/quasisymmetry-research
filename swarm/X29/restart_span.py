"""Bounded exact row-space discovery and protected affine compaction.

Run only through swarm/sw run X29. No solver or new localization.
RREF rows discover redundant affine pivots; substitutions act on the
ORIGINAL sparse equations. A denser unhelpful row basis is discarded.
"""
import argparse
import hashlib
import json
import re
import sys
import time
from pathlib import Path
from flint import fmpq_mat,nmod_mat,fmpq_mpoly_ctx,nmod_mpoly_ctx,fmpq_mpoly,nmod_mpoly
sys.path.insert(0,'swarm/X13')
from artifacts import equations,read_json
from compact_model import write_model


class MemoryGate(Exception):
    pass


def rowspace(polys,C,prime,column_cap,cell_cap,memory_cap):
    started=time.time()
    dictionaries=[f.to_dict() for f in polys]
    union=set()
    for d in dictionaries:
        union.update(d)
        if len(union)>column_cap:
            raise MemoryGate('monomial union exceeds '+str(column_cap))
    mons=sorted(union,key=lambda m:(sum(m),m),reverse=True)
    rows,cols=len(polys),len(mons)
    cells=rows*(cols+rows)
    terms=sum(map(len,dictionaries))
    # Includes two native matrices, Python construction lists, monomial
    # metadata and dictionaries. A planning bound, not an OS memory proof.
    estimated=(256*1024**2 + cells*(40 if prime else 128)
               + terms*(160+8*C.nvars()) + cols*(96+8*C.nvars()))
    if cells>cell_cap or estimated>memory_cap:
        raise MemoryGate(f'matrix gate: {rows}x{cols}, {cells} cells, estimate {estimated} bytes')
    print(json.dumps(dict(phase='rowspace_allocation',rows=rows,columns=cols,
                          augmented_cells=cells,input_terms=terms,
                          estimated_peak_bytes=estimated)),flush=True)
    augmented=[[d.get(m,0) for m in mons]+[int(i==j) for j in range(rows)]
               for i,d in enumerate(dictionaries)]
    del dictionaries,union
    A=nmod_mat(augmented,prime) if prime else fmpq_mat(augmented)
    del augmented
    R,_=A.rref()
    del A
    T=[[R[i,cols+j] for j in range(rows)] for i in range(rows)]
    matrix=nmod_mat(T,prime) if prime else fmpq_mat(T)
    determinant=matrix.det()
    assert determinant, 'Augmented row transformation must be invertible'
    transformed=[C.from_dict({m:R[i,j] for j,m in enumerate(mons) if R[i,j]})
                 for i in range(rows)]
    del R
    # Independently verify every returned scalar linear combination in the
    # polynomial ring, including zero rows. No sampled evaluation.
    for i,f in enumerate(transformed):
        check=sum((T[i][j]*g for j,g in enumerate(polys) if T[i][j]),C.constant(0))
        assert check==f, ('row identity',i)
    cert=dict(input_rows=rows,columns=cols,input_terms=terms,
              output_rank=sum(bool(f) for f in transformed),
              rref_terms=sum(map(len,transformed)),
              augmented_cells=cells,estimated_peak_bytes=estimated,
              transformation=[[str(v) for v in row] for row in T],
              transformation_determinant=str(determinant),
              all_polynomial_row_identities_verified=True,seconds=time.time()-started)
    return transformed,cert


def affine_candidate(polys,protected):
    best=None
    for i,f in enumerate(polys):
        candidates={};bad=set()
        terms=f.to_dict()
        for mon,coefficient in terms.items():
            support=[j for j,e in enumerate(mon) if e]
            if len(support)==1 and mon[support[0]]==1:
                candidates[support[0]]=coefficient
            else:
                bad.update(support)
        for j,c in candidates.items():
            if j not in bad and j not in protected:
                key=(len(terms),-j)
                if best is None or key<best[0]:best=(key,i,j,c)
    return None if best is None else best[1:]


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('model')
    ap.add_argument('--tag',default='restart_span')
    ap.add_argument('--column-cap',type=int,default=200000)
    ap.add_argument('--cell-cap',type=int,default=20000000)
    ap.add_argument('--memory-mib',type=int,default=1536)
    ap.add_argument('--rounds',type=int,default=12)
    args=ap.parse_args()
    assert re.fullmatch(r'[A-Za-z0-9_-]+',args.tag)
    source=Path(args.model)
    assert source.resolve().is_relative_to(Path('swarm/X29').resolve())
    data=read_json(source)
    names=data['variables'];prime=int(data.get('prime',0))
    C=(nmod_mpoly_ctx.get(names,prime,ordering='degrevlex') if prime
       else fmpq_mpoly_ctx.get(names,ordering='degrevlex'))
    Poly=nmod_mpoly if prime else fmpq_mpoly
    strings=equations(data)
    original=[Poly(text,C) for text in strings]
    current=[f for f in original if f]
    reconstruction=list(C.gens())
    chart=data.get('invariant_chart',{})
    lows=chart.get('independent_low_coordinates',chart.get('low_parameter_names',[]))
    protected_names=set(lows)
    for name in names:
        if name=='rankW' or name=='ia' or name.startswith('iv_'):
            protected_names.add(name)
    # Also protect both sides of every declared monomial inverse pair,
    # regardless of the inverse naming convention.
    for relation in chart.get('inverse_relations',[]):
        protected_names.update(n for n in re.findall(r'[A-Za-z][A-Za-z0-9_]*',relation) if n in names)
    protected={names.index(n) for n in protected_names if n in names}
    rounds=[];pivots=[];stop='round cap'
    for iteration in range(args.rounds):
        if not current:stop='no equations';break
        try:
            transformed,certificate=rowspace(current,C,prime,args.column_cap,args.cell_cap,
                                             args.memory_mib*1024**2)
        except MemoryGate as error:
            stop=str(error);break
        certificate['round']=iteration
        constant_row=next((i for i,f in enumerate(transformed) if f and f.is_constant()),None)
        if constant_row is not None:
            current=[C.constant(1)]
            certificate['action']='verified nonzero constant scalar combination; unit ideal'
            certificate['unit_row']=constant_row
            rounds.append(certificate);stop='exact scalar unit certificate';break
        choice=affine_candidate(transformed,protected)
        if choice is None:
            reduced=[f for f in transformed if f]
            old_cost=(sum(map(len,current)),len(current))
            new_cost=(sum(map(len,reduced)),len(reduced))
            if new_cost<old_cost:
                current=reduced;certificate['action']='replace by cheaper equivalent row basis'
            else:
                certificate['action']='keep original sparse equations; RREF did not help'
            rounds.append(certificate)
            stop='no protected-safe constant-affine pivot'
            break
        i,j,c=choice
        pivot=transformed[i]
        rhs=-(pivot-c*C.gen(j))/c
        assert rhs.degrees()[j]<=0
        sub=list(C.gens());sub[j]=rhs
        # The pivot is an exact scalar combination of current equations.
        # Its graph substitution therefore acts on the sparse originals,
        # not on the potentially much denser complete RREF basis.
        current=[f.compose(*sub) if f.degrees()[j]>0 else f for f in current]
        current=[f for f in current if f]
        reconstruction=[f.compose(*sub) if f.degrees()[j]>0 else f for f in reconstruction]
        record=dict(round=iteration,variable=names[j],coefficient=str(c),
                    pivot_row=i,verified_row_combination=certificate['transformation'][i],
                    pivot_polynomial=str(pivot),rhs=str(rhs),rhs_terms=len(rhs))
        pivots.append(record)
        certificate['action']='apply discovered affine pivot to original sparse equations'
        certificate['selected_pivot_row']=i
        certificate['terms_after_substitution']=sum(map(len,current))
        rounds.append(certificate)
        print(json.dumps(dict(round=iteration,pivot=names[j],rhs_terms=len(rhs),
                              remaining_equations=len(current),remaining_terms=sum(map(len,current)))),flush=True)
    assert all(reconstruction[names.index(n)]==C.gen(names.index(n))
               for n in lows if n in names)
    # Removed coordinates are either explicitly reconstructed by pivots or
    # absent free factors. All low projection coordinates remain present.
    result={k:v for k,v in data.items() if k not in
            ['equations','equation_files','long_equations','compaction','compaction_files']}
    result['equations']=[str(f) for f in current]
    ranktwo=Poly(data.get('ranktwo','0'),C).compose(*reconstruction)
    result['ranktwo']=str(ranktwo)
    active=protected|{j for f in current+[ranktwo] for j,d in enumerate(f.degrees()) if d>0}
    result['variables']=[n for j,n in enumerate(names) if j in active]
    if not result['variables']:
        result['variables']=['span_dummy'];result['equations'].append('span_dummy')
    result['compaction']=dict(kind='exact scalar rowspace and protected constant-affine substitutions',
        source=str(source),source_equations_sha256=hashlib.sha256(json.dumps(strings).encode()).hexdigest(),
        input_equations=len(original),output_equations=len(current),field=prime or 'Q',
        input_terms=sum(map(len,original)),output_terms=sum(map(len,current)),
        original_variables=names,protected_coordinates=sorted(protected_names),
        low_parameters_unchanged=True,no_new_guards=True,
        eliminated_variables=[p['variable'] for p in pivots],pivots=pivots,
        reconstruction={n:str(f) for n,f in zip(names,reconstruction)},rowspace_rounds=rounds,
        omitted_absent_coordinates=[n for j,n in enumerate(names) if j not in active],
        dimension_note='Absent unconstrained coordinates are omitted free factors; pivot-eliminated coordinates are recovered from reconstruction. No full-jet dimension is asserted.',
        stopping_reason=stop,
        interpretation='Equivalent ideal after displayed graph substitutions; coefficient field unchanged; no existence claim')
    stem=Path('swarm/X29/runs')/args.tag
    write_model(result,stem)
    summary=dict(model=str(stem)+'.json',field=prime or 'Q',input_equations=len(original),
                 output_equations=len(current),input_terms=sum(map(len,original)),
                 output_terms=sum(map(len,current)),affine_pivots=len(pivots),stopping_reason=stop)
    Path(str(stem)+'.summary.json').write_text(json.dumps(summary,indent=2))
    print(json.dumps(summary,indent=2))


if __name__=='__main__':main()
