"""Light exact provenance/reduction audit of h=0, W=-2 stage ten.

No model build, Groebner basis, large matrix, or rational exclusion proof.
Run only through swarm/sw run X29 after root releases the compute slot.
"""
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import re
import sys
import time
from flint import fmpq_mpoly,fmpq_mpoly_ctx,nmod_mpoly,nmod_mpoly_ctx
sys.path.insert(0,'swarm/X13')
from artifacts import read_json,equations

OUT=Path('swarm/X29/runs')
PREFIX='restart_cert_h0_Wm2_Q'
started=time.time()
paths={lev:OUT/f'{PREFIX}_L{lev}.json' for lev in range(3,12)}
models={lev:read_json(path) for lev,path in paths.items()}
ten,eleven=models[10],models[11]
physical={'a':'1','h':'0','k':'1','r':'1','t':'1'}
for lev,model in models.items():
    assert model['prime']==0 and model['stage']==lev
    assert model['pars']==['1','0','1','1','1']
    chart=model['invariant_chart'];fiber=model['fixed_rank_fiber']
    assert chart['physical_low_map']==physical and chart['fixed_parameters']==physical
    assert chart['B0']==[0,0,1] and chart['u0']==[0,'1',1]
    assert not chart['independent_low_coordinates'] and not chart['auxiliary_low_coordinates']
    assert chart['inverse_relations']==chart['localized_units']==[]
    assert chart['affine_coordinate_relations']=={}
    assert model['ranktwo']=='-2' and chart['fixed_rank_value']=='-2'
    assert fiber['W']=='-2' and fiber['imposed_after_full_level']==3
    assert fiber['ranktwo_identity_verified'] and fiber['nonzero_rank_guard_automatic']
    assert fiber['no_polynomial_localization'] and fiber['coefficient_ring']=='Q'
    assert model['stats']==eleven['stats'][:lev-2]
    assert chart['pivot_records']==eleven['invariant_chart']['pivot_records'][:len(chart['pivot_records'])]
    assert model['stats'][-1]['compatibility_only']==(lev==11)
assert len(ten['variables'])==7 and len(equations(ten))==22
assert ten['stats'][-1]['terms']==5985
assert len(ten['invariant_chart']['pivot_records'])==28
assert len(eleven['invariant_chart']['pivot_records'])==36
log_records=[json.loads(line) for line in (OUT/f'{PREFIX}_build.txt').read_text().splitlines()
             if line.startswith('{')]
assert log_records==eleven['stats']

# Verify the initial true-fiber equation and its exact scalar solution.
chart=ten['chart_substitution']
assert chart['fixed_rank_value']=='-2'
assert chart['defining_relation_before_elimination']=='-8*k3v0 - 2'
rank_coordinate=Fraction(-1,4)
assert -8*rank_coordinate-2==0
assert -8*rank_coordinate-4==Fraction(-2)
assert chart['initial_fiber_pivots']==ten['invariant_chart']['pivot_records'][:1]
assert chart['all_fiber_pivot_coefficients_constant']

primes=(32003,32009)
pivot_report=[]
for pivot in eleven['invariant_chart']['pivot_records']:
    c=Fraction(pivot['coefficient']);inv=Fraction(pivot['inverse'])
    assert c and c*inv==1
    assert 3<=pivot['level']<=11
    for p in primes:
        assert c.denominator%p and inv.denominator%p and c.numerator%p
        cp=c.numerator*pow(c.denominator,-1,p)%p
        ip=inv.numerator*pow(inv.denominator,-1,p)%p
        assert cp and cp*ip%p==1
    pivot_report.append(dict(level=pivot['level'],variable=pivot['variable'],
                             coefficient=str(c),inverse=str(inv),valid_in_Q_and_both_primes=True))
denominators=set()
for lev,values in eleven['invariant_chart']['symbol_denominators'].items():
    assert 3<=int(lev)<=11
    for value in values:
        d=Fraction(value)
        assert d and d.denominator==1
        assert all(d.numerator%p for p in primes)
        denominators.add(str(d))

source_equations=equations(ten)
names=ten['variables'][::-1]
CQ=fmpq_mpoly_ctx.get(names,ordering='degrevlex')
rational=[fmpq_mpoly(text,CQ) for text in source_equations]
assert sum(map(len,rational))==5985
solver_audits=[]
for p in primes:
    stem=OUT/f'{PREFIX}_L10_msolve_p{p}_slice0_small'
    status=json.loads(Path(str(stem)+'.status.json').read_text())
    input_path=Path(str(stem)+'.ms');answer_path=Path(str(stem)+'.answer.txt')
    raw=input_path.read_bytes();text=raw.decode()
    assert hashlib.sha256(raw).hexdigest()==status['solver_input_sha256']
    assert len(raw)==status['solver_input_bytes']
    assert status['model']==str(paths[10]) and status['returncode']==0
    assert status['model_characteristic']==0 and status['solver_characteristic']==p
    assert status['modular_coefficients_reduced_explicitly']
    command=status['command']
    assert command[command.index('-f')+1]==str(input_path)
    assert command[command.index('-o')+1]==str(answer_path)
    first,second,body=text.split('\n',2)
    assert first.split(',')==names and int(second)==p
    actual_strings=[line.strip() for line in body.strip().split(',')]
    assert len(actual_strings)==len(source_equations)
    CP=nmod_mpoly_ctx.get(names,p,ordering='degrevlex')
    expected=[]
    for source,actual in zip(rational,actual_strings):
        dd={}
        for mon,coefficient in source.to_dict().items():
            numerator,denominator=int(coefficient.numerator),int(coefficient.denominator)
            assert denominator%p
            dd[mon]=numerator*pow(denominator,-1,p)%p
        reduced=CP.from_dict(dd)
        assert nmod_mpoly(actual,CP)==reduced
        expected.append(str(reduced))
    expected_bytes=(','.join(names)+'\n'+str(p)+'\n'+',\n'.join(expected)+'\n').encode()
    assert raw==expected_bytes
    answer=answer_path.read_text()
    assert f'#field characteristic: {p}' in answer
    answer_body='\n'.join(line for line in answer.splitlines() if not line.startswith('#')).strip()
    assert re.fullmatch(r'\[\s*1\s*\]\s*:\s*',answer_body)
    solver_audits.append(dict(prime=p,input=str(input_path),bytes=len(raw),
        input_sha256=hashlib.sha256(raw).hexdigest(),equations=len(expected),
        every_coefficient_explicitly_reduced_from_Q=True,actual_bytes_equal_canonical_reduction=True,
        source_variable_order_preserved_reversed=True,no_extra_slice_or_guard=True,
        solver_returncode=0,answer_unit_basis=True,
        answer_sha256=hashlib.sha256(answer_path.read_bytes()).hexdigest()))

source_files=[Path('swarm/X29/restart_cert_h0.py'),Path('swarm/X29/parametric_model.py'),
              Path('swarm/X29/inv_model.py'),Path('swarm/X13/model.py'),Path('swarm/X12/rational.py')]
report=dict(result='PASS',physical_second_jet=physical,
    additional_third_jet_constraint='W=-2',initial_fiber_coordinate='k3v0=-1/4',
    fixed_rank_constraint_is_not_a_second_jet_condition=True,
    stage=10,L10_is_full_step_in_completed_L11_run=True,
    L10_constant_affine_pivots=28,L11_constant_affine_pivots=36,
    all_36_pivots_nonzero_and_inverse_identities_checked_over_Q_and_both_primes=True,
    pivot_checks=pivot_report,symbol_denominators=sorted(denominators),
    all_symbol_denominators_invertible_at_both_primes=True,
    source_equation_sha256=hashlib.sha256(json.dumps(source_equations).encode()).hexdigest(),
    artifact_hashes={str(path):hashlib.sha256(path.read_bytes()).hexdigest() for path in paths.values()},
    source_code_hashes={str(path):hashlib.sha256(path.read_bytes()).hexdigest() for path in source_files},
    solver_input_audits=solver_audits,
    Q_exclusion_certified=False,
    evidence_scope='Exact source/field-reduction audit and two modular unit outputs; no rational ideal certificate is checked here.',
    limitations='Does not rebuild the full jet or replay all eliminated equations; relies on the proved exporter algorithm and checks its saved pivots/provenance.',
    seconds=time.time()-started)
(OUT/'restart_h0_chain_audit.json').write_text(json.dumps(report,indent=2))
print(json.dumps({key:value for key,value in report.items() if key not in
                ['pivot_checks','symbol_denominators','artifact_hashes','source_code_hashes']},indent=2))
