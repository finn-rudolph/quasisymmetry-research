"""Apply the same edits to the transverse generator's Lean comment templates
and to those comments in the archived output. No reflow in these modules,
as the writer itself compares the result byte for byte."""
from inventory import *

def lean_note(t):
    return (t.replace('/-! Companion 13, V. ','/-! ')
             .replace('/-! Companion 13. ','/-! ')
             .replace('the frozen moving-coordinate recurrence','the moving-coordinate recurrence')
             .replace('The V pivot of the frozen recurrence','The V pivot of the moving-coordinate recurrence')
             .replace('in the variables of X157/disk (1).','in the transverse disk variables.')
             .replace('at the conic, from X153/angular.', 'at the conic.')
             .replace('The input remaining from X153 P is','The remaining hypothesis is'))

def clean(p,t):
    t=lean_note(t)
    if p.startswith('transverse/curve/'):
        marker='"""Transverse curve: adapted from X226/'+Path(p).name+'."""\n'
        assert t.startswith(marker)
        t=t[len(marker):]
    t=(t.replace(' corrected V rows, adapted from\nX157/vcheck.py. Normalize',' corrected V rows.\nNormalize')
        .replace(' Adapted from X204/gen.py.', '')
        .replace('X157 disk immersion','Disk immersion')
        .replace('Source: X157/disk.py at 995d776.\n','')
        .replace("X227, companion 13. Group X204's corrected rows",'Group the corrected transverse rows')
        .replace('X204. Expand the triangular','Expand the triangular')
        .replace('takes the frozen equations through','takes the disk equations through')
        .replace('the X153 angular derivatives','the angular derivatives at the conic')
        .replace('at c=z=m=0, in the X153 chart.','at c=z=m=0.'))
    assert not re.search(r'[XM][0-9]{2,}|swarm|lean-pressure|[Ff]rozen|[Cc]ompanion',t),p
    return t

def readme(s):
    i=s.index('## Corrected equations')
    s=("""
# Calculations for the transverse kernel

The [proof guide](../../PROOF.md#transverse-kernel) follows the identities
used in [transverse kernel rigidity](../../statements/TransverseKernelRigidity.md).
Run [transverse.py](../transverse.py) from the repository root with
python-flint and SymPy installed. Keep Python assertions enabled.

~~~sh
python3 gen/transverse.py --check
~~~

To inspect the output separately, use `--out` with an empty directory in
place of `--check`. The driver generates the equations and proof fragments
in a temporary directory, joins them in dependency order and prints a
SHA-256 digest for each file. It reads no Lean file as a mathematical
input. With `--check` it compares the results with the files in [QS](../../QS/).

""" + s[s.index('The long jet'):i]+s[i:]).lstrip()
    s=s.replace(" from X204's `correct.identities`","")
    s=s.replace(' These inputs are from X153.','')
    s=s.replace('The constructions adapt the X204, X226 and X227 writers. Large expressions\nremain', 'Large expressions remain')
    s=s.replace(' There is no file-size threshold.','')
    s=s.replace('A differentiated\n  solve','A differentiated\n  solve')
    s=s.replace('disk coordinates. It supplies no proposed\n  values', 'disk coordinates. It supplies no proposed values')
    return s
def scripts():
    for path in sorted([GEN/'transverse.py',*(GEN/'transverse').rglob('*')]):
        if not path.is_file():continue
        p=str(path.relative_to(GEN))
        t=path.read_text()
        if path.suffix=='.py':t=clean(p,t)
        elif path.name=='README.md':t=readme(t)
        else: assert path.name=='multipliers.json'
        f=ROOT/'gen'/p
        f.parent.mkdir(parents=True,exist_ok=True)
        if not f.exists() or t!=f.read_text():f.write_text(t)

def outputs(data):
    # Use the archived layout, before the general wrapping of proof comments.
    for k,t in catalog().items():
        if k.startswith(('Proofs/Transverse','Data/Transverse')) and t and 'gen/transverse.py' in t[0]:
            data[k]=[lean_note(c) for c in t]

if __name__=='__main__':scripts()
