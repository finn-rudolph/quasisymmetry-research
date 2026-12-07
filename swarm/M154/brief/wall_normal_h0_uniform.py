"""M154 first test, step 5b: is the transverse rank 8 uniform on the two survivor strata (free omG, lGG, mGGG)?
Reads the matrices written by wall_normal_h0.py (rows using only n0..n2, v0..v3, T).  The seven non-T columns: check
they are free of the profiles and have rank 7 over Q(X).  Then the rank drops to 7 iff the T column is orthogonal to
the left kernel of the seven columns; X is transcendental, so every inner product must vanish identically in X.
Prints the ideal of those conditions in the free profiles (Groebner basis; [1] = uniform)."""
from pathlib import Path
import sympy as s
X, omG, lGG, mGGG = s.symbols("X omG lGG mGGG")
for f in sorted(Path('swarm/M154/brief').glob('wall_normal_h0_*_*.txt')):
    rows = [[s.sympify(e) for e in eval(ln.split('|')[1])] for ln in f.read_text().splitlines()]
    M = s.Matrix(rows)
    M7, tc = M[:, :7], M[:, 7]
    pf = M7.free_symbols - {X}
    r7 = M7.rank(simplify=True)
    ker = M7.T.nullspace()
    conds = []
    for kv in ker:
        ip = s.factor(sp_ip := s.together((kv.T*tc)[0]))
        num = s.numer(s.together(ip))
        conds += s.Poly(s.expand(num), X).all_coeffs()
    conds = [c for c in conds if c != 0]
    G = s.groebner(conds, omG, lGG, mGGG, order='lex') if conds else ['(no condition: T column always in the span)']
    print(f.name, ': non-T columns profile-free:', not pf, '; rank of non-T columns over Q(X):', r7,
          '; left-kernel dim', len(ker), '; profile ideal for rank < 8:', list(G), flush=True)
