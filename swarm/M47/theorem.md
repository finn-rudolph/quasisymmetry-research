Last updated 2026-11-19 08:20 by M47 (Claude Opus 5.5)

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

## 3. Structure of the pivots (computational observation; exact mod p, not proved in general)

**Observation P.** In the coordinates (hh, g0, c0, p0), every pivot that the chart eliminations of Sec. 2 use is a
polynomial in (hh, g0) alone; it is homogeneous in (hh, g0), a constant times a product of linear forms hh - t g0
(t in a finite set), and c0, p0 never occur in a pivot. Hence at fixed numeric (hh, g0) every pivot is a number and
the whole (c0, p0)-plane is reduced by ONE elimination sequence with numeric pivots, with no guard in (c0, p0).
Evidence (mod 65521): stage 8 with all four parameters symbolic (chart B, `pgen.py --showpiv 1`); stage 10 on the
c0-line, the p0-line and the (c0, p0)-plane through (hh, g0) = (13/12, 6) (20 numeric pivots, the same sequence as
on the slice); stage 10 on the (hh, g0)-plane (chart B): the deviation pivots are monomials g0^a hh^b (with X37's
b-variables) or products of g0, hh, 16 hh + g0; the pivots of the symmetric unknowns a3..a6, p2 carry the
non-structural factors hh - t g0, t in {5/4, 1/3, -1/4} and two more values (from p2).
In the original coordinates (h0, g0, p0, l0) the same pivots depend on p0 and l0 through hh: e.g. on M35's p0-line
every structural pivot is a non-constant polynomial in p0, the fraction-free elimination inflates degrees (27) and
chart B is not decided below 3 GB, while the same line in the new coordinates takes 0.2 s.

## 4. Results (CLAIM level: unit ideals mod p; details, timings and logs in result.md / NOTES.md)

**R1 ((ii-b) on the (c0, p0)-plane).** At stage 10, for (hh, g0) = (13/12, 6) and ALL (c0, p0) (over the closure of
F_65521 and of F_32009): every jet with s0 = 0, nr2 = ni2 = 0 has s1 = 0, nr3 = ni3 = 0. [s1 target; Lemma C with nr3, then ni3;
numeric pivots only, no guard.] Also on M35's p0-line in the original coordinates off 16hh+g0, hh, 32hh+g0.

**R2 (chart B on the (c0, p0)-plane).** At stage 10, for (hh, g0) = (13/12, 6) and all (c0, p0) (65521 and 32009):
nr2 = 0 forces ni2 = 0 (Lemma C with c = ni2; 20 numeric pivots; 8 polynomials in 7 variables; no guard). Second solver: Singular
`std` on the raw scaled system (no elimination) is the unit ideal on the base slice and on the whole p0-line; on the
whole (c0, p0)-plane Singular on the reduced system (same elimination, own text writer) is the unit ideal (405 s).

**R3 (census).** Chart B at stage 10 holds at all 101 points hh in F_101 of the hh-line (g0, c0, p0) = (6, 1/6, 1/2)
(mod 101); at stage 9 it fails at 100 of them (so the stage is 10, not 9, with pressure).

**R4 ((i), special slice).** At stage 11 there is no jet with s0 = -35/12 at the base point (16 hh + g0 + 8 s0 = 0)
(65521).

**R5 (all guard loci at g0 = 6).** At stage 10, for g0 = 6 and hh in {0, -3/8, -3/16} (the structural loci hh = 0,
16 hh + g0 = 0, 32 hh + g0 = 0) and hh in {2, 15/2, -3/2} (hh/g0 = 1/3, 5/4, -1/4, where pivots of the a_n vanish),
and all (c0, p0): R1 and R2 hold (65521; numeric pivots, no guard). On 16 hh + g0 = 0 the native s1 target is too
heavy (2.6 GB); Lemma C with c = s1 gives s1 = 0 in 14 s.

**R6 (lines through the origin of the (hh, g0)-plane).** At stage 10, (c0, p0) = (1/6, 1/2), chart B holds on the lines
hh = t g0 for all g0 != 0, for t = 5/4, 1/3, -1/4 (the ratios at which the pivots of a3..a6 vanish) and t = 1 (65521;
g0 a unit, monomial pivots).

**R7 ((ii-b) on the (hh, g0)-plane).** At stage 10, (c0, p0) = (1/6, 1/2): (ii-b) holds for all (hh, g0) off
hh g0 (16 hh + g0) Q2 Q4 = 0, where Q2, Q4 are a quadratic and a quartic pivot curve (65521).

**R8 (censuses, F_q-points only).** Chart B at stage 10 holds at every point of F_101 and of F_103 on the hh-line
(g0, c0, p0) = (6, 1/6, 1/2) and at every g0 != 0 of F_101 on the g0-line (hh, c0, p0) = (13/12, 1/6, 1/2) (the hit
g0 = 0 is outside (AX_p)); at stage 9 it fails at 100 of the 101 points of the hh-line.

**Not decided.** Chart B for all four parameters, and already on the hh-line and the (hh, g0)-plane as symbolic
statements (local memory); (ii-b) for all four parameters (cluster G4 pending). See result.md Sec. 3-5.
