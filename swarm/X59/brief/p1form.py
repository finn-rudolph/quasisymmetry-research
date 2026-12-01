"""Look for a compact form of P1 (mod J and the I3-equation). Run: swarm/sw run X59 swarm/X59/brief/p1form.py"""
import os, sys, pickle
from fractions import Fraction as Fr
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..', 'M126', 'lane', 'code')))
import dalg
from dalg import P
D = pickle.load(open(os.path.join(HERE, 'p1c.pkl'), 'rb'))
P1, P1c, I3 = P(D['P1']), P(D['P1c']), P(D['I3'])
c = lambda x: P.const(Fr(x)); V = P.var; I = V('I')
u, m, aF, aG, a0 = V('u'), V('m'), V('aF'), V('aG'), V('a0')
J = c(2) * aG * I3 + a0
cf = P1.coeff('a0', 1)
print("coefficient of a0 in P1:", cf)
P1J = P1 - cf * J
print("P1 - (coef a0) J:", P1J.nterms(), "terms (Re", P1J.coeff('I', 0).nterms(), ", Im", P1J.coeff('I', 1).nterms(), ")")
# split by constants
consts = ['aF', 'aG', 'a0', 'dFG', 'dGG', 'eta', 'aFF', 'aFFF']
def split_consts(p):
    out = {}
    for mono, cv in p.d.items():
        key = tuple((v, e) for v, e in mono if v in consts)
        out.setdefault(key, {})
        rest = tuple((v, e) for v, e in mono if v not in consts)
        out[key][rest] = out[key].get(rest, 0) + cv
    return {k: P(v) for k, v in out.items()}
for k, v in sorted(split_consts(P1J).items(), key=lambda kv: str(kv[0])):
    print(" ", k, ":", v.nterms(), "terms", ("" if v.nterms() > 12 else str(v)))
print("\n--- complex form: p_j, q_j = conj p_j; u, m kept real ---")
half = c(Fr(1, 2))
sub = {}
for j in range(0, 7):
    sub[f'L{j + 1}'] = (V(f'p{j}') + V(f'q{j}')) * half
    sub[f'T{j}'] = (V(f'p{j}') - V(f'q{j}')) * half * c(-1) * I
P1Jc = P1J.subs(sub)
print("P1J complex:", P1Jc.nterms())
for k, v in sorted(split_consts(P1Jc).items(), key=lambda kv: str(kv[0])):
    print(" ", k, ":", v.nterms(), "terms", ("" if v.nterms() > 16 else str(v)))
print("\n--- with mu = m + i u, nu = conj mu ---")
sub2 = {'u': (V('mu') - V('nu')) * half * c(-1) * I, 'm': (V('mu') + V('nu')) * half}
P1Jm = P1Jc.subs(sub2)
print("P1J in mu:", P1Jm.nterms())
for k, v in sorted(split_consts(P1Jm).items(), key=lambda kv: str(kv[0])):
    print(" ", k, ":", v.nterms(), "terms", ("" if v.nterms() > 16 else str(v)))
pickle.dump({'P1Jc': P1Jc.d, 'P1Jm': P1Jm.d, 'P1J': P1J.d}, open(os.path.join(HERE, 'p1forms.pkl'), 'wb'))
