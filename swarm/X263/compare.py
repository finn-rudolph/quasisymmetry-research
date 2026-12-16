"""Compare the release calculations with the approved lane inputs at 27814b6.

swarm/sw run X263 swarm/X263/compare.py, at the checkout root. Historical
readers are only used here. Production generation uses no historical files.
"""
from collections import Counter
from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[2]
base = '27814b6'
lp = root / 'lean-pressure'
sys.path.insert(0, str(lp / 'gen'))
import rank_mixed_rows as disk
import rank_mixed_disk as solve


def old(path):
    return subprocess.check_output(['git', 'show', base + ':' + path], cwd=root).decode()


def before(mod):
    return old('lean-pressure/QS/Proofs/' + mod + '.lean')


def after(mod):
    return (lp / 'QS/Data' / (mod + '.lean')).read_text()


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


original = old('lean-pressure/QS/Data/RankMixedRowData.lean')
assert digest(original) == 'd2474e6e43beb663868bf3c48b25e87af18f482a8128de5e9ce20a21d21e1bf3'
olddefs = dict(re.findall(r'^def (\w+) [^\n]*:=\n(.*?)\n\n', original, re.M | re.S))

# Compare every monomial, including the precise rational coefficient, profile,
# jet index, signs, multiplicity, and order. Only parentheses for addition change.
for name, poly in disk.reduced().items():
    selected = [name] if name == 'fd2' else [n for n in olddefs if n.startswith(name+'_')]
    terms = [t for n in selected for t in ' '.join(olddefs[n].split()).split(' + ')]
    assert disk.lean_terms(poly) == terms
    assert disk.lean_join(terms) in after('RankMixedRowData')
    print(name, len(terms), 'identical terms',
          {v: poly.degrees()[disk.sidx[v]] for v in ('w', 'iw', 'm', 'f')},
          'max x,y orders', *(max(i for i in range(disk.N+1)
              if poly.degrees()[disk.sidx[v+str(i)]] > 0) for v in 'xy'))

# Replay X190's *original* flint derivation from M245's printed atoms on
# the unmodified M232 rows, separately from the free-jet generator.
for line in old('swarm/X190/generated.sha256').splitlines():
    sha, path = line.split()
    assert digest(before(path[:-5])) == sha
with tempfile.TemporaryDirectory() as tmp:
    for path in ['swarm/X190/four.py', 'swarm/M245/scripts/stageA.json',
                 'swarm/M245/scripts/stage4.json', 'swarm/M245/scripts/gen_ring3.py',
                 'lean-pressure/QS/Data/RankMixedRowData.lean']:
        dest = Path(tmp) / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(old(path))
    sys.path.insert(0, str(Path(tmp) / 'swarm/X190'))
    import four

vals = solve.values()
disk.DER = disk.setup()
fd = disk.to_state(disk.pivots()[1])
subs = {name: disk.sg[name] for name in disk.SNAMES}
subs['f2_1'] = fd
# X190 imposes Df₂ before the cubic solves. Check D²f₂ too.
disk.DER = disk.setup()
table = {}
disk.pivots(substitutions=table)
for i in range(1, 4):
    subs[f'f2_{i}'] = disk.to_state(table[f'f2_{i}'])
assert subs['f2_1'] == fd
repl = {'m': -four.base['s'], 'iw': four.base['v'], 'f3_0': four.base['g']}
gens = [repl[n] if n in repl else four.base.get(n, four.zero) for n in disk.SNAMES]
checked = []
for k, p in vals.items():
    if k.startswith('eR'):
        continue
    prescribed = p.compose(*(subs[n] for n in disk.SNAMES))
    for n, d in zip(disk.SNAMES, prescribed.degrees()):
        assert d <= 0 or n in repl or n in four.base, (k, n)
    got = prescribed.compose(*gens, ctx=four.ctx)
    assert divmod(got - four.val[k], four.unit)[1] == 0, k
    checked.append(k)
print('X190 open-set solves modulo w*iw=1:', *checked)

# Independently carry the two free cubic curls in M245's printed atoms.
# No relation among the four jets of f₂ is imposed, including for e = 0.
F = disk.sg
ns = dict(F, v=F['iw'], f=F['f'], s=-F['m'], h=F['w']**0,
          j=0*F['w'], d3=0*F['w'], t=F['y0']+F['I'],
          Ds=-1-2*F['y0']*F['iw'], Df=F['f2_1'])
rates = {r+str(i): F[r+str(i+1)] for r in 'xy' for i in range(6)}
rates.update(w=2*F['w']*F['x0'], iw=-2*F['iw']*F['x0'], m=-ns['Ds'],
             f=F['f2_1'], f2_1=F['f2_2'], f2_2=F['f2_3'])
unit = F['w']*F['iw']-1
for k, st in four.raw.items():
    if k.startswith(('W2', 'N2', 'L2', 'W3', 'N3', 'L3')):
        raw = four.expr(st, ns)
        assert divmod(raw-vals[k], unit)[1] == 0, k
        ns[k] = divmod(raw, unit)[1]
        ns['D'+k] = sum((ns[k].derivative(n)*r for n, r in rates.items()), 0*F['w'])
stage = {**four.A, **json.loads(old('swarm/M245/scripts/stage31.json'))}


def curl(k):
    return four.expr(four.parse(stage[k]), ns)


assert divmod(2*curl('E₂B₃_21') - 2*curl('E₁B₃_12') - vals['eR31'], unit)[1] == 0
assert divmod(curl('E₂B₃_12') - 3*curl('E₁B₃_03') - vals['eR32'], unit)[1] == 0
print('Free R31 and R32 agree with M245 before derivative prescriptions')


def strip(s):
    return ' '.join(s.split())


def block(mod, start, stop='\nend\n'):
    s = before('MixedArc'+mod)
    return strip(s[s.index(start):s.index(stop, s.index(start))])


for j in range(3):
    key = f'Branch{j}'
    new = strip(after('MixedArcObstruction'+str(j)))
    for suffix, start in [('Trial', 'def U0'), ('Matrix', 'open Polynomial'),
                          ('Row', 'theorem row_eq'), ('Turn', 'theorem turn_eq'),
                          ('Torque', 'theorem torque_eq')]:
        assert block(key+suffix, start) in new, (key, suffix)
    print(key, 'trial, three residuals, determinant and two differentiated constraints unchanged')
for k in ('row', 'turn', 'torque', 'rho'):
    segment = block('Jet'+k.title(), 'def '+k+'0', '\n  rw [← h.row]' if k == 'row' else '\nend Point')
    assert segment in strip(after('MixedArcAngularJets')), k
print('Taylor coefficients through degree three and deviations unchanged')
assert block('Face', 'private theorem regRL') in strip(after('MixedArcFace'))
print('Face pseudo-division and exceptional factors unchanged')
for mod, name, start, stop in [('PullNormal', 'Pullback', 'def normF', '\nend\n'),
                               ('Polynomial', 'Compatibility', 'def poly', '\nvariable {I w'),
                               ('Chart', 'Compatibility', 'def scaled', '\n-- Collection')]:
    assert block(mod, start, stop) in strip(after('MixedArc' + name)), mod
print('Pulled, differentiated and homogenized rows unchanged')


def targets(text):
    return [re.sub(r'\s+|\(0\)', lambda m: '0' if m[0] == '(0)' else '', t)
            for t in re.findall(r'^theorem (.*?)(?= := by)', text, re.S | re.M)]


cases = {
    'CurveRows': ('RegularRows', 'SlowRows'),
    'Orders': ('HalfRow', 'LastFd2', 'LastR31', 'LastR42', 'NarrowFd2', 'NarrowR31', 'RiseRow'),
    'Weights': ('WeightFd2', 'WeightR31', 'WeightR42', 'WeightR43'),
}
inputs = (lp / 'QS/Proofs/MixedArcPoleInputs.lean').read_text()
assert inputs.count('structure ') == 6
for key, modules in cases.items():
    expected = Counter()
    for mod in modules:
        source = before('MixedArc' + mod)
        expected.update(targets(source))
        for st in re.findall(r'^structure .*?(?=\n\n)', source, re.S | re.M):
            assert strip(st) in strip(inputs), mod
    actual = Counter(targets(after('MixedArc' + key)))
    assert expected == actual, (key, expected - actual, actual - expected)
    print(key, sum(actual.values()), 'conclusions unchanged')
