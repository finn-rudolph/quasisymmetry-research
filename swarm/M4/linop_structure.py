"""Which of P1's six linearised Ricci equations (order pp, ps, pt, ss, st, tt) contain which derivatives of
v = (dE, dF)?  Classify: per-surface (no psi-psi derivative) vs evolution."""
import pickle
with open('swarm/P1/linop.pkl', 'rb') as fh:
    dat = pickle.load(fh)
lab = ['pp', 'ps', 'pt', 'ss', 'st', 'tt']
for m in range(6):
    js = sorted(jn for (mm, jn) in dat['lin'] if mm == m)
    print(lab[m], ':', ' '.join(js))
