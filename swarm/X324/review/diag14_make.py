"""Write the diagnostic variants of the lane's generated FifthStage14.lean used by diag14.sh.
usage: python3 swarm/X324/review/diag14_make.py   (after replay_shadow2.sh has generated the scratch files)
Variants (module names Diag14*):
  cut506   all four kernel checks `sorry`, truncated before advance4 (#exit)
  advT, advJT, advHF   all checks `sorry`, advance4 cut after its first step (ht), after `have jt`,
                       and just before `have hW` (so including `have hF := ctx.of_T ...`), rest `sorry`
  kE4, kG4, kJ4, kC4   only that kernel check kept, truncated before advance4 (#exit)
"""
import re
from pathlib import Path

T = Path('/tmp/claude-1000/s/540343430912/scratchpad/tree/swarm/X324')
D = T / 'diag'
D.mkdir(exist_ok=True)
src = (T / 'scratch' / 'FifthStage14.lean').read_text()
NAMES = ['E4', 'G4', 'J4', 'C4']


def keep(only):
    s = src
    for n in NAMES:
        if n != only:
            s, k = re.subn(rf'(theorem checked{n} : .*?:= by) decide \+kernel', r'\1 sorry', s)
            assert k == 1, n
    return s


def before_advance(s):
    head = s.split('theorem advance4', 1)[0]
    return head + '#exit\n'


none = keep(None)
(D / 'Diag14cut506.lean').write_text(before_advance(none))
for n in NAMES:
    (D / f'Diag14k{n}.lean').write_text(before_advance(keep(n)))
head, tail = none.split('theorem advance4', 1)
lines = ('theorem advance4' + tail).split('\n')
end = '\n\nend\n\nend QS.Fifth.Arithmetic.Speed1\n'
i = next(n for n, l in enumerate(lines) if l.startswith('  have jt := '))
j = next(n for n, l in enumerate(lines) if l.startswith('    have hW := '))
(D / 'Diag14advT.lean').write_text(head + '\n'.join(lines[:i]) + '\n  sorry' + end)
(D / 'Diag14advJT.lean').write_text(head + '\n'.join(lines[:i + 1]) + '\n  sorry' + end)
(D / 'Diag14advHF.lean').write_text(head + '\n'.join(lines[:j]) + '\n    sorry\n  sorry' + end)
print('variants written to', D)
