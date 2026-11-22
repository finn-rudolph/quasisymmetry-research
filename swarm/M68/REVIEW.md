Last updated 2026-11-22 16:16 by the batch referee of M68, M69, M73 (Claude Opus 5.5)

# Review of M68: the geometry of the stage-9 cover of (AX)(i) (prior-art check; no lane)

M68 is no lane: its prior-art check (`PRIOR_ART.md`, `prior/`) answered the question and recommended not to launch,
and no lane was launched. This is the short referee that `rules/ORCH.md` ("A lane's life", step 2) requires before
the check's findings enter the graph or the knowledge base, batched with M69 and M73 (the user's approval of 22 Nov).
Not covered here: the container reading of M40 Theorem 2 (PRIOR_ART (3)), in the graph since M70's review
([[dd5bb762|Support of (AX)(i) at stage 10 is E_T (M40 Theorem 2)]], M70 REVIEW verdict 4).

**Read:** `PRIOR_ART.md`, `MISSION.md`, every script and log in `prior/` (`m68lib.py`, `frob.py`,
`frob_analyse*.py`, `line_degree.py`, `top_layers.py`, `h_points.py`, `scaling_check*.py`, `plane_*.py`,
`recheck_nonred.py`); M31 `theorem.md` l. 185-193, M42/M46 on the weight B, M40's census record; K54, K55, K63;
R10 IDEAS U5, U8, U18, I28.

**How I ran things:** a scratch copy by `git archive` of HEAD 9035b44, cores 10-11, `ulimit -v` 3 GB, one thread per
process; commands in `review/rerun.sh`, logs in `review/` (scratch paths written as SCRATCH). About 20 min of computing.
- M68's own scripts, unchanged: `top_layers.py` (3 s), `m40_census_cycles.py`, `line_trace_planes.py` (12 s),
  `scaling_check_b.py` (54 s), `plane_candidates.py` (68 s): logs identical to the committed ones; `h_points.py`
  (95 s): the same verdict at all 18 points (one of the three eliminants at (1, 7, 8) was not read in my run, as at
  (1, 4, 13) in M68's; two squarefree eliminants of degree 536 suffice) (`review/rerun_compare.txt`).
- `frob.py` at a sixth prime with a fresh seed: 200 points mod 32003, seed 11 (232 s; `review/frob_p32003.jsonl`).
- Own legs (no import of M68's analysis or reconstruction code): `review/ref_frob.py` (group reading with synthetic
  controls), `review/ref_singular_cycles.py` (cycle types by Singular and a characteristic polynomial, no msolve),
  `review/ref_cone.py` (rays through 17 escape points), `review/ref_trace_recon.py` (reconstruction of T4 from the
  stored samples by a linear solve), `review/ref_grading.py` (the grading on CORE10's supports, no sympy).

## Verdicts

1. **Monodromy of the stage-9 cover is S_536, arithmetic and geometric (T1).** Statement: the cover X -> A^3 of
   invariant stage-9 jets over (h0, g0, s0), h0 g0 s0 != 0 (CORE10's core[0..4], degree 536) has Galois group S_536
   over Q(h0, g0, s0), and so has its geometric monodromy group. **Accepted in outline (exact mod p, two engines at the
   deciding elements).**
   - Data reproduced and extended: at 32003 (fresh) 200 of 200 points usable, transitive, 25 elements with a prime
     cycle in (268, 533], 98 even and 102 odd: S_536 again (`review/ref_frob_p32003.txt`). My reading of M68's five
     samples gives M68's numbers (`review/ref_frob.txt`). Controls at the same sample size: random elements of S_536
     decide; A_536 fails on the signs; S_268 wr S_2 (imprimitive) has no prime cycle above 268 and fails Jordan's step;
     S_535 x S_1 fails transitivity. So the test can fail where it should.
   - Second engine: Singular std, the multiplication matrix of M68's linear form on the quotient, its characteristic
     polynomial (flint): the factor pattern equals msolve's at the witness elements chosen from M68's records (65521:
     two elements that kill every orbit size, the 383-cycle element, an odd one; 43: three) and at five other points
     (`review/ref_singular_witness.txt`, `ref_singular_cycles.txt`; 10-30 s each). So at 65521 and at 43 the conclusion
     rests on elements computed by two engines. M40's own model mod 53 (second exporter) gives S_536 too (rerun).
   - The argument, read: an orbit of size a must be a sum of cycle lengths of every element (none is: transitive);
     a cycle of prime length q > n/2 has no other cycle length divisible by q, so a power is a q-cycle; transitive with a
     q-cycle, q > n/2, is primitive; primitive with a prime cycle q <= n - 3 contains A_n (Jordan); an odd element gives
     S_n. Geometric group: it is normal in the arithmetic one with quotient the Galois group of the constant field; if it
     were A_536, the Frobenius at every F_p-rational point of one prime would have the same sign; both signs occur at
     every prime. Correct.
   - Missing for ACCEPTED: the specialisation step written out with its hypotheses: a Frobenius at a maximal ideal
     (p, h0 - a, g0 - b, s0 - c) of Z[h0, g0, s0] where the fibre has full length 536 and the eliminant is squarefree
     lies in the Galois group over Q(h0, g0, s0) (the generic characteristic polynomial of the linear form is integral
     there and specialises to the fibre's). Standard (decomposition groups over an integrally closed base); the
     direction is the sound one (the group mod p is a lower bound for the group over Q), unlike a `[1]` mod p.
   - Consequences: irreducible, primitive (no intermediate cover, no block system, no fibrewise involution), no
     rational sheet (it would be a fixed point of the group), no deck transformation (N(S_535)/S_535 = 1): ACCEPTED given
     the group. K55's sign symmetry maps the fibre over P to the fibre over -P; it is no deck transformation: right.
2. **U8 is two loci: the escape locus D (vdim < 536) and the branch locus B (non-reduced fibres of degree 536)
   (T2).** **CLAIM (census mod 43, 47 on h0 = 1; samples).** The maps (35 %, 33 % of the points degenerate at 43, 47;
   D about 14/p, B about 0.8/p) are logs I read; `scaling_check_b.py` and `plane_candidates.py` reproduce. The six
   planes of D (M31's four; 5g0 = 12h0 with drop 3, 5g0 = 12s0 with drop 1) reproduce at 6 random points mod 65521
   each, and so do the non-members (M46's minors, g0 = -4h0, 8h0 + g0, M69's quadric cone). The seventh line of the
   maps (g0 = 40 h0 mod 43, 39 h0 mod 47) stays unidentified. B's degree was not measured (msolve died at 3 GB).
3. **D is a cone.** **CLAIM (mod p, 17 rays).** My control: through the 12 F_p-rational escape points of M68's random
   line mod 65521 that lie in h0 g0 s0 != 0 (six on the six planes, six on non-planar components) and the 5 escape
   points of M68's sample mod 1009, vdim stays below 536 at every lambda P tested (6 and 8 values of lambda;
   `review/ref_cone.txt`). At 65521 a chance return to D is negligible, so the components through those points are
   cones. But the drop is not constant along one ray: at (188, 436, 917) mod 1009 vdim is 534 at lambda = +-1 and 535
   at the six other lambda (M68's own `scaling_check.txt` shows the same). A second sheet escapes at P and -P only:
   a non-conical sub-locus of extra escape inside D (Errors 3).
4. **The hidden grading of the B-top forms.** Statement: the B-top layer of each of core[0..4] (B = (2, 4, 1, 3, 2) on
   (s1v, s2v, nr2, nr3, ni2)) is homogeneous for the weights (3, 1, 4, 2, 3) on the unknowns and 5 on h0, g0, s0; no
   grading makes the top two layers or the whole rows homogeneous. **ACCEPTED (exact).** My check on the supports:
   one weight per row on the top layer (33, 41, 24, 32, 50), two on layer 1 (for example 29 and 39 for core[0])
   (`review/ref_grading.txt`); M68's sympy and numeric checks rerun identical. The weights are 5B - (7, 19, 1, 13, 7),
   i.e. M68's mu-scaling combined with the B-homogeneity.
   - The reading "D is a cone because of the grading" is **heuristic**, not shown. The B-top system has weighted Bezout
     number 7 . 9 . 6 . 8 . 10 / 48 = 630 > 536: about 94 solutions lie at infinity at every parameter point, so an
     escape is a jump of the intersection multiplicity at infinity, which the lower layers can change; verdict 3's ray
     shows that they do on a sub-locus. M68 says the caveat itself ("that every escape is decided by them is not
     shown"); the R10 IDEAS entries dropped it (Errors 4).
5. **Degree of D on a random line: 187 distinct poles of the trace (T4).** **CLAIM (one line mod 65521).** Independent
   reconstruction from M68's 3040 stored samples (`review/ref_trace_recon.txt`, seconds): degrees (686, 681) fit all
   1672 samples not used; (685, 680) fits none; (687, 682) is singular; the fraction is reduced; 187 distinct poles, 15
   F_p-rational, the same values of t and the same factor degrees as M68's. Three of the 15 rational poles are the
   coordinate planes s0 = 0, h0 = 0, g0 = 0 (positive-dimensional fibres, outside the cover's domain). So D (in
   h0 g0 s0 != 0) meets the line in 184 points, 12 of them F_p-rational (Errors 2). The samples themselves are msolve
   values, checked here only through the fit.
6. **H and E_T are not in the ramification locus (T3).** 17 of the 18 H-points of M40's census mod 53 (the E_T point
   (1, 3, 39) among them) have a reduced fibre. **CLAIM (mod 53, 18 points).** Rerun: same verdicts. The reading (if H
   lay in the ramification locus all 18 would be non-reduced) is right.
7. **Reading against the question (Sec. "Reading", Recommendation).** U5 is not a monodromy question: right (U5 is the
   Galois action on the finite set of exceptional parameter points; the cover's group gives only K54's 1 - 1/e for an
   F_p-rational sheet over an F_p-point). "Nothing in the cover's geometry carries Z": **heuristic** (no mechanism, one
   E_T point tested). The recommendation not to launch is sound.

## Errors and overstatements

1. `PRIOR_ART.md` T1, Consequences: "no rational sheet (most Frobenius elements have no fixed point ...)": 63-70 % of
   them have one (its own table). Correct: transitivity excludes a rational sheet; about a third have no fixed point.
2. `PRIOR_ART.md` (2) and T4: "D is a cone of degree about 187", "15 are F_p-rational (about one per F_p-rational
   component, as for 14 components)": three of the 187 poles are the coordinate planes; D in h0 g0 s0 != 0 has degree
   184 on the line, with 12 rational points (verdict 5).
3. `PRIOR_ART.md` T2 ("534 where a second component passes"): at (188, 436, 917) mod 1009 the second escape occurs at
   +-P only, not along the ray; a conical component through P would give 534 on the whole ray (verdict 3).
4. `PRIOR_ART.md` (2) "Why D is a cone" and R10 IDEAS U8, U18 ("D is a cone because the top forms ... carry a hidden
   grading (exact)"): the grading is exact, the "because" is a hypothesis (verdict 4); corrected in IDEAS.
5. R10 IDEAS U8 "Neither D nor B carries Z (I28)": what was shown is verdict 6 (H's points mod 53, one E_T point); B is
   unmeasured. Rewritten as such.

## Graph changes

`swarm/sw facts check`: 0 errors (the old warning on 0e3b3ff8 only). New fact:
- 13abce5a "Monodromy of the stage-9 cover of (AX)(i) is S_536 (M68)" (side result, group "Q2 invariant jets";
  proved: exact, accepted in outline, verdict 1; depends on CORE10, msolve, python-flint; checked by Singular and M40's
  engine). It serves future briefs: no splitting of (i) by sheets, blocks or intermediate covers exists.
Not entered: U8's loci (verdicts 2-5, CLAIM, census-level; they serve censuses: K54), verdict 6 (a census observation;
attempts ledger), the container (dd5bb762, M70).

## Knowledge changes

- K54 (methods.md) rewritten (Scope's last sentence, Evidence, index line): the degenerate fibres at small primes are
  the escape cone D (about 14/p of the points; six rational planes) plus the branch locus B (about 0.8/p), a third of
  the points at p = 43, 47, negligible at 65521; the cover's group is S_536, so an F_p-point carries an F_p-rational
  stage-9 jet with probability 1 - 1/e (verdicts 1-3).
- `attempts.md`, (AX)(i): M68 line.
- `review_log.md`: section "Short referee of M68, M69, M73 (22 Nov)".

## Ideas and unexplained observations

- R10 IDEAS U8: state rewritten (explained at census level, with the grades of verdicts 1-6 and pointers here).
- R10 IDEAS U18: state rewritten (the grading exact; "a cone because of it" heuristic; the non-conical second escape
  of verdict 3 and the weighted Bezout gap 630 - 536 added as the reason).
- Not followed by M68 and not explained: the seventh line of the h0 = 1 maps (g0 = 40 h0 mod 43, 39 h0 mod 47), the
  bad primes 29 and 41 (U8 state).

## Open ends

- For ACCEPTED of verdict 1: the specialisation step written out (one paragraph).
- B's degree on a line (normJ by `line_degree.py ... both`, about 1-2 core-h) and D's components over Q: only if a
  census plan needs them (M68's residual brief in `MISSION.md`).
