"""Referee: C3.txt (attach/source_rows) equals Y + Ybar + Z as displayed in statements/N_proof_nodes.md (L2)."""
import sympy as sp
names = 'K0 Kb0 g0 gb0 Q0 Q1 Q2 Qb0 Qb1 Qb2 hF hFF omF omG'.split()
S = {n: sp.Symbol(n) for n in names}
K, Kb, g, gb, Q, Q1, Q2, Qb, Qb1, Qb2, hF, hFF, omF, omG = [S[n] for n in names]
r = sp.Rational
Y = (-2*K**4*Qb**2 - K**3*Kb*Qb1 + (r(17, 2) - 2*omF)*K**3*Qb*gb + (2*omF - r(23, 2))*K**2*Kb*Qb*g
     - omG*hF*K**2*Kb*gb - 2*omG*K**2*Qb*g*gb + 16*K**2*Q*Qb*Qb1 + 16*K**2*Q1*Qb**2 + 2*omG*K*Kb*Qb*g**2
     - 8*K*Q*Qb**2*g + 4*K*Q1*Qb*gb)
Yb = Y.subs({K: Kb, Kb: K, g: gb, gb: g, Q: Qb, Qb: Q, Q1: Qb1, Qb1: Q1}, simultaneous=True)
Z = ((5*hF - hFF)*K**2*Kb**2 + 4*K**2*Kb**2*Q*Qb - 4*hF*K*Kb*Q*Qb + (4 - omF)*K*Kb*g*gb
     + 8*K*Kb*(Q*Qb2 + Q2*Qb) + 16*K*Kb*Q1*Qb1)
C3 = sp.sympify(open('/home/d92/Code/mhd/swarm/M150/attach/source_rows/C3.txt').read().replace('^', '**'), locals=S)
print('C3.txt == Y + Ybar + Z of the statement:', sp.expand(C3 - (Y + Yb + Z)) == 0)
