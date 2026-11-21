Last updated 2026-11-21 14:32 by X39 (Codex)

# X39 result: derivative transfer, corrected closure, and its limits

Exploration finished. No FOUND and no proof of (AX)(i). No computation or cluster
request remains pending. The complete derivations, hypotheses and case table are
in `structure.md`. New hand arguments are unrefereed; no knowledge-graph status
is claimed to have changed.

## Established results and evidence

1. **The stage-10 fifth functional has an exact, factored line-transfer defect.**
   Its inverse x lift, with M63's scaling 2240hs, annihilates G,SH,SB,K and takes
   the value

       4300800 h^2 s^2 (5h+4s)(g-4h+4s)

   on X0 at stage 9. Consequently the first four functionals transfer as in the
   prior test, but all five transfer on either `5h+4s=0` or `g-4h+4s=0`, even
   when hgs!=0. The latter factor is `2a'(0)`: translation along the symmetry
   line is then tangent to the crossing condition to first order.
   **Evidence:** exact symbolic identity, `defect.py`, `runs/defect.txt`;
   independent Cartesian PDE check at rational backgrounds in
   `independent_admissible.py`, `runs/independent_admissible.txt`.

2. **A four-column canonical image makes the distinction between directions
   explicit.** Formula (CF) in `structure.md` Sec. 2 contains one low-jet scalar
   and a rational dependence on m=L-7. It is verified with the parameters and
   invariant low jet symbolic at every stage 9--19; the independent PDE engine
   verifies equality of image spaces at a rational background at stages 9--17.
   **Evidence:** exact finite-stage identities, `canonical.py`,
   `runs/canonical_corrected.txt`; independent point checks in the log above.
   The formula for arbitrary m remains a conjecture. Exhaustion of the full
   moving fibre beyond the established low stages also requires an argument.

3. **Conditional on (CF), the directional defect has rank at most one at every
   stage.** x/xx transfer everything exactly when
   `(5h+4s)(g-4h+4s)=0`; yy transfers everything exactly when `5h+4s=0`;
   yz/zz always transfer. This explains both the persistent X0 direction and
   why the jet-dependent Omega row is the one that fails.
   **Evidence:** complete hand proof, `structure.md` Sec. 3, unrefereed. The
   conclusions hold for the tested finite-stage model without an all-stage
   hypothesis. The factor 5h+4s changes transfer, not the original rank four.

4. **The prior six-generator observation needs a distinction.** Its weak span
   allows cancellation of lifts which individually fail to annihilate the
   fibre. At generic rational backgrounds the sum of individually admissible
   x/xx/yy/yz/zz lifts misses two dimensions at stage 11 and one at stages
   12--17. A hand witness proves a missing direction at every higher stage in
   the canonical model when `hgs(5h+4s)(g-4h+4s)!=0`.
   **Evidence:** two exact rational PDE engines for the finite counts;
   conditional hand proof in Sec. 4. This is not a proof of infinitely many
   independent nonlinear conditions.

5. **Mixed operators give a positive finite-generation result.** The operators

       Q=g d_xx+(g-4h+4s)d_yy,  R=(d_xx+d_yy)^2,  d_zz

   preserve the canonical tower. On `hgs(h-s)!=0`, its dual polynomial module
   is finite over the ring they generate; Noetherianity proves that the
   canonical annihilator tower is finitely generated. **Evidence:** complete
   conditional hand proof, Sec. 4a, unrefereed. This restores a valid module
   argument without asserting six generators. An exact model experiment
   through stage 30 finds 14 seeds for these operators, or 12 with yz added,
   all in stages 9--12. These numbers are **CLAIMs beyond the tested degrees**,
   not certified global minima: `model_generators.py`, `runs/model_generators.txt`.

6. **On s=0, hg Omega0!=0, the canonical specialization has three minimal
   generators**, at stages 7,9,11, when earlier stages are admitted. They are
   the three explicit dual polynomials (G0) in Sec. 4b. **Evidence:** complete
   hand proof for the specialized model, conditional for the full PDE tower;
   finite-stage specialization follows from the symbolic checks. The prior
   "five at stage 9 plus one at stage 11" was not a globally minimal count.

7. **The nonlinear line constraints do close abstractly away from the crossing.**
   On M25's regular twelve-dimensional rational-flow chart, the ideal generated
   by all constraints and all flow derivatives is Noetherian and invariant.
   It has a finite constraint system preserved by the flow. **Evidence:**
   complete hand proof, Sec. 7, unrefereed. This gives no explicit order bound
   and excludes a=0, precisely where AX is needed. The axis count remains
   heuristic; it is not an impossibility theorem for every finite axis model.

## What this says about the structure

- **Which are derivatives:** all raw stage-10 invariant rows are x derivatives
  of raw stage-9 rows. Four reduced functionals are generically derivatives of
  reduced stage-9 functionals; the fifth also is on the two planes above.
  Along the axis, the full obstruction is M63's odd stage-9 linearized system
  evaluated on the re-centring vector. zz and yz preserve the canonical frozen
  annihilators, with yz also involving a transverse derivative.
- **Whether it closes:** simple admissible pure derivatives fail, while a
  specific mixed-operator ring gives conditional finite generation on
  hgs(h-s)!=0. On regular line points, finite nonlinear invariant-ideal closure
  exists abstractly. Neither statement proves nonlinear closure at the
  singular crossing. The frozen, moving, and nonlinear questions are distinct.
- **What AX(i) becomes:** the four ambient line derivatives plus the remaining
  fifth function give M63's common-zero problem on hgs!=0, with fibre choices
  quantified. Translation is generally not a flow on the crossing cover, since
  a'(0)!=0. The finite Fuchsian formulation is equivalent to AX within the
  chosen real or complex field; a formulation restricted to full formal L13
  solutions is only implied by finite AX without an extension theorem.
- **Why this does not decide stage 10:** even one genuine constraint generator
  can produce arbitrarily delayed inconsistency: t'=1, t^N=0 passes N-1
  derivatives at zero and fails the Nth. Sec. 8 proves this counterexample.
  The prior inference from generator count to formal integrability is invalid.
  The observed exceptional-parameter repair at stage 10 remains unexplained.

## Failed routes, open ends, and next useful work

- The first guessed canonical form fits stages 9--10 but fails at stage 11.
  Its missing term led to the corrected formula; `runs/canonical.txt` records
  the failure. Neither a dimension count nor two adjacent stages suffice.
- Prove (CF) with m symbolic, then separately prove the fibre exhaustion
  induction. This is the most direct way to turn the conditional structural
  results into all-stage PDE statements.
- Compute a finite presentation over the mixed-operator ring, with a degree
  bound. The model experiment supplies candidate seed degrees and a small
  reproducible linear-algebra tool; it does not supply the bound.
- Understand the meaning of 5h+4s and the exceptional h=s locus of the finite-ring
  proof. Original rank-changing loci h=0 and s=Omega0=0 require the full fibre
  to be rebuilt; this work did not do that.
- Construct a moving connection off a=0 and compare total derivatives of the
  affine obstruction classes. That is the missing bridge to nonlinear closure.
  The first-integral and Fuchsian arguments currently restate rather than solve
  the all-parameter common-zero problem. No real sign argument was found.
- The tangent-cone side question was not computed; it remains local to the
  symmetric family and would not exclude remote components.

No plane/line eliminations, cluster work, installations, or network access were
used. All new artifacts are under `swarm/X39/`.

## Reproduction

Run from the repository root, sequentially through `swarm/sw run X39`:

    swarm/X39/defect.py
    swarm/X39/check_admissible.py 17
    swarm/X39/canonical.py 19
    swarm/X39/independent_admissible.py 2 3 5 17
    swarm/X39/independent_admissible.py 2 12 -1 17
    swarm/X39/independent_admissible.py 4 3 -5 17
    swarm/X39/independent_admissible.py 2 3 0 17
    swarm/X39/model_generators.py 30

The scripts distinguish polynomial identities, rational-background tests and
abstract-model computations. Rational backgrounds satisfy the equations through
level 4; they are not asserted to extend to stage 9. `runs/manifest.txt` records
artifact sizes and hashes. The final sync commits the deliverables and evidence.
