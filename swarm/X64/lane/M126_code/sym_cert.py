"""
Exact ranks at stellarator-symmetric Killing jets (result.md, Section 7b, fact T4).
A Killing jet is stellarator-symmetric at the base point iff (frame with K real) Q0 is imaginary and omG = lFG = 0.
The involution on tangent vectors is  K <-> Kb,  g <-> -gb,  Q_j <-> (-1)^(j+1) Qb_j,  omG -> -omG,  lFG -> -lFG.
Output: total rank (dim - 10 instead of dim - 9) and the dimensions of the symmetric / antisymmetric parts of the kernel.
Run: python3 code/sym_cert.py            (about 2 minutes)
"""
from fractions import Fraction as Fr
import rigidity_cert as rc
GQ = rc.GQ
free0 = {'hFFF': Fr(1, 3), 'lFF': Fr(-1, 7), 'lFG': Fr(0), 'lGG': Fr(1, 2)}


def run(title, m, tau0, Q0, omG=Fr(0), free=free0, split=True):
    print("==", title, "; jet order", m)
    rc.main(m, tau0=tau0, Q0=Q0, K=GQ(1), cx=dict(Kb=GQ(1), Qb0=Q0.conj(), consts=None, omF=Fr(3, 10), omG=omG,
                                               free=free, symsplit=split))


if __name__ == '__main__':
    for m in (11, 13, 15, 17, 19):
        run("symmetric helical elliptic Killing jet (tau0 = 1, Q0 = i/5)", m, Fr(1), GQ(0, Fr(1, 5)))
    run("symmetric axisymmetric hyperbolic Killing jet (tau0 = 0, Q0 = i/5)", 11, Fr(0), GQ(0, Fr(1, 5)))
    print("\n-- controls: one of the three symmetry conditions violated -> nondegenerate (rank = dim - 9)")
    run("Q0 = (1+2i)/10, omG = lFG = 0", 11, Fr(1), GQ(Fr(1, 10), Fr(1, 5)), split=False)
    run("Q0 = i/5, omG = 0, lFG = 2/5", 11, Fr(1), GQ(0, Fr(1, 5)), free={'hFFF': Fr(1, 3), 'lFF': Fr(-1, 7), 'lFG': Fr(2, 5), 'lGG': Fr(1, 2)}, split=False)
    run("Q0 = i/5, omG = -1/5, lFG = 0", 11, Fr(1), GQ(0, Fr(1, 5)), omG=Fr(-1, 5), split=False)
