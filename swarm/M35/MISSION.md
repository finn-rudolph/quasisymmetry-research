# M35: the line system with pressure and its Lemma F

Claude lane (Fable, maximum effort). Protocol: `swarm/README.md`, all sections, with your ID M35. Your cores are 13-15
(`swarm/sw run M35 ...` pins them; Singular / msolve / julia from the shell with `taskset -c 13-15` and a `timeout`;
msolve never under `ulimit -v`, use an RSS watchdog like `swarm/M27/msrun.sh`). Memory: at most 2 GB per process (four
lanes share a 15 GB machine). Large computations go to the MIT cluster: a standalone job in `swarm/M35/cluster/` with a
README (commands from a clean checkout of branch swarm, expected answers, what each outcome means) and an ASK line on the
bulletin; the orchestrator submits it. The cluster is in maintenance until about 21:00 US Eastern on 17 Nov.

Parallel lanes in this round (read their bulletin lines; post at once anything that changes another lane's work):
M31 ((AX) exactly over Q), M32 ((AX) parts (i), (ii-a) by structure), M34 (Lemma F at a crossing with W = 0).

## Read

`reports/guide.tex` (the whole guide; Sections 5.5 (the line system, Lemma F), 5.7 (pressure is not covered) and
Question 4 of Section 7 are your problem); `swarm/M26/stellarator_vacuum.tex` Section "Equilibria with pressure: the
analogous conditional statement" (setting, Lemma P1, Lemma 1G, Corollary 3P, the axis with pressure, Theorem P, status)
and the vacuum sections it parallels; `swarm/M25/theorem.md` and `result.md` (how the vacuum line system was derived:
chi-only form, Taylor functions c_q on the line, slaving of c_{q+4}, the equations of normal orders 1 and 3);
`swarm/M27/theorem.md` (Lemma F: comparison with the symmetric family with the same a(x), universal indicial factors);
`swarm/X36/result.md` and `theorem.md` (pressure line base cases, the exact stage-8 counterexample to (B_p)_8, the exact
line model, Section 6 TOOL); `swarm/X32/result.md` (pressure-invariant jets, normal form with seven second-jet
parameters); `swarm/M19/result.md` (MHS closed form Phi); `swarm/ORCH/referee_round3.md` sections M19, X32, X36, M24,
M25, M27.

## The question

For vacuum fields, the elliptic-axis stellarator-symmetric theorem reduces to one pointwise statement (AX) at the
crossing x0 of the axis with the symmetry line, through Lemma F: the line functions satisfy an overdetermined ODE system
with a regular singular point at x0, whose exponents relative to the symmetric family are universal. With pressure the
conclusion can only be axisymmetry (tokamaks exist). The current pressure theorem (M26 Theorem P, from X36) needs two
finite statements, (P_p) (stage 12, seven parameters) and (B_p)_L (false for L <= 8), with no positive evidence; the
stage-12 computations did not finish.

**Goal: the pressure analogue of M25's line system and of M27's Lemma F, so that the pressure case rests on one
pointwise statement (AX_p) at the axis crossing.**

## Steps (suggested)

1. **Line functions with pressure.** On the symmetry line l: B perpendicular to l, p and F even, G odd; the normalised
   witness v = u / a(p) lies in V(B) and is anti-invariant (M26 Lemma P1). Define the analogues of (k, h, a, s, g) and the
   new data: the pressure p on the line, the profiles C(p), D(p) (their Taylor coefficients enter as constants or as
   functions of x through p(x)), the total pressure P = p + F/2 with (B . grad) B = grad P. Note that on the axis
   grad p = 0, so p'(x0) = 0 and the pressure label degenerates at x0 exactly where the vacuum flux function did.
2. **A chi-only-like form.** Where the analogue of W is non-zero, express u (or v) through B and p (with pressure
   u(p) = u(F) = 0, u . B = C(p), so u is parallel to grad p x grad F where these are independent), and write the
   system as equations for (B, p) alone. Then expand in the normal variables about l with parity, as M25 did: which
   Taylor functions on the line are free, which are slaved, and what are the equations of the lowest normal orders?
   Exact polynomials over Q; check them on the axisymmetric family (Solov'ev with a symmetry line through its axis is a
   test case: `swarm/X25/`, guide Example 2.2) and on X36's exact stage-8 jet.
3. **The crossing.** At x0 (on the axis: grad p = 0, u parallel to B), compare a solution with the axisymmetric family
   with matching data and compute the leading linear equations order by order (exact, with the order j symbolic), as in
   M27 Sec. 2. Are the indicial factors universal? From which order does the induction run? What must the pointwise
   statement (AX_p) deliver, and how many parameters does it have?
4. **Test (AX_p)** on slices mod p at two primes, and exactly over Q where cheap. If it fails on a slice (a real
   non-symmetric jet at an axis-type point that passes high stages), that is a first-order finding: verify it exactly,
   post it at once, push it to higher stages.

A partial result is useful: the line system with pressure to normal order 3 in closed form, exact and checked on the
symmetric family, would already be a TOOL for later lanes. If the singular point turns out to be irregular or resonant
with pressure, say exactly where and why.

Whatever is decided only mod p is a CLAIM; a hand proof with exact machine inputs is needed for LEMMA. Final:
`swarm/M35/result.md` (each claim with its evidence level), `swarm/M35/theorem.md` (statements and proofs, with a
regression script), `swarm/M35/NOTES.md` (status line at top). Jets are not fields: say so where it matters.
