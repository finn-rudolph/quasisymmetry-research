"""M287 audit of companion 34's high-mode files (proof.md part 3), mechanical part.

For every lean-pressure/QS/Proofs/ZeroJoinHigh*.lean:
  lines; whether it imports ZeroJoinHighJoin (transitively, through QS.Proofs modules);
  number of lines mentioning each of the names through which zero pairing, the angular leaf at t0
  or strength variation on the join can enter.
Comments and docstrings are not stripped, so a count can only be too large.
Run from the repository root:  swarm/sw run M287 swarm/M287/audit.py
"""
import os, re, glob

ROOT = 'lean-pressure/QS/Proofs'
files = sorted(glob.glob(os.path.join(ROOT, 'ZeroJoinHigh*.lean')))
src = {}
for f in glob.glob(os.path.join(ROOT, '*.lean')):
    src[os.path.basename(f)[:-5]] = open(f, encoding='utf-8').read()

imp = {m: set(re.findall(r'^\s*(?:public\s+)?import\s+QS\.Proofs\.(\w+)', t, flags=re.M)) for m, t in src.items()}


def closure(m, seen=None):
    seen = set() if seen is None else seen
    for d in imp.get(m, ()):
        if d not in seen:
            seen.add(d)
            closure(d, seen)
    return seen


PAT = [
    ('Setting', r'ZeroJoinSetting'),
    ('pairing_zero', r'pairing_zero'),
    ('AngLeaves', r'HasAngularLeaves'),
    ('RegAction', r'IsRegularAngularAction'),
    ('Join', r'\bJoin\b|\bjoin\b'),
    ('pair/ha', r'Join\.pair|\bpair h|\.ha\b|v\.A\b|v\.eta\b|v\.pu\b'),
    ('field/strength', r'\bfield h|\bfield \(|strength \(|\.speed \(|p\.speed\b'),
    ('varying', r'\bvarying\b|\bvaries\b|at_max'),
    ('leaves', r'\.leaves\b|lines_return|\bpath h'),
]

rows = []
for f in files:
    m = os.path.basename(f)[:-5]
    t = src[m]
    lines = t.count('\n') + (0 if t.endswith('\n') else 1)
    dep = 'ZeroJoinHighJoin' in closure(m) or m == 'ZeroJoinHighJoin'
    counts = [sum(1 for ln in t.split('\n') if re.search(p, ln)) for _, p in PAT]
    rows.append((m.replace('ZeroJoinHigh', '') or '(ZeroJoinHigh)', lines, dep, counts))

hdr = ['file', 'lines', 'imports Join'] + [n for n, _ in PAT]
print(' | '.join(hdr))
for name, lines, dep, counts in rows:
    print(' | '.join([name, str(lines), 'yes' if dep else 'no'] + [str(c) if c else '.' for c in counts]))

free = [r for r in rows if not r[2]]
depd = [r for r in rows if r[2]]
print()
print(f'files: {len(rows)}, lines: {sum(r[1] for r in rows)}')
print(f'not importing ZeroJoinHighJoin: {len(free)} files, {sum(r[1] for r in free)} lines')
print(f'importing ZeroJoinHighJoin:     {len(depd)} files, {sum(r[1] for r in depd)} lines')
bad = [(r[0], n) for r in free for (n, _), c in zip(PAT[:5], r[3][:5]) if c]
print('hits of Setting / pairing_zero / AngLeaves / RegAction / Join in the files not importing Join:', bad if bad else 'none')
print('names:', ' '.join(r[0] for r in free))
