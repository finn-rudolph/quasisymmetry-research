"""Generate Lean proofs of the last two polynomial exclusions in X151 Q/R.

Run from the checkout root with
    swarm/sw run X254 lean-pressure/gen/quartic_rigidity.py

The input coefficients are unforced and only use the fifteen P5 pivots.
The formulas are in the original A, omega, I2. Retain both Q4 coefficients
in the full case so no division by I2 is required. A modest Macaulay
matrix suffices for a direct identity in each case. Modular echelon forms
only select a square minor. Check the final equality over the integers,
then write a proof using QS.Cert.checkSum_sound and kernel reduction.
No pivot or pressure-row equation is proved by this generator.
"""
from itertools import product
from math import lcm
from pathlib import Path
from hashlib import sha256

import flint as f
import sympy as sy
from swarm.X151.ellipse_direct import Family


A, W, I = sy.symbols("A W I")
PRIME = 1000000007
QS = Path(__file__).resolve().parents[1] / 'QS'


def inputs(half):
    a = Family(2 if half else 1)
    a.build4()
    a.add(5)
    assert len(a.moves) == 15 and a.sub['c03'] == a.g['c03']
    assert all(a.replace(y, a.sub) == a.eqs.get(k, a.Z) for k, y in a.raw.items())
    h = a.coefficient
    d = 4 if half else 2
    assert not h('C52', 2*d) and not h('C52', 2*d-1, 1)

    def clear(y, scale):
        q = 0
        for e, c in y.to_dict().items():
            assert sum(e[4:]) == e[a.idx['I2']]
            q += (sy.Rational(int(c.p), int(c.q)) * A**(e[2]-e[0]) *
                  W**(e[3]-e[1]) * I**e[a.idx['I2']])
        p = sy.Poly(sy.cancel(q * scale), A, W, I, domain=sy.ZZ)
        return {e: int(z) for e, z in p.terms()}

    if half:
        return dict(
            Q3=clear(h('Q3', 0), 1/W),
            C42=clear(h('C42', 0), 30),
            Q4=clear(h('Q4', -2), 5/(2*W**2)),
            C52=clear(h('C52', 4), 3/(2*W**3)))
    left = a.red(-h('C52', 0) - a.g['A']*a.g['om']*h('C53', 1, 1) +
                 2*h('C54', 0) + 4*a.g['A']*h('C54', 2))
    return dict(
        Q4a=clear(h('Q4', -4), 5*A/(2*W)),
        Q4b=clear(h('Q4', -2), 10*A/W),
        C42=clear(h('C42', 0), 15*A),
        Q5=clear(h('Q5', -4), 45*A/W),
        Left=clear(left, 360*A*W))


def leading(matrix):
    mat, rank = matrix.rref(inplace=True)
    col = 0
    pivots = []
    for r in range(rank):
        while mat[r, col] == 0:
            col += 1
        pivots.append(col)
        col += 1
    return pivots


def solve(half, polynomials):
    # Use the character of monomials under A -> -A, W -> iW (or -iW),
    # I -> -iI (or iI), retaining only shifts of weight zero in the output.
    bounds, degree = ((13, 11, 11), 22) if half else ((11, 10, 16), 25)

    def wt(e):
        a, w, i = e
        return (2*a + (i-w if half else w-i)) % 4

    def box(b):
        return product(*(range(y+1) for y in b))

    mons = [x for x in box(bounds) if sum(x) <= degree and wt(x) == 0]
    idx = {m: j for j, m in enumerate(mons)}
    shifts = []
    for name, p in polynomials.items():
        weight, = {wt(e) for e in p}
        mmax = [max(z) for z in zip(*p)]
        tmax = max(map(sum, p))
        for shift in box([y-m for y, m in zip(bounds, mmax)]):
            if sum(shift)+tmax > degree or (wt(shift)+weight) % 4:
                continue
            row = {idx[tuple(x+y for x, y in zip(e, shift))]: a for e, a in p.items()}
            shifts.append((name, shift, row))
    shifts.sort(key=lambda t: (len(t[2]), sum(t[1]), t[1]))
    mat = f.nmod_mat(len(shifts), len(mons), PRIME)
    for j, (_, _, row) in enumerate(shifts):
        for k, v in row.items():
            mat[j, k] = v % PRIME
    ind = leading(mat.transpose())
    piv = leading(mat)
    assert len(ind) == len(piv)
    pos = {k: i for i, k in enumerate(piv)}
    target = {(3, 2, 0): 36, (1, 2, 0): 25} if half else {(3, 2, 0): 1}
    mat = f.fmpz_mat(len(ind), len(ind))
    b = f.fmpz_mat(len(ind), 1)
    for j, k in enumerate(ind):
        for col, c in shifts[k][2].items():
            if col in pos:
                mat[pos[col], j] = c
    for m, v in target.items():
        if idx[m] in pos:
            b[pos[idx[m]], 0] = v
    sol = mat.solve(b).entries()
    factor = lcm(*(int(a.q) for a in sol))
    cert = {name: {} for name in polynomials}
    total = [0]*len(mons)
    for j, a in zip(ind, sol):
        if not a:
            continue
        v = int(a*factor)
        name, shift, row = shifts[j]
        cert[name][shift] = -v
        for c, w in row.items():
            total[c] += w*v
    result = {m: v*factor for m, v in target.items()}
    assert {m: v for m, v in zip(mons, total) if v} == result
    print("rows", len(shifts), "cols", len(mons), "rank", len(ind),
          "multiplier lengths", list(map(len, cert.values())))
    return cert, result


def literal(poly):
    terms = []
    for e, c in poly.items():
        assert max(e) < 256 and (abs(c) % 2**64)
        terms.append((sum(x*256**i for i, x in enumerate(e)), c))
    return '[\n      ' + ',\n      '.join(f'({c}, {m})' for m, c in sorted(terms)) + ']'


def emit(half):
    polynomials = inputs(half)
    cert, result = solve(half, polynomials)
    label = 'Half' if half else 'Full'
    target = 'A ω² (36 A² + 25)' if half else 'A³ ω²'
    text = f'''module

public import QS.Lib.CertSum
public import Mathlib.Basic.Real.Basic
public import Mathlib.Tactic.NormNum

/-! Generated by gen/quartic_rigidity.py. Direct exclusion after the fifteen
pivots of X151 Q. Packed exponents i + 256j + 65536k denote A^i ω^j I₂^k.
The proof checks a combination equal to a positive multiple of {target}. -/

@[expose] public section

namespace QS.Quartic.{label}

open QS.Cert

noncomputable section

def point (A ω I : ℝ) : ℕ → ℝ
  | 0 => A
  | 1 => ω
  | 2 => I
  | _ => 0

'''
    for name, p in polynomials.items():
        text += f'def {name} (A ω I : ℝ) : ℝ :=\n  eval (point A ω I) {literal(p)}\n\n'
    text += '''private theorem mono_small (A ω I : ℝ) (m : ℕ) (h : m < 256 ^ 2) :
    mono (point A ω I) m = A ^ (m % 256) * ω ^ (m / 256 % 256) := by
  have he : mono (point A ω I) m =
      ∏ i ∈ Finset.range 2, (point A ω I i) ^ digit m i := by
    rw [mono_eq_prod _ (Nat.le_add_right m 2)]
    apply (Finset.prod_subset (Finset.range_subset_range.mpr (Nat.le_add_left _ _)) _).symm
    intro i _ hi
    have hle : 2 ≤ i := Nat.le_of_not_lt (fun hlt => hi (Finset.mem_range.mpr hlt))
    have hmi : m < 256 ^ i := h.trans_le (Nat.pow_le_pow_right (by decide) hle)
    rw [digit, Nat.div_eq_of_lt hmi, Nat.zero_mod, pow_zero]
  rw [he, Finset.prod_range_succ, Finset.prod_range_one, digit_zero, digit_succ, digit_zero]
  rfl

'''
    # The multipliers live only inside a proof. Expose the equations as
    # functions of the original three real arguments.
    text += 'private theorem combine (x : ℕ → ℝ)\n'
    for name in polynomials:
        text += f'    (p{name} m{name} : CPoly)\n'
    pairs = ', '.join(f'(p{n}, m{n})' for n in polynomials)
    text += f'''    (r : CPoly) (h : checkSum [{pairs},
      ([(1, 0)], r)] = true)\n'''
    for name in polynomials:
        text += f'    (h{name} : eval x p{name} = 0)\n'
    text += f'''    : eval x r = 0 := by
  have e := checkSum_sound x [{pairs}, ([(1, 0)], r)] h
  simp only [List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, {", ".join("h"+n for n in polynomials)},
    eval_cons, eval_nil, mono_zero, Int.cast_one, mul_one, add_zero, zero_mul, zero_add, one_mul] at e
  exact e

-- The balanced sums of products recurse through several thousand terms.
set_option maxRecDepth 100000 in
theorem exclude (A ω I : ℝ) (ha : 1 < A) (hw : ω ≠ 0)\n'''
    for name in polynomials:
        text += f'    (h{name} : {name} A ω I = 0)\n'
    text += f'''    : False := by
  have he : eval (point A ω I) {literal(result)} = 0 := by
    refine combine (point A ω I)\n'''
    for name in polynomials:
        text += f'      _ {literal(cert[name])}\n'
    text += f'''      _ ?_ {" ".join("h"+n for n in polynomials)}
    decide +kernel
  simp only [eval_cons, eval_nil, add_zero] at he
'''
    for e in result:
        m = e[0]+256*e[1]
        text += f'  rw [mono_small A ω I {m} (by decide)] at he\n'
    text += '''  have hA : 0 < A := zero_lt_one.trans ha
  norm_num only [Nat.reduceMod, Nat.reduceDiv, Int.cast_ofNat] at he
  apply ne_of_gt _ he
'''
    if half:
        text += '  apply add_pos\n  all_goals '
    else:
        text += '  '
    text += '''exact mul_pos (by norm_num) (mul_pos (pow_pos hA _) (sq_pos_of_ne_zero hw))

end

end QS.Quartic.''' + label + '\n'
    path = QS/'Data'/f'QuarticRigidity{label}Cert.lean'
    path.write_text(text)
    print(sha256(path.read_bytes()).hexdigest(), path)


if __name__ == '__main__':
    emit(True)
    emit(False)
