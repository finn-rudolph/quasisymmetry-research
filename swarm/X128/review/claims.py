"""Spot checks of the displayed formulas of result.md s3 against my faces (faces.json)."""
import json
from pathlib import Path
import sympy as sp
HERE = Path(__file__).resolve().parent
F = json.loads((HERE / 'faces.json').read_text())
m, b, q, X, L, P = sp.symbols('m b q X L P')
loc = dict(m=m, b=b, q=q, X=X, L=L, P=P)
def face(mode, label, row):
    r = next(r for r in F[mode] if r['label'] == label)
    return sp.sympify(r['faces'][row], locals=loc)
ok = []
def claim(name, cond):
    ok.append(bool(cond)); print('%-70s %s' % (name, bool(cond)))
B = face('polar', 'unit pole, bounded spin', 'B')
claim('m=1,q=0: B after L=-2X is 8X^3(9X^2+1)(583X^2-5)', sp.expand(B.subs(L, -2*X) - 8*X**3*(9*X**2+1)*(583*X**2-5)) == 0)
W = face('polar', 'unit pole, wall', 'W'); B = face('polar', 'unit pole, wall', 'B')
claim('m=q=1: W after L=-2X is P X^2 (4P^2 - 64X^2 + 29)', sp.expand(W.subs(L, -2*X) - P*X**2*(4*P**2-64*X**2+29)) == 0)
Bs = sp.expand(sp.expand(B.subs(L, -2*X)) / (-X**3/8))
Bs = sp.expand(Bs.subs(P**4, (16*X**2-sp.Rational(29,4))**2).subs(P**2, 16*X**2-sp.Rational(29,4)))
claim('m=q=1: B/(-X^3/8) at P^2=16X^2-29/4 is -45(57904X^2+3711)/16', sp.expand(Bs + sp.Rational(45,16)*(57904*X**2+3711)) == 0)
claim('  and back substitution gives 14476P^2+119795', sp.expand((16*X**2-sp.Rational(29,4)).subs(X**2, sp.Rational(-3711,57904))*14476 + 119795) == 0)
W = face('iiSpin', 'shallow spin', 'W')
claim('iiSpin: W mod L^2+1 is -P q (q+2)(q+3)/4', sp.expand(sp.rem(sp.Poly(W, L), sp.Poly(L**2+1, L)).as_expr() + P*q*(q+2)*(q+3)/4) == 0)
W = face('iiSpin', 'spin at threshold', 'W')
claim('iiSpin q=-1: W mod L^2+1 is P/2', sp.expand(sp.rem(sp.Poly(W, L), sp.Poly(L**2+1, L)).as_expr() - P/2) == 0)
Fq = face('fast', 'derivative-spin tie', 'F')
# my hull eliminates m = q - b - 2
claim('fast tie: F = -L^2P^2(b+m+2)(3b+2m+2)/64', sp.expand(Fq - (-L**2*P**2*(b+m+2)*(3*b+2*m+2)/64).subs(m, q-b-2)) == 0)
for ch in 'CD':
    W = face(ch, 'small quadrupole', 'W')   # my hull: m = b
    w = sp.factor(sp.expand(W.subs(L, -2*X/b)))
    claim(ch + ' small: W after L=-2X/m is +-2X^3(m+1)(5m^2+16m+8)/m^3',
          sp.simplify(w**2 - (2*X**3*(b+1)*(5*b**2+16*b+8)/b**3)**2) == 0)
    Fl = face(ch, 'large quadrupole', 'F')
    claim(ch + ' large: F after L=-2X/m is P X^3 (m+1)(3m+2q)(q-m-2)/(4m^3)',
          sp.simplify(sp.expand(Fl.subs(L, -2*X/b)) - P*X**3*(b+1)*(3*b+2*q)*(q-b-2)/(4*b**3)) == 0)
S = face('polar', 'small pole, large spin', 'S'); W = face('polar', 'small pole, large spin', 'W')
w = sp.factor(sp.expand(W.subs(L, -2*X/b)))
print('   polar large-spin W after L=-2X/m:', w)
claim('polar large spin: exponent factor 3m^2+m(7q-2)+8q(q-1)', sp.simplify(w / (3*b**2 + b*(7*q-2) + 8*q*(q-1))).free_symbols <= {X, P, b})
F2 = face('polar', 'quadrupole cancellation', 'F')
f2 = sp.factor(sp.expand(F2.subs(L, -2*X/q)))   # my hull: m = b = q
print('   transfer F after L=-2X/m:', f2)
ratio = sp.simplify(f2 / sp.expand((P**2-(2*X+2*X/q)**2)))
print('   ratio F / (P^2-(2X-L)^2):', ratio)
claim('transfer: F = 5X^2/(32m) (P^2-(2X-L)^2) at L=-2X/m', sp.simplify(ratio - 5*X**2/(32*q)) == 0)
print('ALL', all(ok))
