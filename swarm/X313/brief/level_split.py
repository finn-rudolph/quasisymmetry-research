"""First test for the X313 brief: how much recorded build time in the definite-branch
consumers (companions 20-30) sits in modules that touch the level-six rows.

Text proxy only. A module counts as "P6" if its Lean source names one of the four
level-six rows (C52, C53, C54, Q5, also as subscripts), the fifth shape, or a quintic
correction. Everything else counts as "P5 or lower". A module imported by a P6 module
is not reclassified. Times are M273's measured elapsed seconds where returned, else the
largest recorded time; a timed-out or failed measurement is a lower bound.

Usage (from the repository root):
  swarm/sw run X313 swarm/X313/brief/level_split.py > swarm/X313/brief/level_split.txt
"""
import csv
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
TSV = os.path.join(ROOT, 'swarm', 'M273', 'modules.tsv')
LEAN = os.path.join(ROOT, 'lean-pressure')

P6 = re.compile(r'Q_?\{?5(?!\d)|C_?\{?5[234](?!\d)|Q\u2085|C\u2085[\u2082\u2083\u2084]|'
                r'[Ff]ive(?=[A-Z_ ])|[Ff]ifth|[Qq]uintic|level six|\bP6\b')


def seconds(d):
    for key in ('elapsed_s', 'rec_max_s'):
        try:
            v = float(d[key])
        except (TypeError, ValueError):
            continue
        if v > 0:
            return v
    return 0.0


def key_of(homes, targets):
    mine = [h for h in homes if any(h.startswith(t) for t in targets)]
    return mine[0] if len(mine) == 1 else 'shared ' + '+'.join(h.split()[0] for h in mine)


def main():
    lines = [l for l in open(TSV) if not l.startswith('#')]
    rows = list(csv.DictReader(lines, delimiter='\t'))
    targets = ['20 ', '21 ', '22 ', '23 ', '24 ', '25 ', '26 ', '27 ', '28 ', '29 ', '30 ']
    by_comp = {}
    tops = []
    missing = 0
    lower = 0
    for d in rows:
        homes = [h.strip() for h in d['home'].split('+') if h.strip()]
        mine = [h for h in homes if any(h.startswith(t) for t in targets)]
        if not mine:
            continue
        path = os.path.join(LEAN, *d['module'].split('.')) + '.lean'
        try:
            # Large generated data files: read the head only (comments and names).
            with open(path, encoding='utf-8', errors='replace') as f:
                text = f.read(200000)
        except OSError:
            missing += 1
            text = ''
        level = 'P6' if (P6.search(text) or P6.search(d['module'])) else 'P5-'
        t = seconds(d)
        tops.append((t, level, key_of(homes, targets), d['module'], d['meas_status']))
        bad = d['meas_status'] in ('timeout', 'error')
        lower += bad
        key = mine[0] if len(mine) == 1 else 'shared ' + '+'.join(h.split()[0] for h in mine)
        e = by_comp.setdefault(key, {'P6': [0.0, 0, 0], 'P5-': [0.0, 0, 0]})
        e[level][0] += t
        e[level][1] += 1
        e[level][2] += bad
    tot = {'P6': 0.0, 'P5-': 0.0}
    print('home companion(s) | P6 s (modules, lower bounds) | P5-or-lower s (modules, lower bounds)')
    for key in sorted(by_comp, key=lambda k: (k.startswith('shared'), k)):
        e = by_comp[key]
        for lv in tot:
            tot[lv] += e[lv][0]
        print(f"{key:40s} | {e['P6'][0]:8.0f} ({e['P6'][1]}, {e['P6'][2]}) | "
              f"{e['P5-'][0]:8.0f} ({e['P5-'][1]}, {e['P5-'][2]})")
    print(f"total | {tot['P6']:.0f} | {tot['P5-']:.0f}")
    print(f"modules whose source was not found: {missing}; timed-out or failed measurements: {lower}")
    # By role in 23: the constant-curvature tables (X85, names with Bound or Constant)
    # against everything else, which is the level-six test on the two conics with its lower jets.
    q23 = [(t, mod) for t, lv, key, mod, st in tops if key == '23 QuarticRigidity']
    cc = sum(t for t, mod in q23 if 'Bound' in mod or 'Constant' in mod)
    print(f"23 by role: total {sum(t for t, _ in q23):.0f} s, constant-curvature tables {cc:.0f} s, "
          f"conic tests and their lower jets {sum(t for t, _ in q23) - cc:.0f} s")
    print()
    print('largest modules of 23, 25, 26 by class (seconds, class, home, module, status)')
    for t, lv, key, mod, st in sorted(tops, reverse=True):
        if key.split()[0] in ('23', '25', '26') and t >= 300:
            print(f'  {t:7.0f} {lv:4s} {key.split()[0]} {mod} {st}')
    print('PASS (proxy table complete)')


if __name__ == '__main__':
    try:
        main()
    except Exception as exc:  # noqa: BLE001
        print('FAIL', repr(exc))
        sys.exit(3)
