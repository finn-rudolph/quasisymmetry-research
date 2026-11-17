"""look at the level-2 quantities: g (W = 2 k g b^6), the strain s of u on l, the level-1 condition"""
from pline import *
B = make_base()
L = LineSystem(B, verbose=False)
for n in range(1, 5):
    L.solve(n)
ux, uc, F = L.useries(2)
Fs = L.Fser(3)
beta, bx, psi = L.beta, L.bx, L.psi
G = bx.mul(Fs.trunc(1).dx(), 2) + beta.conj().mul(Fs.dwb(), 2) + beta.mul(Fs.dw(), 2)
kap = CP(B, B.one, -B.a0)
G10k = G.get(1, 0) * kap
print('Re(G10 kappa) =', B.red(G10k.re))
g = B.red(2 * G10k.im * B.Qv)
print('g =', g)
ucx = uc.trunc(0).dx().get(0, 0)
print('u_c on l =', uc.get(0, 0).re, '+ i', uc.get(0, 0).im)
s = B.red(ux.get(1, 0).im - ucx.im * fq(Fraction(1, 2)))
print('s =', s)
print('S(e_x,e_par) = (d_y u_x + d_x u_y)/2 =', B.red(ux.get(1, 0).re + ucx.re * fq(Fraction(1, 2))))
print('psi_20 =', psi.get(2, 0).re, '+ i', psi.get(2, 0).im)
print('b_01 =', bx.get(0, 1).re, '+ i', bx.get(0, 1).im)
E4 = L.cond['E4_re21']
print('E4: terms', len(E4), 'degrees', {n: d for n, d in zip(B.names, E4.degrees()) if d})
print('q4 =', len(L.qn[4]), 'terms')
