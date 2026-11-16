"""Inspect actual saved msolve input bytes for bounded modular coefficients.

Run only through swarm/sw run X29. No solver or matrix allocation.
This audits stored files, not merely the current exporting code.
"""
import hashlib
import json
from pathlib import Path
import re


def inspect(text,label):
    names,prime,body=text.split('\n',2)
    p=int(prime)
    if not p:
        return dict(input=label,characteristic=0,skipped='rational input; finite-prime parser audit not applicable')
    # Exponent numerals and digits inside variable names are not coefficients.
    tokens=re.findall(r'(?<![A-Za-z0-9_^])\d+(?![A-Za-z0-9_])',body)
    values=list(map(int,tokens))
    assert '/' not in body,(label,'fraction remains in modular solver input')
    assert all(0<=v<p for v in values),(label,max(values,default=0),p)
    # Parse each polynomial independently with FLINT. The saved term order
    # may differ from the header's order because solve_slice reverses
    # variable order without rewriting an already modular source.
    from flint import nmod_mpoly,nmod_mpoly_ctx
    C=nmod_mpoly_ctx.get(names.split(','),p,ordering='degrevlex')
    equations=[v.strip() for v in body.strip().split(',')]
    for i,eq in enumerate(equations):
        f=nmod_mpoly(eq,C)
        assert all(0<=int(c)<p for c in f.to_dict().values())
    return dict(input=label,characteristic=p,bytes=len(text.encode()),
                sha256=hashlib.sha256(text.encode()).hexdigest(),
                equations=len(equations),explicit_coefficient_tokens=len(values),
                maximum_coefficient_literal=max(values,default=0),
                all_coefficient_literals_below_prime=True,no_rational_fraction_tokens=True,
                every_equation_parses_exactly_as_nmod_polynomial=True)


def main():
    records=[]
    for path in sorted(Path('swarm/X29/runs').glob('*_msolve_*.ms')):
        records.append(inspect(path.read_text(),str(path)))
    for manifest in sorted(Path('swarm/X29/cluster/inputs').glob('*.manifest.json')):
        d=json.loads(manifest.read_text())
        text=''.join(Path(p).read_text() for p in d['input_parts'])
        assert hashlib.sha256(text.encode()).hexdigest()==d['expanded_msolve_sha256']
        records.append(inspect(text,str(manifest)))
    result=dict(result='PASS',actual_stored_inputs=records,
                modular_inputs=sum(r['characteristic']!=0 for r in records),
                scope=('Only listed saved solver bytes and prepared input chunks were audited. '
                       'Unpersisted historical memfd inputs cannot be byte-audited by this run.'),
                no_solver_run=True)
    target=Path('swarm/X29/runs/restart_cert_parser_audit.json')
    target.write_text(json.dumps(result,indent=2))
    print(json.dumps(dict(result='PASS',inputs=len(records),modular_inputs=result['modular_inputs'],
                          output=str(target))),flush=True)


if __name__=='__main__':main()
