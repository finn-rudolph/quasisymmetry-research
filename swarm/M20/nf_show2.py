import sympy as sp, pickle
from nf_ricci import psi, chi, t, p, mu, F
d = pickle.load(open('swarm/M20/runs/nf_ricci.pkl', 'rb'))
Ric = d['Ric']
lab = ['psi', 'chi', 't']
for i in range(3):
    for j in range(i, 3):
        ders = sorted([str(a) for a in Ric[i, j].atoms(sp.Derivative)])
        sec = [a for a in Ric[i, j].atoms(sp.Derivative) if sum(c for _, c in a.variable_count) == 2]
        print(lab[i], lab[j], sorted(str(a).replace('Derivative','D').replace('(psi, chi, t)','').replace('(psi, t)','') for a in sec))
