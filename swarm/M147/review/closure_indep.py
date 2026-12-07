"""Referee of M147: independent closure over the graph's TOML front matter (assumes + every evidence depends_on;
checked_by excluded). Run from repo root: SW_MEM_GB=1 swarm/sw run M147 swarm/M147/review/closure_indep.py"""
import tomllib
from pathlib import Path
G = Path('knowledge/graph')
def deps(i):
    d = tomllib.loads((G / f'{i}.md').read_text().split('+++')[1])
    out = {x.split('|')[0] for x in d.get('assumes', [])}
    for ev in d.get('evidence', []):
        out |= {x.split('|')[0] for x in ev.get('depends_on', [])}
    return out
def closure(roots):
    seen, stack = set(), list(roots)
    while stack:
        i = stack.pop()
        if i in seen: continue
        seen.add(i); stack.extend(deps(i) - seen)
    return seen
old = closure(['aaa52484']) - {'aaa52484'}
new = closure(['a282cf5c', 'c398917b', '8af2d63b', '64f35a61', 'c0286807', 'bd5c8b3e'])
print('old', len(old), 'new', len(new))
print('old - new', sorted(old - new)); print('new - old', sorted(new - old))
for x in ['d5aef20e', '7f4c1a9f', '90f798f4', '9307579c', '4e61c220']:
    print(x, x in new, x in old)
# which nodes of the new closure use d5aef20e directly
print('direct users of d5aef20e in new closure:', sorted(i for i in new if 'd5aef20e' in deps(i)))
print('direct users of 7f4c1a9f in new closure:', sorted(i for i in new if '7f4c1a9f' in deps(i)))
for i in sorted(new):
    d = tomllib.loads((G / f'{i}.md').read_text().split('+++')[1])
    print(i, d['status'], '|', d['title'][:90])
