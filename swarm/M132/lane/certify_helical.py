"""M132: exact certificate (Singular, char 0) that msolve's char-0 Groebner basis of the helical system is a Groebner
basis of the input ideal (with the guard rows), both inclusions: qslib.singular.check_basis.
Usage: python certify_helical.py runs/<name>.ms    (the .ms.out next to it is the basis)"""
import sys, re
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
from qslib import singular
ms = HERE / sys.argv[1]
lines = ms.read_text().split('\n')
variables = [v.strip() for v in lines[0].split(',')]
char = int(lines[1])
body = ' '.join(lines[2:])
F = [f.strip() for f in body.split(',') if f.strip()]
out = Path(str(ms) + '.out').read_text()
G = out[out.index('[') + 1:out.rindex(']')]
G = [g.strip() for g in G.split(',') if g.strip()]
print('variables', variables, 'char', char, '|F| =', len(F), '|G| =', len(G))
chk = singular.check_basis(G, F, char=char, variables=variables, order='dp', timeout=1200)
print(chk)
print('holds:', chk.holds)
