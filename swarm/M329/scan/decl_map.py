#!/usr/bin/env python3
"""M329 NL2b §1: every direct use of Curve's level-typed fields `rows`, `active`, `finite`, and every bound-five
lemma family on a curve, with its enclosing declaration and the edit under a level-indexed Curve (NL2b §2).

usage (repository root): swarm/sw run M329 swarm/M329/scan/decl_map.py > swarm/M329/map.tsv
Text only. A use is `<x>.rows`, `<x>.active` or `<x>.finite` with x = u, v.u, w.u, z.u, ... in a module
downstream of QS.Lib.ClockCurveExclusionCurve (the scan of the M329 brief, brief/curve_uses.py).
"""
import os, re, sys

ROOT = 'lean-pressure'
src = {}
for d, _, fs in os.walk(os.path.join(ROOT, 'QS')):
    for f in fs:
        if f.endswith('.lean'):
            p = os.path.join(d, f)
            src[os.path.relpath(p, ROOT)[:-5].replace(os.sep, '.')] = open(p, encoding='utf-8').read().splitlines()
cut = set()
for ln in open('swarm/X313/price.txt'):
    if ln.startswith('by home'):
        break
    mm = re.match(r'^\s*[\d.]+\s+[\d.]+\s+[\d.]+\s+\S\s+(QS\.\S+)', ln)
    if mm:
        cut.add(mm.group(1))
imports = {m: {mm.group(1) for l in s if (mm := re.match(r'^(?:(?:public|meta|private) )*import (QS\.[.\w]+)', l))}
           for m, s in src.items()}
def clos(m, seen=None):
    seen = set() if seen is None else seen
    st = [m]
    while st:
        x = st.pop()
        if x not in seen:
            seen.add(x); st += list(imports.get(x, ()))
    return seen
CURVE = 'QS.Lib.ClockCurveExclusionCurve'
old25 = clos('QS.Proofs.ClockCurveExclusion') | clos('QS.Proofs.CubicFirstExclusion')
down = sorted(m for m in old25 if CURVE in clos(m))
DECL = re.compile(r'^\s*(?:@\[[^\]]*\]\s*)?(?:public |private |protected |noncomputable )*(theorem|lemma|def|abbrev|instance|structure)\s+([^\s:({\[]+)')
USE = re.compile(r'\b(?:u|v\.u|w\.u|z\.u|p\.u|a\.u|f\.u|x\.u)\.(rows|active|finite)\b')

def rule(field, text, mod):
    t = text
    if field == 'rows':
        if re.search(r'rows\.2 5', t):
            return 'L5', 'old route only: needs h6 : u.lvl = 4 (u.rows_six h6).2 5 …'
        if re.search(r'rows\.2 4 \(by decide\) \(by decide\)', t):
            return 'L4', 'rows.2 4 (by decide) u.four_le'
        if re.search(r'rows\.2 \(n\+2\)', t):
            return 'bound', 'hypothesis n+1 ≤ u.lvl (was n+1 ≤ 4); callers pass the active degree'
        if re.search(r'rows\.2 m hm \(by omega\)', t):
            return 'bound', 'hypothesis m ≤ u.lvl + 1 (was m ≤ 5)'
        if re.search(r'rows\.2 m hm hm\'', t):
            return 'bound', "hypothesis hm' : m ≤ u.lvl + 1 (was m ≤ 5); base_four_* pass u.four_le, base_five_* need h6"
        if 'recover_late' in t:
            return 'gen', 'recover_late … u.rows u.two_le u.le_four (was (by decide) le_rfl)'
        if re.search(r'\(by decide : 2 ≤ 4\)|\(by decide\) u\.rows|\(by decide\) v\.u\.rows', t):
            return 'gen', 'pilot_equations … u.two_le u.rows (was (by decide : 2 ≤ 4))'
        if re.search(r'C_eq [0-9]|Q_eq [0-9]|corrected_same|corrected_vars|reduced|jet_model|riccati|D_x|corrected_regular', t):
            return 'gen', 'none (lemma implicit in r)'
        return 'gen', 'none (implicit r)'
    if field == 'active':
        if 'pilot_of_active' in t:
            return 'gen', 'pilot_of_active … u.le_four u.active (was le_rfl)'
        return 'deg', 'obtain gives hj : j ≤ u.lvl; pass hj (k_pole/not_unit) or hj.trans u.le_four (phase laws)'
    if field == 'finite':
        return 'gen', 'none (E and the six state series do not depend on the level)'
    return '?', '?'

print('module\tcut\tline\tdeclaration\tfield\tkind\tedit\tsource')
n = 0
for m in down:
    cur = '?'
    for i, line in enumerate(src[m], 1):
        dm = DECL.match(line)
        if dm:
            cur = dm.group(2)
        for um in USE.finditer(line):
            ctx = ' '.join(src[m][i-1:i+1]).strip()
            kind, edit = rule(um.group(1), ctx, m)
            print(f"{m.split('.',1)[1]}\t{'CUT' if m in cut else ''}\t{i}\t{cur}\t{um.group(1)}\t{kind}\t{edit}\t{line.strip()[:110]}")
            n += 1
# bound-five families and level-five derived objects (not field reads)
EXTRA = [(r'theorem (zero_column|regular_slot|advance|shape_mem|raw_free|baseC_eq|baseQ_eq)\b.*m ≤ 5', 'bound',
          'replace h5 : m ≤ 5 by m ≤ u.lvl + 1 where rows are read; ambient membership keeps m ≤ 5'),
         (r'theorem delta_mem.*n\+1 ≤ 4', 'bound', 'n+1 ≤ u.lvl'),
         (r'theorem (frame_zero|regular_modes)\b', 'deg', 'l ≤ u.lvl (was l ≤ 4)'),
         (r'theorem base_five', 'L5', 'old route only (h6); new route: absent (Bounded split, NL2b §3)'),
         (r'base_five PressurePlace', 'L5', 'old route only: Bounded *_raw lemmas move to BoundedSix (NL2b §3)'),
         (r'checked_five', 'L5', 'old route only: Half/Matched filters stay in Filters (NL2b §3)')]
for m in down:
    cur = '?'
    for i, line in enumerate(src[m], 1):
        dm = DECL.match(line)
        if dm:
            cur = dm.group(2)
        for pat, kind, edit in EXTRA:
            if re.search(pat, line):
                print(f"{m.split('.',1)[1]}\t{'CUT' if m in cut else ''}\t{i}\t{cur}\t(family)\t{kind}\t{edit}\t{line.strip()[:110]}")
                n += 1
print(f'# {n} rows', file=sys.stderr)
