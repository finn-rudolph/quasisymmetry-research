"""M46: second engine for symrank.py: Singular computes, over the function field Q(h0, g0, s0), the ranks of
A = [l1 | Jacobian of the B-tops] (19 x 6) and of the Jacobian at the persistent special points (polynomial cone
representatives).  The two B-layers are written as text here (no python-flint in the algebra); Singular does the
derivatives (jacob), the substitution and the rank (matrix.lib, Bareiss).  Also the ranks at p0 (specialised)."""
import sys
from m46lib import load_core, layers, X, PARS
from singrun import run_sing

F = load_core()


def txt(lay):
    ts = []
    for e, cp in lay.items():
        for a, v in cp.items():
            mono = '*'.join('%s^%d' % (n, k) for n, k in zip(PARS + X, tuple(a) + tuple(e)) if k)
            ts.append('(%d)%s' % (v, '*' + mono if mono else ''))
    return '+'.join(ts) if ts else '0'


tops, nxt = [], []
for q in F:
    d, lay = layers(q)
    tops.append(txt(lay[0]))
    nxt.append(txt(lay.get(1, {})))
pts = {
    'z_axis': '0,0,1,0,0',
    'z6': '-2*(24*s0-g0-8*h0)*(48*s0-g0-16*h0), 64*(g0+27*s0-9*h0)*(48*s0-g0-16*h0)^2, 0, 0, (48*s0-g0-16*h0)^2',
    'C1nC5': '-2*s0, 3*s0, 0, 0, 2*s0',
    'Ostar': '-32*g0, 0, g0, 0, 32*g0',
    'z5': '36*h0, 648*h0, 3*h0, 36*h0, -18*h0',
    'C3': '36*s0, 648*s0, 3*s0, 36*s0, -18*s0',
    'C4': '-72*(5*g0-10*h0+8*s0), 5184*(15*g0-30*h0+32*s0), 3*(g0-2*h0), 144*(g0-2*h0), 36*(9*g0-18*h0+16*s0)',
}
scr = 'LIB "matrix.lib";\nring r = 0,(h0,g0,s0,s1v,s2v,nr2,nr3,ni2),dp;\n'
scr += 'ideal T = %s;\n' % ',\n'.join(tops)
scr += 'ideal N = %s;\n' % ',\n'.join(nxt)
scr += 'matrix Jx = jacob(T);\n'            # 19 x 8 (columns 4..8 are the x-derivatives)
scr += '''proc rk(string nm, poly a, poly b, poly c, poly d, poly e)
{
  int i; int j; int bad = 0;
  matrix A[19][6];
  for (i = 1; i <= 19; i++)
  {
    if (subst(T[i], s1v, a, s2v, b, nr2, c, nr3, d, ni2, e) != 0) { bad++; }
    A[i,1] = subst(N[i], s1v, a, s2v, b, nr2, c, nr3, d, ni2, e);
    for (j = 1; j <= 5; j++) { A[i,j+1] = subst(Jx[i,j+3], s1v, a, s2v, b, nr2, c, nr3, d, ni2, e); }
  }
  // generic rank over Q(h0,g0,s0): move to the function field
  def R0 = basering;
  ring rf = (0,h0,g0,s0),(x),dp;
  matrix Af = imap(R0, A);
  matrix Jf[19][5] = submat(Af, 1..19, 2..6);
  int r1 = rank(Af); int r2 = rank(Jf);
  // at p0 = (1,-2,3/2)
  setring R0;
  matrix A0 = subst(A, h0, 1, g0, -2, s0, 3/2);
  ring rq = 0,(x),dp;
  matrix B0 = imap(R0, A0);
  matrix J0[19][5] = submat(B0, 1..19, 2..6);
  print(nm + ": tops not vanishing " + string(bad) + "; generic rank A " + string(r1) + ", J0 " + string(r2) + "; at p0: rank A " + string(rank(B0)) + ", J0 " + string(rank(J0)));
  setring R0;
}
'''
for name, co in pts.items():
    scr += 'rk("%s", %s);\n' % (name, co)
scr += 'quit;\n'
out, why, sec, peak = run_sing(scr, timeout=1200)
print('killed', why, '%.1fs %dMB' % (sec, peak))
print(out[-2500:])
