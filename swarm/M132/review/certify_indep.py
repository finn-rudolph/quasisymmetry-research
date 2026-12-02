"""Referee of M132: Singular check (qslib.singular.check_basis, both inclusions, char 0) of msolve's char-0 basis of the
referee's helical system.  Usage: python certify_indep.py runs/hel_indep_0.ms"""
import sys
from pathlib import Path
from qslib import singular
ms = Path(sys.argv[1])
lines = ms.read_text().split('\n')
variables = [v.strip() for v in lines[0].split(',')]
char = int(lines[1])
F = [f.strip() for f in ' '.join(lines[2:]).split(',') if f.strip()]
out = Path(str(ms) + '.out').read_text()
G = [g.strip() for g in out[out.index('[') + 1:out.rindex(']')].split(',') if g.strip()]
print('variables', variables, 'char', char, '|F| =', len(F), '|G| =', len(G))
chk = singular.check_basis(G, F, char=char, variables=variables, order='dp', timeout=1200)
print(chk)
print('holds:', chk.holds)
