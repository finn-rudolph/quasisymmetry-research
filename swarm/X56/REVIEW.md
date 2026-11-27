Last updated 2026-11-27 16:24 by the referee of X56 (Claude Opus 5.5)

# X56 review: prior-art check of R11 I112 (no lane launched)

A short referee (`rules/REFEREE.md`, last paragraph of "Referee (when a lane has ended)"). The user decided not to
launch a lane. Refereed: `QUESTION.md`, `PRIOR_ART.md`, `prior/` (`corner_probe.py`, `graph.txt`,
`thick_unfinished.txt`) and the held brief `MISSION.md`.

Every computation went through `swarm/sw run X56` on cores 4-7. My script and logs are in `review/`:
- `ref_rerun.txt`: the check's own test, rerun;
- `ref_x56.py`, `ref_x56.txt`: my independent re-derivation. It uses the same exporter (model J) but none of X56's
  code: its own term filter and sympy for the substitutions, its own level-8 quotient, and kernel charts in msolve and
  Singular instead of X56's minors.

**Summary.**
- **The main finding stands.** Every ordinary Cramer circuit for I112's target s^m g_1^k has a determinant divisible
  by s. The proof is three lines and correct (ACCEPTED, verdict 3). It also holds for the raw rows without the
  quotient: I verified the s = 0 graph there (verdict 2).
- **The check's computations reproduce exactly.** The corner Jacobian is confirmed by a second engine and a different
  method, exactly over Q (verdict 4).
- **I112 is dead in its letter.** A Cramer determinant can never be a unit at the origin.
- **Its substance is open.** The open question is whether the determinant is h^a s^b times a unit at the origin. That
  is what I112's own line test measured and what the held brief asks for (Errors 1).
- **The recommendation is right.** Do not launch I112 as posed.

## Verdicts

Notation: I is the ideal of model J's stage-10 rows in Q[h, s][g_1, jets]. That means M48's 76 raw rows from
`j48.build_raw(10, sym, sym, 0)`, or the 74 rows that remain after X49's level-8 quotient and the two constant
pivots. "Graph" means the family
- s = 0, k3v0 = -g_1/12 - h^3/3;
- every other lower normal 0 (and, in raw coordinates, k8v1 = k8v6 = 0, k8v0 free);
- h, g_1, k4v0, ..., k7v0 free.

1. **The inputs** (`PRIOR_ART.md`, "Cheapest decisive first test", para 2): 76 raw rows over Q, the decomposition
   F = F_low + aY + dT row by row, two constant pivots, 74 rows with 40027 terms. **ACCEPTED (exact over Q, relative
   to model J).**
   - The rerun is identical in 5.9 s (`review/ref_rerun.txt`), including all three Singular script hashes.
   - My own decomposition gives the same structure: each row is linear in k8v0, k8v1, k8v6, the k8v0 coefficient is
     divisible by s, the k8v1 coefficient equals -(2h + s) a, and the k8v6 coefficient minus a beta is divisible by h.
   - My own pivot search finds the Y-pivot rows {56, 71} and the T-pivot rows {54, 57, 69, 72}. With 56 and 54 it
     leaves 74 rows (`review/ref_x56.txt`).
   - This is X49's quotient (`swarm/X49/REVIEW.md` verdict 2).

2. **The s = 0 graph** (para 2): every quotient row vanishes identically on the graph, and the corner point
   (h = s = 0, g_1 = 1, k3v0 = -1/12) is a zero. **ACCEPTED (exact over Q, relative to model J).**
   - Rerun identical.
   - Independently, in raw coordinates and without the quotient: all 76 raw rows vanish identically on the raw graph,
     with h, g_1 and k4v0, ..., k8v0 symbolic. I filtered the terms myself and expanded with sympy; 2609 terms
     survive.
   - The fault injections are all caught: k8v1 = 1 leaves 6 nonzero rows (as in X49 REVIEW verdict 1), a shift of
     k3v0 by 1/1000 leaves 76, and s = t leaves 76.
   - What is new: the identity itself is known (X49 REVIEW verdict 2, in 24 quotient coordinates; the note of fact
     0e37d935). The raw form is new: it makes verdict 3 hold for raw circuits without the quotient.

3. **The obstruction** (para 1; `MISSION.md` l. 5).
   - **Statement.** If d is in Q[h, s] and d g_1^k is in I for some k >= 0, then s divides d. In particular, s
     divides det M for every Cramer circuit for a target s^m g_1^k, with m, k >= 0, any support and any square minor
     M = A[R, C] over Q[h, s], provided the adjugate identity holds on every row. That includes X47's form, where the
     omitted rows are verified by left relations.
   - **Proof (read and re-derived).** Write tau = s^m e for the target's coefficient vector. Then
     A_C adj(M) tau_R = d tau gives s^m (A_C adj(M) e_R - d e) = 0 in a free Q[h, s]-module, so
     A_C adj(M) e_R = d e, that is, d g_1^k is in I. The substitution "graph" is a ring map that kills I by verdict 2.
     It sends d g_1^k to d(h, 0) g_1^k in Q[h, g_1, k4v0, ...], so d(h, 0) = 0.
   - **Grade.** **ACCEPTED (proved; relative to model J through verdict 2).**
   - **Scope.**
     - It covers circuits on lines through the origin: there d vanishes at lambda = 0.
     - It does not cover columns modified by guard divisions on the torus, nor general certificates
       u (h s g_1)^N in I.
     - Its clean form is (I : g_1^oo) ∩ Q[h, s] ⊆ (s). A guard of g_1 alone can never clear the corner. Cramer's rule
       turns a parameter power in the target into no guard at all.

4. **The corner Jacobian** (para 2): at h = s = 0, along the graph, the Jacobian of the 74 rows in (s, 15 normals)
   has rank 16 with g_1 inverted, over Q and mod 65521 and 65519. **ACCEPTED (exact over Q, and at 65521, 65519).**
   - **Code read.** The pivots are c g_1^j with c a unit at both primes. Each step multiplies a row by such a unit,
     divides by a common g_1^power (exact) and by a rational p-unit. That is sound once g_1 is inverted. Rerun
     identical.
   - **Independent re-derivation.** I built my own quotient and the 74 x 16 Jacobian on the corner fibre. Its entries
     involve only g_1 and k4v0..k7v0, and 70 of its rows are nonzero. I then ran the 16 kernel charts
     {J v = 0, v_c = 1, g_1 ig = 1}. All are UNIT in msolve in characteristic 0, at 65521 and at 65519, and in
     Singular std over Q, which is the exact leg (0.1-121 s per chart; `review/ref_x56.txt`).
   - **Meaning.** The graph has dimension 6 = 22 - 16. So near every point of the graph over h = s = 0 with
     g_1 != 0, the zero set is the graph, and s = 0 there. This holds over any field of characteristic 0 (analytically) or above these
     primes (henselian).
   - **What is new.** Characteristic 0 and 65519; X49 had 65521.
   - **Not shown.** That the face at h = s = 0 over Q is only the sheet (X49: at 65521). Nothing about poles or
     g_1 -> 0.

5. **The thickening probe** (`prior/thick_unfinished.txt`): a standard basis modulo (h, s)^3 stopped at the 220 s
   cap. The check reports it as unfinished, which is correct. No result, no grade. The check also says why even an
   answer would not settle the corner: only finite raw coordinates.

6. **The characteristic-zero test** ("Expected failure mode", para 3). Let E = (I : (h s g_1)^oo) ∩ Q[h, s]. Then V(E)
   is the closure of the projection of piece A, and an element u of E with u(0, 0) != 0 exists exactly when the
   origin is off that closure. **ACCEPTED (textbook).**
   - `swarm/sw stacks check` resolves both tags, and their statements are as quoted. 056A gives the scheme-theoretic
     image of Spec B -> Spec A as Spec(A/ker). Part (4) of 01R8 gives the density of the image in it. The
     identification of the kernel with the contraction of the saturation (Rabinowitsch) is standard.
   - Sharpening (Errors 2): piece A is empty over the algebraic closure of Q if and only if 1 is in E.
   - By the Nullstellensatz, (AX0)(i) as a whole is equivalent to (s g_1)^N in I for some N. Piece B (23824c47)
     being proved, this is piece A. So the h in the brief's guard is allowed but not needed.

7. **What remains for Theorem A0, and the lift** ("What remains for Theorem A0"). **Accepted in outline.** I checked
   the two logical claims:
   - If u(0, 0) != 0, then D = u = 0 is finite on every component of D = 0 through the origin, and components that
     miss the origin are untouched.
   - Take u in Z_(p)[h, s] with u(0, 0) a p-unit. It excludes every zero with h s g_1 != 0 and v(h), v(s) > 0 at a
     place above p, whatever the valuations of the jets and of g_1.

   Costs and odds are heuristic. The quoted M108 estimate (about 10 %, thousands of cluster core-hours,
   `swarm/M108/PRIOR_ART.md` Sec. 7) is quoted correctly.

8. **The summary of earlier attempts.** Accurate. Spot checks:
   - M108 Sec. 3: deg det M >= 2600 on h = 3, and C_V, C_13 and s = -h lie in every determinant tried;
   - R11 U46: 10 + 30 centres of rank 13 of 14 with an s-tangent;
   - X47: a 1769-square minor with 77 left relations;
   - M106: the complementary charts and h = 0 decided mod two primes.

9. **The recommendation:** do not launch I112 as posed; hold a gated brief for a guard-cleared certificate.
   **Agreed.** The held brief (`MISSION.md`) is sound as a gated target. Its gate measures a concrete candidate before
   any reconstruction, and it does not repeat X47's circuit, M108's supports or X49's raw lift. The odds (10-20 % for
   a corner certificate) are heuristic.

## Errors and overstatements

1. `MISSION.md` l. 5, "The I112 determinant as proposed is algebraically impossible", and `PRIOR_ART.md`, "This exact
   argument replaces a point lift and sampled line orders". Both are true of I112's letter: a Cramer determinant
   u(h, s) with u(0, 0) != 0.
   - But I112's own first test compared the determinant's lambda-order at 0 with "the order forced by s". What X56
     shows is that this order sits in the determinant, not in the target.
   - The guard-stripped reading is still open: det = h^a s^b u with u(0, 0) != 0. For it, the line test is still the
     cheapest first test. Read a and b on generic lines s = c and h = c; then u(0, 0) != 0 exactly when the order at
     the origin on a generic line through it equals a + b.
   - Minor. The brief's step 1 keeps lines for measurement.
2. `PRIOR_ART.md`, "A guarded certificate u(h,s)(hsg_1)^N in I with u(0,0) != 0 could still exist". This understates
   it.
   - With piece A `[1]` mod two primes (ec049f39, 43c16443, CLAIM), a certificate with u = 1 is expected to exist,
     since 1 is in E exactly when piece A is empty.
   - The risk is the certificate's size and support, not its existence (verdict 6). Minor.
3. `PRIOR_ART.md` cites M108's measurements (C_V, C_13, s = -h, degree >= 2600) without saying that M108's check is
   unrefereed (R11 I106). Minor.
4. Bulletin, 11-27 15:52: "Rank 16 on the guarded graph is confirmed". The rank over Q was a new, internal run at
   that point; it is now checked (verdict 4). Minor.

No error affects a conclusion.

## Graph changes

- **New fact c1729b41, "The s = 0 graph forces s into every (AX0)(i) Cramer determinant (X56)"**: a side result in
  group (AX0)(i), with parts (a) the graph identity on the raw rows and the quotient, (b) the corner Jacobian over Q
  and at the two primes, and (c) s | d for every d in (I : g_1^oo) ∩ Q[h, s], hence for every Cramer determinant for
  s^m g_1^k.
  - One evidence entry: exact, ACCEPTED (verdicts 2-4). It depends on X29's exporter with M34's driver, M48's core
    (j48), python-flint and Singular, and is checked by sympy and msolve.
  - Its body points to ea4faafd, 6957894c and 0e37d935.
- No other fact changes. I112's letter was never a fact. The facts on piece A over Q (6957894c) and on the lift's
  corner strata (0e37d935, 3618a90b) keep their statements and evidence.
- `swarm/sw facts check` passes.

## Knowledge changes

- **K67** (`methods.md`), the bullet "Cramer circuits without expansion": rewritten. It now says what such a circuit
  cannot do: its determinant lies in (I : g_1^oo) ∩ Q[h, s], so it vanishes on the projection of every zero family
  with g_1 != 0. At (AX0)(i)'s corner the s = 0 graph forces s, whatever the support or target power. The remedy is
  to strip certified guard powers and test the rest. The Evidence line and the index line say the same.
- **`attempts.md`**, section (AX0)(i): a new line for X56, and the closing paragraph rewritten (I112 dead as posed;
  the guard-cleared corner certificate held).
- **`review_log.md`**: a section for this review.

## Ideas and unexplained observations

- **I112**: state set to "did not work as posed (X56, refereed)". The guard-stripped version is held by the user's
  decision, and the entry carries its cheapest first test (Errors 1). Not to be carried over unless piece A over Q is
  taken up again.
- **U46** (rank 13 of 14 with an s-tangent at the 40 centres): untouched. The check did not resume the corner centres.
- No new entries. The held brief is the replacement and lives in `MISSION.md`.

## Open ends

- **The held lane** (`MISSION.md`): a guard-cleared corner certificate. If it is reopened, first run the line test of
  Errors 1 on one raw circuit (mod p, point-lift support at h = 3; its cost for the 76 raw rows is unmeasured).
  It decides whether that circuit's stripped determinant is a unit at the origin before any exact work.
- **The face at h = s = 0 over Q** (the residue ideal with g_1 inverted equals the sheet). It is exact only at 65521
  (X49). With verdict 4 it would give the characteristic-0 counterpart of 0e37d935 (C1): no piece-A zero with bounded
  quotient coordinates and g_1 a unit approaches the corner. It is only needed if a characteristic-0 corner argument
  is pursued.
- M108's prior-art check is still unrefereed. It matters only if I106 is reopened.

## Usage

Workstation, cores 4-7, 15:56-16:24, about 28 min. About 17 CPU-minutes:
- the probe rerun, 6 s;
- the raw graph check, 13 s;
- the Jacobian re-derivation twice: 6 min, then 10 min with the Singular-over-Q leg.

Peak under 0.5 GB. No cluster job.
