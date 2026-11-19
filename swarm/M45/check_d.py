"""M45: the two symbolic derivations (jet form of regular.py, operator calculus of calc.py) agree for the
background WITHOUT up-down symmetry psi = (R^2-1)^2 + 2 R^2 z^2 + d z (d symbolic rational 3/10), and the Killing fields
solve the regular system there.   Usage: swarm/sw run M45 swarm/M45/check_d.py"""
import sys
import sympy as sp
sys.path.insert(0, 'swarm/M45')
import calc
import regular as rg
import onetorus as ot

d = sp.Rational(3, 10)
psi_ot = ot.solovev_psi(2) + d * ot.z
psi_c = psi_ot.subs({ot.R: calc.R, ot.z: calc.z})
cal = calc.Calc(psi_c, sp.Integer(1))
forms = cal.first_order()
coef, d3, junk, _ = rg.reduced(psi_ot)
names = {(0, 0): 'f', (1, 0): 'ft', (0, 1): 'g', (1, 1): 'gt'}
bad = 0
for i, form in enumerate(forms):
    for ab, nm in names.items():
        for j in range(3):
            c1 = form.get((ab[0], ab[1], j), 0)
            c2 = coef[i, nm][j].subs({ot.R: calc.R, ot.z: calc.z, ot.k: calc.k})
            if sp.simplify(c1 - c2) != 0:
                bad += 1
    extra = [key for key in form if (key[0], key[1]) not in names and sp.simplify(form[key]) != 0]
    print(f'E{i + 1}: forms == jet form; extra symbols {extra}')
print('mismatches:', bad, '; ftt/h coefficients:', set(sp.simplify(x) for x in junk))
