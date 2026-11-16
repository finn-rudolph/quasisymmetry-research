"""Expand an exact saved X29 model into bounded plain msolve input chunks.

Run only through swarm/sw run X29. No solver, network, or submission.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

sys.path.insert(0,'swarm/X13')
from artifacts import equations,read_json


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('model')
    ap.add_argument('--tag',required=True)
    ap.add_argument('--prime',type=int,default=32003)
    args=ap.parse_args()
    assert re.fullmatch(r'[A-Za-z0-9_-]+',args.tag)
    model=Path(args.model)
    assert model.resolve().is_relative_to(Path('swarm/X29').resolve())
    d=read_json(model)
    char=int(d.get('prime',0))
    assert char in (0,args.prime), 'Cannot change an already modular characteristic.'
    names=d['variables'][::-1]
    assert all(re.fullmatch(r'[A-Za-z][A-Za-z0-9_]*',name) for name in names)
    eqs=equations(d)
    rational_hash=hashlib.sha256(json.dumps(eqs).encode()).hexdigest()
    if args.prime:
        from flint import fmpq_mpoly,fmpq_mpoly_ctx,nmod_mpoly_ctx
        Q=fmpq_mpoly_ctx.get(names,ordering='degrevlex')
        P=nmod_mpoly_ctx.get(names,args.prime,ordering='degrevlex')
        reduced=[]
        for text in eqs:
            terms={}
            for mon,c in fmpq_mpoly(text,Q).to_dict().items():
                terms[mon]=int(c.numerator)*pow(int(c.denominator),-1,args.prime)%args.prime
            reduced.append(str(P.from_dict(terms)))
        eqs=reduced
    source=(','.join(names)+'\n'+str(args.prime)+'\n'+',\n'.join(eqs)+'\n').encode()
    out=Path('swarm/X29/cluster/inputs')
    out.mkdir(exist_ok=True)
    paths=[]
    for i,offset in enumerate(range(0,len(source),1400000)):
        path=out/f'{args.tag}.ms.part{i:04d}.txt'
        path.write_bytes(source[offset:offset+1400000]);paths.append(path)
    listfile=out/f'{args.tag}.parts.list'
    listfile.write_text(''.join(str(p)+'\n' for p in paths))
    (out/f'{args.tag}.sha256').write_text(''.join(digest(p)+'  '+str(p)+'\n' for p in paths+[listfile]))
    sourcefiles=[model]+[Path(p) for p in d.get('equation_files',[])]
    sourcefiles += [Path(p) for pieces in d.get('long_equations',[]) for p in pieces]
    manifest=dict(model=str(model),source_model_files={str(p):digest(p) for p in sourcefiles},
                  original_equation_list_sha256=rational_hash,
                  source_characteristic=char,solver_characteristic=args.prime,
                  explicit_rational_reduction=(char==0 and args.prime!=0),
                  all_modular_coefficients_reduced_explicitly=bool(args.prime),
                  variables=names,equations=len(eqs),bytes=len(source),
                  expanded_msolve_sha256=hashlib.sha256(source).hexdigest(),
                  input_parts=[str(p) for p in paths],
                  physical_low_map=d.get('invariant_chart',{}).get('physical_low_map'),
                  inverse_relations=d.get('invariant_chart',{}).get('inverse_relations'),
                  final_condition_scope=d.get('final_condition_scope'),
                  no_additional_slicing=True,
                  interpretation='The exact input ideal only; finite characteristic is not Q.')
    (out/f'{args.tag}.manifest.json').write_text(json.dumps(manifest,indent=2))
    print(json.dumps(dict(manifest=str(out/f'{args.tag}.manifest.json'),bytes=len(source),
                          parts=len(paths),equations=len(eqs),variables=len(names))),flush=True)


if __name__=='__main__':main()
