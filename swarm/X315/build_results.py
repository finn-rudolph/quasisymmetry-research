"""Cross-check X315's returned files against the target, reducing logs to build.txt.

Run from the root of the X315 worktree with the checked lean-pressure tree
and cluster_out/ as delivered by ORCH. See result.md.
"""
import contextlib
import csv
from hashlib import sha256
import io
import json
from pathlib import Path
import re
import tempfile

from cluster import check as verify
with contextlib.redirect_stdout(io.StringIO()):
    import audit

rev = '2df7ddd7e6916ed4586db056f5026955ad5a0a98'
here = Path(__file__).parent
out = here / 'cluster_out'
run = out / 'build'
logs = run / 'logs'
proof = 'QS.ParticularAlgebraicity.proof'
mod = 'QS.Proofs.ParticularAlgebraicity'
assert (logs / 'roots').read_text().splitlines() == [proof]
assert (logs / 'modules').read_text().splitlines() == [mod]
# This archive predates the wC follow-up, which only inserts annotations
# in already edited files. The import graph and edited-module set coincide.
for p in audit.git('diff','--name-only',rev,'--','lean-pressure/QS').splitlines():
    assert p.startswith('lean-pressure/QS/Data/TransverseEndForce')
    orig = audit.git('show',rev+':'+p)
    text = Path(p).read_text()
    text = re.sub(r'(f\.wC \(\(-?\d+(?:/\d+)?) : ℝ\)',r'\1)',text)
    text = re.sub(r'\^\((\d+) : ℕ\)',r'^\1',text)
    assert text == orig, p
print('X315 Lean sources', rev)
slurm_logs = []
for job in (33812014, 33815018, 33815017):
    path, = out.glob(f'*_{job}.txt')
    slurm_logs.append(path)
    slurm = path.read_text()
    jobrows = {r[0]:r for line in slurm.splitlines() if line.startswith(str(job))
               for r in [line.split('|')]}
    entry = jobrows[str(job)]
    batch = jobrows[str(job)+'.batch']
    assert entry[3:5] == batch[3:5] == ['COMPLETED', '0:0']
    assert entry[9] == '0' and '\nrc=0 end ' in slurm
    assert batch[13].endswith('K')
    print(job, entry[1], entry[3], 'elapsed', entry[5], 'cores', entry[11],
          'requested', entry[12], 'batch_MaxRSS', batch[13],
          f'({int(batch[13][:-1])/2**20:.3f} GiB)')
assert f'X315 build {rev} passed.' in slurm
print('SHA256, bytes and name of returned inputs (large files excluded from git)')
for p in sorted([*run.glob('*.tsv'), *logs.glob('*.log'), *slurm_logs]):
    print(sha256(p.read_bytes()).hexdigest(), p.stat().st_size, p.relative_to(out))


def compare(label, func, *args):
    with contextlib.redirect_stdout(io.StringIO()) as buf:
        func(*args)
    txt = buf.getvalue()
    assert txt == (logs / f'{label}.txt').read_text(), label
    print(txt, end='')


def trace(phase, graph):
    path = run / f'{phase}.tsv'
    compare(phase, verify.walk, path, phase)
    modules, reached, ax = {}, set(), []
    digest = sha256()
    n = 0
    # Match the entire emitted dependency stream in order, preserving every
    # alternate occurrence and owner. Module indices change with the imports.
    for line in path.open():
        row = line.rstrip('\n').split('\t')
        if row[0] == 'M':
            modules[row[1]] = row[2]
        if row[0] == 'R':
            assert row == ['R','0']
        if row[0] in ('D','S','V'):
            if n == 0:
                assert row[0:2] == ['D','0'] and json.loads(row[3])[0] == proof
            n += 1
            if row[4] == 'ax':
                ax.append(json.loads(row[3])[0])
            row[2] = modules[row[2]]
            reached.add(row[2])
            digest.update(('\t'.join(row)+'\n').encode())
    qs = {json.loads(m)[0] for m in modules.values() if json.loads(m)[1] == 'QS'}
    owners = {json.loads(m)[0] for m in reached}
    assert qs == audit.check.closure(graph,[mod])
    assert not owners & (verify.proofs | verify.conditions)
    assert sorted(ax) == ['Classical.choice','Quot.sound','propext']
    print(phase, n, 'D/S/V records with owner names', digest.hexdigest())
    print('Reached', len(owners & qs), 'QS modules. Reached from the 9 late + 2 early modules: 0.')
    print('Axiom records', *sorted(ax))
    return digest.digest()


assert trace('before',audit.before) == trace('after',audit.after)
print('Normalized D/S/V dependency streams match by SHA256.')
print('Axiom reports (20 alone, then final)')
with tempfile.TemporaryDirectory() as tmp:
    src = Path(tmp)/'X315Early.lean'
    src.write_text(f'module\nimport {mod}\n#print axioms {proof}\n')
    compare('axioms-early',verify.axioms,src,logs/'axioms-early.log')
final = logs/'X315Proofs.lean'
compare('axioms-final', verify.axioms, final, logs/'axioms-final.log')
with open('swarm/M273/companions.tsv') as f:
    cs = list(csv.DictReader((l for l in f if not l.startswith('#')),delimiter='\t'))
companions = {r['num']:r['companion'] for r in cs
              if 'QS.Proofs.'+r['companion'] in audit.touchedall}
for i, name in companions.items():
    assert f'#print axioms QS.{name}.proof\n' in final.read_text()
    print('affected companion', i, name)
print('Stage times from GNU time (each includes imports, dependencies and replays)')
print((logs/'times.txt').read_text(),end='')
coverage, built = set(), {}
for stage in ('early','rows','raw','poles','local','consumers'):
    cmd, = re.findall(rf'^\S+ {stage} lake build (.*)$',slurm,re.M)
    log = (logs/f'{stage}.log').read_text()
    assert 'Build completed successfully' in log
    closure = audit.check.closure(audit.after, cmd.split())
    coverage |= closure
    timings = re.findall(r'\] Built (QS\.\S+) \(([\d.]+)s\)',log)
    for m,t in timings:
        assert m in closure and m not in built,m
        built[m] = (stage, float(t))
    print(stage, 'Built',len(timings), 'covered affected',
          len(coverage & audit.touchedall), 'cumulative')
assert not audit.touchedall - coverage
assert not audit.touched - set(built), audit.touched - set(built)
print('Of',len(audit.touchedall),'possibly affected modules,',
      len(audit.touchedall & set(built)), 'have explicit Built lines,',
      len(audit.touchedall- set(built)), 'others covered by Lake.')
print('Lake per-module seconds, rounded by Lake. All edited modules and other builds >=60 s.')
for m,(stage,t) in sorted(built.items(), key=lambda p:(-p[1][1],p[0])):
    if m in audit.touched or t>=60:
        print(stage, t, 'edited' if m in audit.touched else 'other', m)
