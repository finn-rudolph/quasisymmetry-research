Last updated 2026-11-28 02:04 by M115 (Claude Opus 5.5)

# M115 REVIEW: the astra-AX0 experiment, (AX0) at stage 9

Object: `/home/d92/Code/astra-AX0/PROOF.md` with `jet_equations.py` and `verify.py`. They were written by an agent
that saw only `STATEMENT.md` (M113's statement of (AX0) [67940337]). Copies, sha256 pinned: `swarm/M115/astra/`
(`SHA256SUMS.txt`; the originals hash the same). M115's scripts and logs are in `swarm/M115/review/`. Nothing in the
graph, the knowledge base or the astra-AX0 directory was changed.

## Short answer

- **The claims are correct.** Every claim in PROOF.md checks out (verdicts 1-8):
  - `verify.py` reruns cleanly in 23 s.
  - The jet recursion was tested against the statement itself in two ways. Equations (2) and (3) were re-derived
    from STATEMENT.md's definitions with M113's `stmt.py` (check A). The recursion and the case-I inputs were
    evaluated at M94's certified real stage-9 jet (check B).
  - The two decisive point results agree in a second engine, model J (check C).
  - The modular step was redone with python-flint (check D).
  - I re-derived the generic argument: Sylvester resultants, specialisation, one sample mod 32003, lifting over
    Z_(32003).
- **Little of it is new for (AX0).** The statement lets L depend on the point, and the graph already has stronger
  results:
  - (ii) is proved at stage 10 for all (h, g1) [ec5ecdc5]. On h = 0 it is proved exactly already at stage 9, for
    all complex g1 (M55 Part B, inside ec5ecdc5's evidence). The experiment's h = 0 result for (ii) is weaker: real
    g1 only.
  - (i) is proved over Q on h = 0 at stage 10 [23824c47] and on h s g1 != 0 off the curve D(h, s) = 0 [6957894c].
    Mod two primes it holds everywhere [ea4faafd].
- **What is new is small and limited to stage 9:**
  - exact generic validity of both parts at stage 9 (the graph has stage 9 only mod p, on slices, and exactly at
    the single point (1, 1, 3));
  - on h = 0, a real bound at stage 5: real jets have s g1 <= 1/16. It follows from the relation
    s g1 = 2z(1 - 8z), z = -d2, which the graph already has (X47, M97, M55), but nobody had drawn the real
    consequence;
  - the exact stage-9 exclusion of the double-root fibre s g1 = 1/16 on h = 0;
  - for every complex h != 0 and g != 0, a stage-9 jet with s = d2 = 0 satisfies all five targets. Hence every
    stage-9 failure of (ii) has d2 != 0.
- **Theorem A0 does not change.** The one open piece, (AX0)(i) over Q on D(h, s) = 0 (piece A), is untouched: the
  experiment's exceptional sets are implicit. At stage 9 they cannot be closed (next point).
- **The graph's stage-9 failures are consistent with the claims.**
  - (i) [6aa2ca0d]: at M94's certified real failure jet, all five of the experiment's case-I polynomials vanish (to
    1e-173). So that point lies in the experiment's exceptional set, as it must. Some of the experiment's "open"
    stage-9 cases are therefore false, and L = 9 cannot be uniform in (i).
  - (ii) [c0355e38]: the 1554 failure points (mod 32003, h != 0) must have d2 != 0 and lie in the experiment's
    exceptional curve. The experiment cannot tell whether any of them is real; neither can the graph.
- **No cluster request.** Everything reran locally in under 2 minutes.

Dictionary. The experiment's g is the statement's g1. Its d_n = [x^n] u_z, v_n = [x^n] u_y, a_n = [x^n y] chi and
c_n = [x^(n-1) y] u_x are monomial coefficients of the statement's jets. On h = 0, its d2 is -z, where z = k3v3 is
X47's and M55's coordinate in model J: (3) at h = 0 reads s g1 = 2z(1 - 8z), X47's guard row and M55's E_0 at s = 0.
That M40's model has the same relation, with kappa_6 = 30 g1, is from the graph [c4630cbc]; I did not recompute it.
The five targets of (ii) are exactly c2 = v2 = d2 = v3 = d3 = 0 when s = 0 (STATEMENT 4.6).

## Verdicts

1. **The recursion (Sec. 1): every equation it produces is a necessary condition on stage-L jets.** ACCEPTED.
   - Derivation, read line by line:
     - (U_n)_z comes from the degree-n scalar equation (B_0 = U_0 = e_z);
     - d_z U_n = d_z grad P + H comes from the degree-(n-1) bracket;
     - its z component gives D = d_z^2 P, and Delta D = 0 follows from the harmonicity of P;
     - P is rebuilt from D and the Cauchy data a_n, d_n;
     - U_n is rebuilt by integrating in z, with the divergence used at z = 0.
   - Elimination code (`jet_equations.py`, `rel`): every polynomial it keeps is a remainder of an input modulo
     polynomials already in the ideal. Some are first multiplied by an inverse of a unit of the case. Each `cutoff`
     only drops equations. So soundness holds by construction, whether or not the "isSB" attributes are honest.
   - Check B (`review/m94eval.py`, 21 s, `review/m94eval.txt`) uses M94's certified real stage-9 jet in the
     statement's frame (M113, `swarm/M113/runs/m94jet_52560m.txt`): h = 0.5268, s = -0.1130, g1 = 0.2073, a point
     where stage 9 fails. I translated the generated Singular text into mpmath (200 digits) and found:
     - all 356 reconstructed coefficients (chi of degrees 2-9, u of degrees 1-8) equal the jet's to 3e-168;
     - the jet's other 352 coefficients in those degrees are 0, as σ-parity requires;
     - all 29 equations of `rel()` (Delta D for n <= 8, plus the parameter equation) vanish to 9e-168.
2. **Equations (2) and (3).** ACCEPTED (exact, by an independent derivation). Check A (`review/eq23.py`, under 1 s,
   `review/eq23.txt`) builds the generic jet from STATEMENT.md's definitions with M113's `stmt.py`: no code of the
   experiment, with (N4) as the polynomial W(0) and g1 from 4.4.
   - Stage 4: 23 constant-pivot substitutions, then Singular std over Q; (2) lies in the ideal, (3) does not.
   - Stage 5: 49 substitutions leave 2 equations in (a2, c2, d2, g, h, s); both (2) and (3) lie in the ideal.
   - Control: a perturbed (3) does not.
   - Both also hold at M94's jet (2e-170).
3. **(i) on h = 0: J_5 is empty if s g1 > 1/16, and J_9 is empty if s g1 = 1/16.** ACCEPTED.
   - The strict case is immediate from (3) at h = 0: 32 d2^2 + 4 d2 + 2 s g = 0 has no real root d2.
   - The equality case (d2 = -1/16, g = 1/(16 s)) is unit over Q in the experiment's run (`repeated_root`).
   - Second engine (check C, `review/second_engine.py`, `review/second_engine.txt`): model J's native h = 0 rows at
     stage 9 (X47's `native.py`, over Q) contain s g1 + 16z^2 - 2z. Setting z = 1/16 and running X47's `plane.py`
     elimination leaves 5 rows in (s, k3v0, k3v1). Singular std over Q with s inverted gives 1 (10 s). This is
     the same shape as the experiment's 5 residuals in (v2, c2, s).
   - Not new as a conclusion. The graph has h = 0 exactly at stage 10 for all complex (s, g1) [23824c47], and at
     stage 9 for all (s, g1) mod two primes [c4630cbc].
   - New: the real stage-5 bound, and the exact stage-9 fibre s g1 = 1/16. X47's special fibres were z = 1/24 and
     1/32.
4. **(ii) on h = 0 at stage 9, for every real g1 != 0 (Sec. 2, rows 1-3).** ACCEPTED (exact; rerun).
   - C_*(q) > 0 for q >= 0, checked exactly (`review/cstar.txt`): C_* is irreducible over Q and its three real roots
     are negative. So the factor C_*(g^2) leaves 10 non-real g, and the argument covers only real g1.
   - Not new, and weaker than the graph. M55 Part B (`swarm/M55/theorem.md`, "Part B: h = 0 (exact)", within
     [ec5ecdc5]) proves the same at stage 9 over Q for all complex g1:
     - k3v3 in {0, 1/8};
     - the branch 1/8 is empty;
     - for k3v3 = 0, point certificates kill the targets.
   - The experiment's C_* factor is an artefact of the residuals it selected.
5. **(ii), the branch d2 = 0 with h != 0 (rows 4-5): for all complex h, g != 0, a stage-9 jet with s = d2 = 0 has
   c2 = v2 = d3 = v3 = 0.** ACCEPTED (exact, one engine: Singular over Q with h, g as units; the equations are
   validated by verdicts 1-2).
   - New at stage 9. M55's links 2-4 are the analogue at stage 10.
   - Consequence: the stage-9 failure points of (ii) [c0355e38] all have d2 != 0 (k3v3 != 0).
6. **(i) at stage 9 for (h, s, g) off a proper algebraic subset (Sec. 3, case I).** ACCEPTED (exact,
   computer-assisted).
   - The logic is right:
     - a common root makes every formal-degree Sylvester determinant vanish, even where leading coefficients drop;
     - the degrees are attained at the sample, so the sample's resultants are specialisations of the universal ones;
     - `endpoint` bounds deg_X P_* <= 48 over the parameter ring (u^56 S(1/u) = 0 mod u^8);
     - a full-rank m-minor of the remainder matrix mod 32003 is a nonzero element of the Z_(32003)-localised ring;
     - off its zeros, the leading coefficient's zeros and h s g = 0, 1 lies in (P_*, S_ij) mod P_*.
   - Inputs: the five p_i vanish at M94's real failure jet, relative 6e-178 to 1e-173 (check B). Control: V
     perturbed by 1e-6 gives 1e-8 to 6e-12.
   - Second engine for the modular step (check D, `review/modproj_flint.py`, 16 s, `review/modproj_flint.txt`):
     python-flint resultants and gcds reproduce, at (2, 1, 3) mod 32003, the V-degrees, the Y-degrees,
     deg P_* = 48 and gcd 1. At 6 random points mod 32003 and 65521, deg S_10,9 is 48 and the gcd is 1, which
     corroborates the symbolic bound.
   - Model J at (2, 1, 3), stage 9 (check C): unit mod 65521 and 32003. It is also unit with g1 free, which agrees
     with M48's census, where stage 9 fails only on a curve. Over Q the dp std did not finish in 3 min and I stopped
     it. The experiment's own statement at this point is exact.
   - New as an exact stage-9 statement; the graph had stage 9 exactly only at (1, 1, 3) (M34).
   - For (AX0)(i) it is weaker than X47's stage-10 result off D(h, s) = 0, an explicit curve [6957894c]. The
     experiment's exceptional set is not explicit.
7. **(ii) at stage 9 for (h, g) off a proper algebraic subset (Sec. 3, case II, with verdicts 4-5).** ACCEPTED
   (exact, computer-assisted).
   - Same argument and checks as verdict 6. Flint at (1, 2) and at 6 random points: deg S_10,7 = 29, X^5 divides
     it, deg P_* = 24, gcd 1.
   - Missing: a positive control of the case-II inputs at a genuine jet with s = 0 and d2 != 0. None was at hand
     over R. The F_32003 failure point at h = 934 (`swarm/ORCH/referee_checks/ax0p2_s9/README.md`) would serve
     (Open ends).
   - For (AX0)(ii) this adds nothing: [ec5ecdc5] proves it at stage 10 for every (h, g1).
8. **Nonempty J_L(h, 0, g) for all L (Sec. 4): the helical Killing family K = (hy + z, -hx, 1 - x).** ACCEPTED
   (proof read):
   - σ conjugates the flow of K to its inverse, so uniqueness of the formal Cauchy problem gives the parity;
   - K chi = 1 gives [K, grad chi] = 0;
   - (N1)-(N4) and a2 = h^3 + h + g/4 give g.
   - Known in substance. These are the symmetric (Killing) jets that Theorem A0 concludes to. M55's
     `nonvacuous.py` exhibits them at stages 9-10 for every g1 (the family V, gM = 64h^4 + 192 h k3v0).

## Relation to the graph's stage-9 failures

- **(i), 6aa2ca0d.** Stage 9 fails at certified real jets with h s g1 != 0. There are 15 such jets: M94's two and
  M97's 13. g1 != 0 is enclosed at one of them and numerical at the others. Mod 65521 the failures form a curve. M94's jet at (0.5268, -0.1130, 0.2073) satisfies all five case-I polynomials, so it lies
  in the experiment's exceptional set E_I. More generally, E_I is a proper algebraic subset of R^3 that contains
  the real failure curve.
  - The experiment's "remaining exceptional cases are open" is accurate for E_I as a whole. But at stage 9 part of
    E_I is genuinely false, so no argument can close (i) uniformly at L = 9.
  - On h = 0 there is no stage-9 failure: c4630cbc (mod p), and X47 at stage 10 over Q. The experiment's
    s g1 >= 1/16 covers only part of h = 0 exactly.
- **(ii), c0355e38.** At stage 9, mod 32003 and with the guard h != 0, the failures are 1554 points (h, g1). Two of
  them are F_p-rational, at h = ±934; whether any is real is unknown. The experiment adds:
  - every such point has d2 != 0 (verdict 5);
  - its real points, if any, lie in the exceptional curve E_II;
  - h = 0 has no failure for real g1 (M55: for any g1).
  E_II is a curve, coarser than the 1554 points, so it does not decide reality.
- At stage 10 both failure sets disappear, as recorded in the graph:
  - (ii) everywhere, exactly [ec5ecdc5];
  - (i) everywhere mod two primes, and over Q off D(h, s) = 0 and on h = 0 [ea4faafd].

## Errors and overstatements

- None in the mathematics. Two scope remarks:
  - PROOF.md's opening list says "for every (h, g) with g != 0, a stage-nine jet with s = d2 = 0 satisfies all five
    conclusions". At h = 0 this is proved only for real g, through C_*. That suffices for the statement, which is
    real; over C it is true by M55 Part B.
  - "The exceptional sets have not been eliminated ... open": at stage 9 they cannot all be eliminated (6aa2ca0d).
    For (AX0) itself, with L free, the graph has closed everything except (i) over Q on D(h, s) = 0.

## Graph changes

None (brief). If the orchestrator wants the stage-9 information recorded, three side facts would carry it, each
exact and ACCEPTED here:
- "(AX0) at stage 9 holds generically: (i) off a proper algebraic subset of (h, s, g1), (ii) off one of (h, g1)
  (astra-AX0)";
- "(AX0)(ii) at stage 9: s = d2 = 0 forces the five targets for all complex h, g1 != 0, so the stage-9 failures
  [c0355e38] have d2 != 0";
- "on h = 0, real stage-5 (AX0) jets have s g1 <= 1/16; stage 9 excludes s g1 = 1/16". A one-line evidence entry
  on c4630cbc would also do.

None of them changes a status.

## Knowledge changes

None (brief). A method note, if wanted: the experiment's compact form of the jet system. At step n the only
compatibility conditions are the coefficients of Delta D, D = -(d_z C + H_z)/2. In the line data, stage 9 is then
28 equations plus the g1 equation. With them, the whole stage-9 analysis ran in 23 s with (h, s, g) symbolic
(compare M112's verdict 1 for the astra-AX experiment, a similar recursion). Generic validity comes from iterated
resultants, one modular sample and a Z_(p) lift. This is the same route as M112's and X47's: it stops at an
implicit exceptional set.

## Ideas and unexplained observations

- A third engine for (AX0) at stage 10 is cheap. The experiment's projection at stage 10, with (h, s, g) symbolic,
  might give explicit resultants in Q[h, s, g] instead of X47's implicit determinant D(h, s). Only an explicit
  eliminant would let piece A over D = 0 be decided point by point. Untested; the stage-10 sizes are unknown.
- A real route is unpromising beyond h = 0. On h = 0, stage 5 already gives the real bound s g1 <= 1/16. Elsewhere,
  (AX0)(i) has certified real stage-9 failures (6aa2ca0d), and K66 records that no real mechanism exists for (AX)(i).
  Not pursued.

## Open ends

- Optional positive control for case II. Solve M34's stage-9 system at h = 934 mod 32003 (one solution, ay != 0)
  and read g1 and the line data. Then check two things: the case-II polynomials vanish there (expected d2 != 0), and
  `modular_projection` at (934, g1) mod 32003 gives a nontrivial gcd. About an hour, local.
- No cluster request.

## Reproduction (repository root, cores 0-3)

| check | command | time |
|---|---|---|
| rerun | `swarm/sw run M115 swarm/M115/review/run_verify.py` → `review/verify_rerun.txt` (low 0.1 s, repeated root 0.8 s, branches 1.1 s, case I 19.9 s, case II 1.3 s) | 23 s |
| A | `swarm/sw run M115 swarm/M115/review/eq23.py` → `review/eq23.txt` | < 1 s |
| B | `swarm/sw run M115 swarm/M115/review/m94eval.py` → `review/m94eval.txt` | 21 s |
| C | `swarm/sw run M115 swarm/M115/review/second_engine.py` → `review/second_engine.txt` | 34 s |
| D | `swarm/sw run M115 swarm/M115/review/modproj_flint.py` → `review/modproj_flint.txt` | 16 s |
| C_* | `swarm/sw run M115 swarm/M115/review/cstar.py` → `review/cstar.txt` | 2 s |
