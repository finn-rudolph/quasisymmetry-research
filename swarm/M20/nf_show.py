import sympy as sp, pickle
from nf_ricci import psi, chi, t, p, mu, F
d = pickle.load(open('swarm/M20/runs/nf_ricci.pkl', 'rb'))
Ric = d['Ric']; ginv = d['ginv']
# replace derivatives by symbols for readability
names = {}
def sym(f, name):
    names[f] = sp.Symbol(name)
    for a in (psi, chi, t):
        if f.has(a):
            names[sp.Derivative(f, a)] = sp.Symbol(name + '_' + str(a)[0])
    for a in (psi, chi, t):
        for b in (psi, chi, t):
            if f.has(a) and f.has(b):
                names[sp.Derivative(f, a, b)] = sp.Symbol(name + '_' + ''.join(sorted([str(a)[0], str(b)[0]])))
                names[sp.Derivative(f, b, a)] = sp.Symbol(name + '_' + ''.join(sorted([str(a)[0], str(b)[0]])))
    for a in (psi, chi, t):
        if f.has(a):
            names[sp.Derivative(f, (a, 2))] = sp.Symbol(name + '_' + str(a)[0]*2)
sym(p, 'p'); sym(mu, 'm'); sym(F, 'F')
def nice(e):
    e = e.doit()
    # replace higher derivatives first
    items = sorted(names.items(), key=lambda kv: -len(kv[0].args) if isinstance(kv[0], sp.Derivative) else 0)
    for k, v in items:
        if isinstance(k, sp.Derivative):
            e = e.subs(k, v)
    for k, v in names.items():
        if not isinstance(k, sp.Derivative):
            e = e.subs(k, v)
    return e
lab = ['psi', 'chi', 't']
for i in range(3):
    for j in range(i, 3):
        num, den = sp.fraction(sp.together(Ric[i, j]))
        num = nice(sp.expand(num)); den = nice(den)
        # second chi-derivatives present?
        syms = sorted([str(s) for s in num.free_symbols])
        print('Ric[%s,%s]: den=%s; chi-2nd derivs: %s' % (lab[i], lab[j], sp.factor(den),
              [s for s in syms if s.count('c') >= 2 and '_' in s and s.split('_')[1].count('c') == 2]))
        print('   symbols:', ' '.join(syms))
