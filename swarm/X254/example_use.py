"""Apply the witness patch in scratch and test its original premise.

Run after ready.py on the X254 tree with the launch cache. The test assumes
the nine new closed checks, as in Ready.lean. It does not import the witness
or change any source file. Run the exact witness on the joint revision.
"""
from hashlib import sha256
from pathlib import Path
import re
import subprocess as sp
import tempfile

root = Path('lean-pressure/scratch')
path = Path('lean-pressure/QS/Proofs/QuarticExampleLower.lean')
patch = Path('swarm/X254/QuarticExampleLower.patch')
original = sp.check_output(['git', 'show', '9e8329a:' + str(path)])
assert sha256(original).hexdigest() == 'bce493f0c720bf587c93547e5d32c51f738844a64371be43dc1809e99ba49eec'
with tempfile.TemporaryDirectory(dir=root) as tmp:
    dest = Path(tmp).resolve().relative_to(Path.cwd())
    (dest/path).parent.mkdir(parents=True)
    (dest/path).write_bytes(original)
    args = ['git', 'apply', '--directory=' + str(dest)]
    sp.run(args + ['--check', patch], check=True)
    sp.run(args + [patch], check=True)
    new = (dest/path).read_bytes()
assert sha256(new).hexdigest() == 'fc2954968c44006b79c5cc2a4e5bbe6139e5bd8373102345bf4fa1fd237771ac'


def public_declarations(source):
    given = source.split('structure Given')[1].split('variable {d')[0]
    sigs = re.findall(r'^theorem (.+?) :=(?= by|\n)', source, re.M | re.S)
    assert len(sigs) == 8
    return given, sigs


s = new.decode()
assert public_declarations(s) == public_declarations(original.decode())
print('Patch applied cleanly. Given and all eight public signatures match.')
s = s.replace('public import QS.Proofs.QuarticRigidityFullLower',
              'public import QS.Proofs.QuarticRigidityRecurrence\npublic import QS.Proofs.QuarticRigidityFullRaw')
t = (root/'Ready.lean').read_text()
# Only the nine checks, now variables, came from this namespace.
s = s.replace('open QS.Quartic.Ellipse.Full\n','')
checks = t[t.index('variable (jetQ2'):t.index('variable {d : PressureData}')]
assert checks.count('include ') == 9
s = s.replace('/-- All six full-speed', checks + '/-- All six full-speed')
s += '\n#print axioms QS.QuarticExample.Lower.lower\n'
(root/'ExampleTest.lean').write_text(s)
