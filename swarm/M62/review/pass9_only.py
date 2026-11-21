"""Referee of M62: M50's elim_line.py (unchanged, imported) with ORDER10 moved to the free variables, i.e. pass 9 only;
prints the stage-<=9 rows after pass 9 and their variables (M62 REVIEW, verdict 6: pass 10 touches no stage-9 row).

usage: pass9_only.py <e50 dump .sing> <out prefix>
"""
import sys, os, re, subprocess
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M50'))
import elim_line as EL      # noqa: E402
EL.REST = EL.ORDER10 + EL.REST
EL.ORDER10 = []
dump, out = sys.argv[1], sys.argv[2]
open(out + '.sing', 'w').write(EL.script(os.path.abspath(dump), 'sym', None, os.path.abspath(out) + '.core'))
for f in (out + '.core', out + '.core.log'):
    if os.path.exists(f):
        os.remove(f)
subprocess.run(['Singular', '-q', '--no-warn', out + '.sing'], stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
               timeout=3000)
rows = [l.split(' ', 2) for l in open(out + '.core').read().splitlines()]
for st in ('9', '10'):
    sel = [p for t, s, p in rows if s == st]
    v = set()
    for p in sel:
        v |= set(re.findall(r'[A-Za-z_][A-Za-z_0-9]*', p))
    print('stage %s rows after pass 9: %d, with s5v: %d%s' % (st, len(sel), sum('s5v' in p for p in sel),
                                                              '; variables %s' % sorted(v) if st == '9' else ''))
log = open(out + '.core.log').read().splitlines()
print([l for l in log if l.startswith('REMAINING')][0])
