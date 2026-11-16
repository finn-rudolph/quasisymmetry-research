"""Exact X35 audit of X30 source/module interfaces, with source hashes.

Run only via swarm/sw run X35. Writes only source_audit/runs/ under X35.
The three copied X30 audit scripts are replayed, then this independent
interface checker closes metadata/zip/guard/source-text gaps explicitly.
"""
import gzip
import hashlib
import json
from pathlib import Path
import runpy
import time
from flint import fmpq_mpoly, fmpq_mpoly_ctx

START = time.time()
HERE = Path('swarm/X35/source_audit')
SOURCE = Path('swarm/X30/runs')
OUT = HERE / 'runs'
assert HERE.is_dir() and OUT.is_dir()
for name in ['audit_generic.py', 'audit_generic_h.py', 'resume_generic_audit.py']:
    print('REPLAY', name, flush=True)
    runpy.run_path(str(HERE / name), run_name='__main__')


def data(name):
    path = SOURCE / name
    return json.loads(gzip.decompress(path.read_bytes()) if name.endswith('.gz') else path.read_bytes())

src = data('generic_h.json.gz')
mod = data('resume_generic_module.json.gz')
assert src['variables'] == ['sat', 'h', 'p', 'w', 'x', 'y']
assert len(src['equations']) == 7
C = fmpq_mpoly_ctx.get(('h','p','w','x','y'), ordering='lex')
h,p,w,x,y = C.gens()
one, zero = C.constant(1), C.constant(0)
original_guards = [x,y,2*y-1-w,2*y-2-w,y-1-w,x*(y-1)*(3*y-2*w)-y]
guards = original_guards + [y-1-3*w]
assert [fmpq_mpoly(s,C) for s in src['guard_factors']] == original_guards
assert [fmpq_mpoly(s,C) for s in mod['guard_factors']] == guards
F = fmpq_mpoly(src['equations'][0],C)
assert F == fmpq_mpoly(mod['F'],C)
assert F.degrees()[0] == 0 and F.degrees()[1] == 3
lc = C.from_dict({(m[0],0)+m[2:]:v for m,v in F.to_dict().items() if m[1] == 3})
assert lc == 48*y**6*(y-1-3*w)*(y-1-w)**2
assert len(mod['reduced_rows']) == len(mod['reductions']) == 5
assert len(mod['matrix']) == len(mod['module_rows']) == 15
assert all(len(row) == 6 for row in mod['matrix'])
assert mod['columns'] == ['h*p^2','h*p','h','p^2','p','1']
assert mod['source'] == 'generic_h.json.gz'
R = [fmpq_mpoly(s,C) for s in mod['reduced_rows']]
for r in R:
    assert r.degrees()[0] <= 1 and r.degrees()[1] <= 2


def multiplier(record):
    assert isinstance(record['power'],int) and record['power'] >= 0
    powers = record['guard_powers']
    assert len(powers) == len(guards)
    assert all(isinstance(k,int) and k >= 0 for k in powers)
    scalar = fmpq_mpoly(record['content'],C)
    assert scalar and scalar.total_degree() == 0
    factor = scalar
    for g,k in zip(guards,powers):
        factor *= g**k
    return factor

for index,(r,record) in enumerate(zip(R,mod['reductions']),start=1):
    assert record['source_row'] == index
    f = fmpq_mpoly(src['equations'][index],C)
    quotient = fmpq_mpoly(record['quotient'],C)
    assert lc**record['power']*f == quotient*F + multiplier(record)*r

source_powers = []
monomials = [h*p*p,h*p,h,p*p,p,one]
for row,record in zip(mod['matrix'],mod['module_rows']):
    source,power = record['source'],record['multiply_p']
    source_powers.append((source,power))
    assert 1 <= source <= 5 and power in (0,1,2)
    entries = [fmpq_mpoly(s,C) for s in row]
    assert all(all(m[0] == m[1] == 0 for m in f.to_dict()) for f in entries)
    reconstructed = sum((f*m for f,m in zip(entries,monomials)),zero)
    assert lc**record['power']*R[source-1]*p**power == fmpq_mpoly(record['quotient'],C)*F + multiplier(record)*reconstructed
assert sorted(source_powers) == sorted((source,power) for source in range(1,6) for power in range(3))

S = fmpq_mpoly_ctx.get(src['variables'],ordering='lex')
sat = S.gens()[0]


def check_ms(name, equations, factors):
    lines = (SOURCE / name).read_text().splitlines()
    assert lines[0] == ','.join(src['variables']) and lines[1] == '0'
    strings = [s.strip() for s in '\n'.join(lines[2:]).split(',')]
    assert len(strings) == 7 and all('(' not in s and ')' not in s for s in strings)
    parsed = [fmpq_mpoly(s,S) for s in strings]
    assert parsed[:-1] == [fmpq_mpoly(str(f),S) for f in equations]
    guard = S.constant(1)
    for g in factors:
        guard *= fmpq_mpoly(str(g),S)
    assert parsed[-1] == sat*guard-1
    return strings

original_strings = check_ms('generic_h.ms',[fmpq_mpoly(s,C) for s in src['equations'][:-1]],original_guards)
assert original_strings == src['equations']
check_ms('resume_generic_reduced.ms',[F]+R,guards)

source_metadata = data('scope_eta_mode2_e2.json')
read_names = [
    'scope_eta_mode2_e2.json', 'normalized_mode2_generic.json',
    'normalized_mode2_generic.ms', 'normalized_mode2_branch_stage4.pkl.gz',
    'generic_h.json.gz', 'generic_h.ms', 'resume_generic_module.json.gz',
    'resume_generic_reduced.ms', 'resume_generic_E0.ms',
    'resume_generic_E0module.json.gz',
]
paths = [SOURCE / name for name in read_names]
paths.append(Path(source_metadata['source']))
paths += [HERE/name for name in ['audit_generic.py','audit_generic_h.py','resume_generic_audit.py','verify_source_module.py']]
hashes = {str(path):{'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'bytes':path.stat().st_size} for path in paths}
report = {
    'verified':True,
    'evidence':'Exact characteristic-zero polynomial identities; no emptiness inference',
    'original_guard':'x*y*(2*y-1-w)*(2*y-2-w)*(y-1-w)*(x*(y-1)*(3*y-2*w)-y)',
    'module_extra_guard':'E=y-1-3*w',
    'module_rows':15,'module_columns':6,'initial_pseudoreductions':5,
    'all_source_powers':source_powers,
    'coefficient_ring':'Q[w,x,y]',
    'kernel_vector':['h*p^2','h*p','h','p^2','p','1'],
    'original_and_reduced_ms_verified':True,
    'hashes':hashes,
    'seconds':time.time()-START,
}
(OUT/'source_module_audit.json').write_text(json.dumps(report,indent=2)+'\n')
print('X35_EXACT_SOURCE_MODULE_AUDIT_PASS',round(report['seconds'],3),flush=True)
for name in ['generic_h.ms','generic_h.json.gz','resume_generic_module.json.gz','resume_generic_reduced.ms']:
    print(name,hashes[str(SOURCE/name)]['sha256'],flush=True)
