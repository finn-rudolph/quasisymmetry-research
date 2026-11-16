"""Explicit finite-field coefficient reduction before msolve input.

Avoids relying on the external parser to reduce arbitrary-size integers.
The emitted coefficients lie in0..p-1. Does not run a solver.
"""
import argparse,hashlib,json,re,time
from pathlib import Path
from flint import fmpq_mpoly,fmpq_mpoly_ctx
ap=argparse.ArgumentParser();ap.add_argument('source');ap.add_argument('--prime',type=int,required=True)
ap.add_argument('--prefix',required=True);a=ap.parse_args();t=time.time()
base=Path(a.prefix);assert base.is_relative_to(Path('swarm/X30'));prime=a.prime
data=Path(a.source).read_text();lines=data.splitlines();names=lines[0].split(',')
assert int(lines[1]) in (0,prime);C=fmpq_mpoly_ctx.get(tuple(names),ordering='lex')
texts=''.join(lines[2:]).strip().rstrip(',').split(',');rows=[];records=[]
for i,txt in enumerate(texts):
    f=fmpq_mpoly(txt,C);original=f.to_dict();expected={}
    for m,c in original.items():
        assert int(c.q)%prime
        v=int(c.p)%prime*pow(int(c.q),-1,prime)%prime
        if v:expected[m]=v
    terms=[]
    for m,v in expected.items():
        pieces=[str(v)]
        for name,power in zip(names,m):
            if power:pieces.append(name+('^'+str(power) if power!=1 else ''))
        terms.append('*'.join(pieces))
    out='+'.join(terms) if terms else '0'
    # Literal independent parser: every output term has positive bounded integer coefficient.
    recovered={}
    if out!='0':
        for term in out.split('+'):
            factors=term.split('*');v=int(factors[0]);assert 0<v<prime
            m=[0]*len(names)
            for fac in factors[1:]:
                name,sep,power=fac.partition('^');m[names.index(name)]+=int(power) if sep else 1
            mm=tuple(m);recovered[mm]=(recovered.get(mm,0)+v)%prime
    assert recovered==expected
    rows.append(out);records.append({'row':i,'input_terms':len(original),'output_terms':len(expected),
         'max_numerator_bits':max((abs(int(c.p)).bit_length() for c in original.values()),default=0),
         'max_denominator_bits':max((int(c.q).bit_length() for c in original.values()),default=0)})
output=','.join(names)+'\n'+str(prime)+'\n'+',\n'.join(rows)+'\n';assert len(output)<1900000
base.with_suffix('.ms').write_text(output)
record={'source':a.source,'source_sha256':hashlib.sha256(data.encode()).hexdigest(),
        'output_sha256':hashlib.sha256(output.encode()).hexdigest(),'prime':prime,'variables':names,'rows':records,
        'verified_literal_roundtrip':True,'seconds':time.time()-t}
base.with_suffix('.json').write_text(json.dumps(record,indent=2));print(record,flush=True)
