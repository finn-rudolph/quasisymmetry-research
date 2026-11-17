"""M37 gb3: check on an exported model (runs/<tag>.json) that the kernel coordinates of levels >= 7 occur only
linearly and never multiplied with each other (M36's Lemma 1 in the kernel-coordinate model).  usage: gb3_check_linear.py tag"""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, 'runs', sys.argv[1] + '.json')))
names = D['names']
hi = {n for n in names if n[0] in 'eo' and int(n[1:].split('_')[0]) >= 7}
worst = 0; occ = set()
for st, par, s in D['eqs']:
    for term in s.replace('-', '+-').split('+'):
        if not term:
            continue
        deg = 0
        for fac in term.split('*'):
            if fac.lstrip('-')[0].isdigit():
                continue
            v, k = (fac.split('^') + ['1'])[:2]
            if v in hi:
                deg += int(k); occ.add(v)
        worst = max(worst, deg)
print('%s: %d equations; variables of levels >= 7 that occur: %d of %d; maximal degree of a monomial in them: %d'
      % (sys.argv[1], len(D['eqs']), len(occ), len(hi), worst))
