# Last updated 2026-11-22 20:56 by X41 (Codex), independent assistant
"""Independent strict-text degree audit using the separate monomial parser."""
import hashlib,json,subprocess
from pathlib import Path
from parameter_inputs import parse_terms
HERE=Path(__file__).resolve().parent
source=HERE/'cluster/inputs/regular11_p0.ms'
expected=json.loads((HERE/'runs/weighted_degree_bound.json').read_text())
assert hashlib.sha256(source.read_bytes()).hexdigest()==expected['source_sha256']
lines=source.read_text().splitlines();assert lines[1].strip()=='0'
polynomials=''.join(lines[2:]).split(',');assert len(polynomials)==5
weights={'a2v':3,'a3v':5,'h0':1,'g0':1};degrees=[];witnesses=[]
for text in polynomials[:4]:
    terms=parse_terms(text);assert terms and all(set(mon)<=set(weights) for co,mon in terms)
    values=[sum(weights[n]*e for n,e in mon.items()) for co,mon in terms]
    degree=max(values);degrees.append(degree)
    index=values.index(degree);co,mon=terms[index]
    witnesses.append({'coefficient':str(co),'original_exponents':mon,'covered_exponents':{('u' if n=='a2v' else 'v' if n=='a3v' else n):e*weights[n] for n,e in mon.items()}})
assert degrees==expected['ordinary_degrees_after_cover']==[11,14,16,16]
product=1
for degree in degrees:product*=degree
assert product==39424 and product//15==expected['constructed_length_upper_bound']==2628
stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
out={'updated':stamp+' by X41 (Codex)','passed':True,'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'degrees':degrees,'nonzero_top_monomial_witnesses':witnesses,'cover_rank':15,'product':product,'length_bound':product//15,'scope':'Independent source degree check. The bound additionally uses established finite constructed support, finite-free cover and isolated-intersection Bezout, audited in weighted_degree_bound_audit.md.'}
(HERE/'runs/check_weighted_degree_bound.json').write_text(json.dumps(out,indent=2)+'\n')
print('INDEPENDENT_SOURCE_DEGREES',degrees,'BEZOUT',product,'LENGTH_BOUND',product//15,'PASSED')
