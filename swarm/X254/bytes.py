"""Classify source bytes of every Lean module named QuarticRigidity* in the pressure project."""
from collections import Counter
import re
import subprocess as sp
import sys


def classify(s):
    if s.startswith('HalfSplit'):
        return 'half checkpoint machinery'
    if s.startswith(('Bound','Deep')):
        return 'bounded T'
    if s.startswith(('Zero','Line')):
        return 'zero T'
    if s.startswith(('Jet','Circle','Edges','Eliminate','Flow')):
        return 'fixed jet and elimination'
    if s.startswith(('Half','Full')):
        a, t = s[:4], s[4:]
        if t in ['Pivots','Tests','Raw','Summary','Cert']:
            return a+' raw and exclusion'
        if t in ('Basis','Lower','LowerJets') or re.match(r'Second|Before$|Third|Fourth|Pu|Pv|Long(?!5)|Clip|Jac(?!5)|W[xf]|Entry(fu22|fv31|xu(04|13|31)|xv(13|22|40))$|Free$|Row[023]',t):
            # Four more degree-four entries are used only for the fifth Euler step.
            return a+' through degree four'
        return a+' fifth degree'
    return 'shared and other proofs'


def sizes(rev):
    raw = sp.check_output(['git','ls-tree','-lr',rev,'--','lean-pressure/QS']).decode()
    data = Counter()
    for line in raw.splitlines():
        obj, path=line.split('\t')
        match=re.search(r'/QuarticRigidity(.*)\.lean$', path)
        if not match: continue
        data[classify(match[1])] += int(obj.split()[-1])
    return data


columns=[sizes(r) for r in sys.argv[1:]]
for family in sorted(set().union(*columns)):
    print(f'{family:<28}',*(f'{c[family]:>12,}' for c in columns))
print(f'{"Total":<28}',*(f'{sum(c.values()):>12,}' for c in columns))
