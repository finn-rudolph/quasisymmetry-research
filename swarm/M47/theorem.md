Last updated 2026-11-19 04:10 by M47 (Claude Opus 5.5)

# M47: (AX_p) with symbolic parameters: statements, reductions, proofs

Notation of M35 (`swarm/M35/theorem.md` Sec. 5): adapted Taylor data at an axis-type point of the symmetry line,
K(x0) = k(x0) = 1, parameters h0, g0 (g0 != 0), s0, p0, l0; unknowns a_n (n >= 2), s_n, nr_n, ni_n, p_n, l_n
(n >= 1, resp. n >= 2 for nr, ni). Deviations: s_n, nr_n, ni_n (they vanish on the Killing jets); symmetric
unknowns: a_n, p_n, l_n. Stage L: the conditions E_n[X^r], n + r <= L - 1 (engine `qslib.engines.pcross`).

## 1. Coordinates

hh := h0 + (p0 + l0)/2, c0 := p0 + l0; so (h0, g0, p0, l0) = (hh - c0/2, g0, p0, c0 - p0) is an invertible linear
change of the parameters. `pcross2.py` runs the engine with (hh, g0, c0, p0) as the parameters; its output equals
the substitution of these expressions into the output of `pcross` (checked: `selftest_hc.py`, stage 8, slice and all
four symbolic; mode (i) with s0 = 3/2 at stage 8). Since the engine divides only by numeric units, the conditions are
polynomials in the parameters and every substitution commutes with the generation.

## 2. Chart reduction (exact; used for every claim below)

**Lemma C.** Let F = {f_1, ..., f_m} be polynomials over a field k in variables (x, y), where y = (y_1, ..., y_r)
are the deviations other than one deviation c, x the remaining variables (symmetric unknowns, parameters, c). Put
f_i(x, c y') = c^(e_i) g_i(x, y') with e_i maximal (so c does not divide g_i). Then for every point with c != 0:
F(x, y) = 0 iff G(x, y') = 0 with y = c y'. Hence: if the ideal (G, c t - 1, G_1 z_1 - 1, ..., G_k z_k - 1) is the unit
ideal in k[x, y', t, z], there is no zero of F with c != 0 and G_1 ... G_k != 0 over the algebraic closure of k.

Proof. y -> c y' is a bijection of {c != 0} x A^r onto itself; f_i(x, c y') = c^(e_i) g_i and c^(e_i) != 0. A common
zero (x, y) of F with c G_1...G_k != 0 gives the common zero (x, y/c, 1/c, 1/G_j) of the displayed ideal. QED

**Lemma E (linear elimination).** If g = p v + q with p independent of v and p a unit on the domain considered
(p = constant x monomial in variables known to be non-zero x product of polynomials in the parameters that are
inverted as guards), then on that domain V(g, h_1, ..., h_s) = V(g, p^(d_1) h_1(v = -q/p), ...), d_j = deg_v h_j, and
the zeros of the reduced system determine v. Dividing a polynomial by a unit factor, multiplying by a non-zero
constant, and deleting duplicates do not change the zero set on the domain. (Proof: substitution; the reduced
polynomials vanish at every zero since p^(d_j) h_j(v = -q/p) = p^(d_j) h_j at a zero of g.)

`pgen.py` applies Lemma C (`--chart c`) and then Lemma E repeatedly (class `Elim`): pivots are constants, constants x
monomials in the chart variable (and in parameters declared units), or (`--pelim 1`) polynomials in the parameters
whose irreducible factors are recorded as guards; the written msolve input inverts the chart variable and every
guard. A unit answer of msolve for that input is therefore the statement "no zero with c != 0 off the guards"
(mod p: a CLAIM, rules/COMMON.md).

**Use for (AX_p).**
- (ii-b) (s0 = 0, nr2 = ni2 = 0 => s1 = 0, nr3 = ni3 = 0) is the conjunction of (b1) s1 in the radical (native
  Rabinowitsch target), (b2) Lemma C with c = nr3 on the system with s1 = 0 appended, (b3) Lemma C with c = ni3 on the
  system with s1 = nr3 = 0 appended. [(b2) with (b1) gives nr3 in the radical; (b3) then ni3.]
- Chart B of (ii-a) (X37): s0 = 0, nr2 = 0 => ni2 = 0 is Lemma C with c = ni2 on the system with nr2 = 0.
- Part (i) on an s0-line: Lemma C with c = s0 (s0 a symbolic parameter that is also the chart variable).

## 3. Results (CLAIM level unless stated; details and logs in result.md)

(filled in as the computations finish)
