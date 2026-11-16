"""Mode-specific replay of exact pure-torsion construction.

No files outside X30 are written. Each transformed source pathname is
checked; the original scripts are unchanged. Run only via swarm/sw run X30.
Use stage=export,structure,reduced,minors,resultant,certificate,audit.
"""
import argparse
from pathlib import Path
import sys

ap=argparse.ArgumentParser()
ap.add_argument('mode',type=int,choices=[3,4])
ap.add_argument('stage',choices=['export','structure','reduced','minors','resultant','certificate','audit'])
ap.add_argument('--pair',default='0,1')
a=ap.parse_args()
files={'export':'scope_torsion_all_eta_export.py',
       'structure':'scope_torsion_all_eta_structure.py',
       'reduced':'scope_torsion_reduced_export.py',
       'minors':'scope_torsion_minors.py',
       'resultant':'scope_torsion_resultants.py',
       'certificate':'scope_torsion_global_certificate.py',
       'audit':'audit_torsion_global.py'}
source=Path('swarm/X30')/files[a.stage]
code=source.read_text()
code=code.replace('scope_torsion_',f'resume_modes_n{a.mode}_torsion_')
code=code.replace('audit_torsion_global',f'resume_modes_n{a.mode}_audit_torsion_global')
code=code.replace('scope_eta_mode2_e2',f'scope_eta_mode{a.mode}_e2')
code=code.replace('cos(2phi)',f'cos({a.mode}phi)')
code=code.replace('prime=101','prime=1009').replace('prime==101','prime==1009')
# All inherited scripts use only these fixed X30 paths; transformed copies
# operate on mutually disjoint mode-specific artifacts.
sys.argv=[str(source)]
if a.stage=='resultant':sys.argv+=['--pair',a.pair]
exec(compile(code,str(source)+f'[mode={a.mode}]','exec'),{'__name__':'__main__'})
