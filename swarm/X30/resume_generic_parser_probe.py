"""Tiny empirical test of msolve finite-field large-integer coefficient parsing."""
import json,subprocess,time
from pathlib import Path
p=32003;A=2**100+7;b=A%p;base=Path('swarm/X30/runs');records=[]
for label,coefficient in [('large',A),('reduced',b)]:
    prefix=base/('resume_generic_parser_'+label)
    text='x\n'+str(p)+'\nx-'+str(coefficient)+',\nx-'+str(b)+'\n'
    prefix.with_suffix('.ms').write_text(text);start=time.time()
    cmd=['msolve','-f',str(prefix.with_suffix('.ms')),'-o',str(prefix)+'.answer.txt','-t','6','-g','1']
    with prefix.with_suffix('.txt').open('w') as out:
        rc=subprocess.run(cmd,stdout=out,stderr=subprocess.STDOUT,timeout=10).returncode
    answer=Path(str(prefix)+'.answer.txt').read_text()
    rec={'case':label,'prime':p,'coefficient':str(coefficient),'expected_residue':b,'rc':rc,
         'seconds':time.time()-start,'answer':answer,'unit_reported':'[1]:' in answer}
    records.append(rec);print(rec,flush=True)
assert (A-b)%p==0
out={'same_intended_ideal':True,'intended_ideal':'(x-'+str(b)+') over F_'+str(p),
     'records':records,'discrepancy':records[0]['unit_reported']!=records[1]['unit_reported']}
(base/'resume_generic_parser_probe.json').write_text(json.dumps(out,indent=2));print(out,flush=True)
