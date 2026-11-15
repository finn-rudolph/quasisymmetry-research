# X4 notes

Status: COMPLETE. All runs ended; final result is `result.md`. No FOUND.

## Final summary
- PROVED: the twisted non-Killing M14 Riccati MHS branch is exactly
  B=A e_phi+A alpha r(phi+k log r+ell)e_z, with u=-curl B and C=A^2 alpha k,D=0.
  Eight-dimensional B family including Euclidean motions; local, z-symmetric,
  multivalued angularly, no compact pressure tori. `force_balance.md` E/R.
- PROVED: explicit regular (p,B^2,|grad p|^2) inverse chart, all orders.
  `chart_seed.md`, symbolic `check_chart.py`; independently normalized/checked by X5.
- EXACT MOD-P CLAIM: stable full/B tangent dimensions11/10, one Killing-breaking
  direction, through M14. Two mixed drift directions pass second order but BOTH
  fail the exhaustive cubic audit at M10 at primes16777213 and4194301. All high
  first-order choices and all second-order lifts are included after exact-symmetry
  quotient. `tangent.md`, `cubic_audit.md`, `runs/summary.json`.
- Independent checks pass, including cubic evaluation versus degree-ten interpolation.
  X5's separate real chart/AD audit agrees qualitatively. No real rigidity theorem.
- Remaining: characteristic-zero cubic certificate, reduced-germ rigidity, other
  parameter strata/global tori. No further runs are pending. The historical rounds
  below retain the reasoning, discarded interpretations, and evidence progression.

Read the protocol, search instructions, mission, all four M14 background documents,
the M8/M9/M14 referee sections, and M14's family generator. No previous X4 work exists.

## Scope and decisions
- Only write in `swarm/X4/`; Python only through `swarm/sw run X4`; no network or packages.
- Task 1 first: exact force balance for the fixed M14 strong-QS pair, including the most general amplitude.
- The intended MHS setting has pressure constant on the common u/n surfaces. I will distinguish this
  hypothesis from an arbitrary pressure with u(p) nonzero, rather than silently infer it.
- No heavy run is currently active. No numerical statement has been promoted to a lemma.

## Round 1 derivation (in progress, not yet a lemma)
Let q=g/h, c=G/h, j=-b/h, psi=z+int F ds-int q dt. In coordinates (s,t,psi),
u=d_s, n=d_t and n-flat=dt+c(t) ds+q(t) dpsi. Every nonzero amplitude respecting
div B=0 and u(|B|)=0 is beta=Phi(psi)/j(t).
The force one-form is

    (J x B)-flat = beta (beta c)_t ds + beta ((beta q)_t-beta_psi) dpsi.

For p=p(psi), its ds component forces G=k b, k constant. Define H=1/j^2 and
R=(q/j)'/j. The remaining condition is p'=Phi^2 R-Phi Phi' H. If H varies,
Phi'/Phi=lambda constant and R=lambda H+mu, p'=mu Phi^2. Next: combine with
the three Riccati-family flatness ODEs; handle degenerate branches explicitly.

## Next steps
1. Complete classification of twisted G=k b branch (strong evidence it forces b,G constant).
2. Build exact Cartesian jets of Lemma E at r=1,phi=z=0, A=alpha=k=1, ell=-3/4.
3. Compute M14 F1 tangent kernel at THIS equilibrium point; augment by general amplitude variation,
   div B=0, u(beta)=0, curl(force)=0 and u(force)=0. This permits varying profiles, not only C=const,D=0.

## Round 2 notable result (proved)
`force_balance.md` Lemma E: B=A e_phi+A alpha r(phi+k log r+ell)e_z,
p=A^2[alpha z-log r-alpha^2 r^2(phi+k log r+ell)^2/2] is exact strong-QS MHS,
u=-curl B non-Killing, J.B=-A^2 alpha k!=0 and B(|B|^2)!=0 away from L=0.
It comes from b,G constant, h g'=alpha, F'=alpha F^2 in M14.
It is z-independent but angularly multivalued; p_z!=0 excludes compact pressure tori.
This is a BASE POINT, not FOUND. Symbolic checker: check_explicit.py.

## Round 3
- Lemma R (complete written proof, force_balance.md): the twisted non-Killing G=k b branch
  forces b,G constant, h g'=a, F'=a F^2 and Phi constant. All such fields are Lemma E;
  eight-dimensional local B family including Euclidean motions.
- `mhs_tangent.py`: F1 followed by general amplitude, div B, u(beta), curl(force), u(force).
  Two-stage linear elimination permits varying profiles and is not restricted to constant C,D.
- `check_tangent.py`: derivative checked against exact degree-five epsilon interpolation;
  imported F1 derivative checked independently; field/u scalings and six Euclidean motions pass.
- M6: low pair+amplitude tangent 32, B tangent31, symmetry-breaking22 (L4; underresolved).
- M10: low pair+amplitude tangent11, B tangent10, symmetry-breaking1 (L5, p67108859).
  Logs and compressed kernels in runs/. The M10 run finished normally (~49 s).
- Next: M12 and second prime, then determine whether any surviving mode extends to second order.
  Update before long run: preparing M12, 3600 s cap, default 3 GB; output runs/tangent_M12_p67108859.txt.

## Round 4
- M12 completed (~185 s): low full tangent11, B tangent10, breaking1, same as M10.
  F1 low tangent21 versus26 at M10. A single symmetry-breaking MHS direction survives.
- `chart_seed.md` (proved) gives an explicit all-orders inverse (p,B^2,|grad p|^2) chart.
  At the base its forward Jacobian is -975/256, u(|grad p|^2)=325/128, so it is REGULAR.
  `check_chart.py` substitutes into all L5 chart equations symbolically: all identically zero.
  This is a chart coincidence locus with non-Killing u but z-independent B; not a toroidal result.
- Both M12 and the chart checker finished. Next long run: M12 at p33554393, same caps/output discipline.
- Then second-order solve for the surviving mode, taking account of the high-degree kernel ambiguity.
- Second-prime M12 finished (~191 s): EVERY dimension agrees (full low11, B10, breaking1,
  F1 low21, full high kernel36). Next run: second_order.py 12 5 breaking at p33554393,
  SW_TIMEOUT=3600, default 3 GB; log runs/second_M12_p33554393.txt.
- That second-order run finished (~137 s): selected breaking column25 extends in F1 but NOT
  in full MHS (rank H=498). This alone is only a fixed-lift negative result.
- `inspect_tangent.py` shows all surviving B variations are z-linear (rank of z terms4,
  no z^2 terms through degree5). `drift.py` identifies the one intrinsic modulation as
  A'(z), with alpha'=k'=0; other z terms are axis/rotation gauges. Exact mod33554393.
- Next: batch all low-low and low-junk Hessian products, to determine whether the obstruction
  is a pure square of the breaking coordinate and whether high-degree lift choices matter.
  Preparing batch_obstruction.py M12 at p33554393 (3600 s, 3 GB, output in runs/).
- Ran the cheaper M10 complete Hessian batch first (p67108859, finished ~98 s):
  319 low-low/low-junk products, F1 obstruction0, full obstruction rowspace rank1,
  independent of ALL23 high-jet lift directions, but low quadratic rank2, NOT a pure square.
  Thus the fixed-lift failure does NOT yet exclude the breaking direction; factorization next.
  Now preparing M12 batch at p33554393, same 3600 s/3 GB caps.
- M12 batch finished (~237 s): still one rank2 drift quadratic, all25 high-lift choices irrelevant.
  In both tested fields this quadratic is anisotropic; over an algebraic closure it has two lines.
  Rational coefficients/signature are NOT yet known: two-prime CRT reconstruction is only a guess.
- The orchestrator installed python-flint (bulletin19:40). X4 installed nothing. Added local
  `finite_linalg.py` wrappers to make further exact primes practical; validating against old RREF.
- Next: third-prime M10 tangent/Hessian, then CRT verification. Do not claim real positivity or
  nonexistence from finite-field anisotropy. Current runs all finished; next cap3600 s, default3 GB.
- Third prime16777213 reproduces M10 dimensions and the rank2 quadratic (all runs finished).
  Here the drift quadratic SPLITS. Three-prime CRT independently retains the same rational guess:
  963926 lambda^2 - 4874415 lambda omega - 1598350 omega^2. It is INDEFINITE over R,
  so earlier finite-field anisotropy is NOT a real obstruction. This is still reconstruction, not proof.
- Next: M14 at the split prime16777213, then choose a nonzero drift on that quadratic cone
  and attempt second/higher-order lifting. Long-run cap3600 s, 3 GB, runs/ files.
- M14,p16777213 tangent finished (~79 s): full low11/B10/breaking1 unchanged; F1 low21;
  high full kernel38. Preparing `second_order.py 14 5 cone0` at this split prime,
  selecting lambda=1 and a root of the reconstructed quadratic (valid at this prime).
  cap3600 s, default3 GB; runs/second_M14_p16777213_cone0.txt.
- POSITIVE formal result: M14 cone0 (lambda=1,omega=4539082 mod16777213) extends through
  epsilon^2 in the FULL MHS+strong-QS system. All coefficients at epsilon^0/1/2 checked zero;
  the nonzero lambda breaks every Killing symmetry to first order. Saved exact jets in
  runs/second_M14_p16777213_cone0.npz. Run finished (~82 s).
- Next long run: `higher_order.py 14 5 cone0` at this prime, permitting ALL kernel changes
  to the preceding correction. It tries epsilon orders3..5, with full reevaluation after each.
  cap3600 s, default3 GB, log runs/higher_M14_p16777213_cone0.txt.
- Higher run finished (~94 s): cone0 at M14 FAILS at epsilon^3, even allowing ANY change
  of the second-order lift (all38 kernel directions). This is a fixed-FIRST-order-vector
  statement, not yet exclusion of all symmetric admixtures or high first-order lift choices.
- Next: locate the cubic obstruction at M10, then audit first-order nuisance choices
  (known family/gauge tangents and high-jet kernel). Second-prime replication remains pending.
- M10 cone0 also passes second and fails third (all changes of second-order lift allowed).
  Both runs finished (~9 s and19 s). Prepared `cubic_audit.py`: remove eight genuine equation
  symmetry directions, retain the k modulus and all high first-order lifts; interpolate cubic
  k-dependence and verify affine high dependence by explicit degree bounds and low-jet alignment.
  Next long run M10,p16777213,cone0; cap3600 s, 3 GB; output runs/cubic_audit_M10_p16777213_cone0.txt.
- Cubic audit cone0 PASSED as an EXCLUSION (exact mod16777213): all23 high first-order
  lift choices drop out; the remaining k-modulus compatibility ideal has constant gcd.
  Eight true equation symmetries plus k plus high kernel cover all32 nuisance directions.
  Hence no cone0 cubic extension in this gauge-fixed finite-field problem. Proof of the
  exhaustive polynomial audit and scope: cubic_audit.md. Run finished (~68 s).
- Next sequential queue `repeat_cubic.sh`: other root at p16777213, then tangent and BOTH
  roots at second split prime4194301. One process at a time, timeout3600 each, 3 GB;
  outputs runs/{second,cubic_audit,tangent}_*.txt, overall runs/repeat_cubic.txt.
- Other root cone1 at p16777213 also passes second order and fails the COMPLETE cubic audit:
  high dependence zero, k-ideal gcd1, same coverage. Both roots now excluded in this finite field.
  Queue remains active, proceeding to both roots at p4194301; do not end turn until it finishes.
- Read X5/result.md: independent normalized chart has exactly the same two extra tangent
  directions, indefinite quadratic, and nonzero cubic quotient at both real roots (float AD,
  all listed freedoms, 1e-13 controls). This is an independent cross-check, not a real proof.
- FINAL queue completed normally: both roots at p4194301 reproduce all cubic-audit
  conclusions. `summarize.py` verifies all four cases, saved runs/summary.json/txt.
  No live computation remains. result.md written; final sync follows.
