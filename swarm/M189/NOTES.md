STATUS 00:36 | now: finished; result.md final | since last: self-referee pass over proof.md, §5.5 wording fixed and its consequence for X157 stated with scope | next: none (awaiting referee)

# M189 notes

Deadline 03:27 EST (launch 23:27, 4 h). Inbox empty at 23:55, 00:12 and 00:30.

## Done

- **first_test.md** (referee verdict, internally checked). The analytic last step of BRIEF_NOTES §3(c) is correct
  after three repairs. §3(a) is right only for proofs made of local jet identities; closure at P5 is open; no claim
  about all methods follows. No circular use of 9bf982ee: X154 item 1 rests on 5a3f3149 and the Cartan identity;
  M180 item 6 (proof §4) does not invoke 9bf982ee, though M180 Theorem A does.
- **proof.md** (CLAIM, complete written proof).
  - Theorem A: analytic B, circular axis => [R,B]=0, K=±R on U, all tori of revolution, (M,N)=±(1,0), h=0.
  - Theorem B: resonant branch without a circle hypothesis. (i) a=0 on an interval <=> (ii) G=B.grad F=0 <=>
    (iii) a=0 everywhere <=> (iv) dF^dG=0. Then b018fce0 on the whole filling.
  - Lemma F: K-R flat on a circular axis (X154 item 1 re-proved; ending by three explicit coefficients (F5)).
  - Outside inputs: only 5a3f3149 and b018fce0.
  - §5: what analyticity gives toward circularity (5.1-5.7). Nothing shortens the level-six algebra with zero
    remainder (group 3). But §5.2: h != 0 forces all lines closed; so with one non-closed line h = 0, H = 0 and
    X162 links 7-11 drop (about 77 of group 4's 82 pages, see the page-count item below). In ranks 0 and 1,
    h = 0 always.
  - Corollary D: analytic field with [R,B]=0 and dF^dG not identically 0: every compact QS torus is a torus of
    revolution (no filling, no density hypothesis). Corollary E: filling near the axis in a larger analytic
    domain => every QS torus anywhere is a torus of revolution.
  - Lemma F needs no density hypothesis: Bh = 0 on all of U (on resonant bands h = 0 directly).
- **checks/check_formal.py** -> check_formal.txt: 23 exact identities, PASS, exit 0, a few seconds, 1 GB.
  Command: `SW_MEM_GB=1 SW_THREADS=1 swarm/sw run M189 swarm/M189/checks/check_formal.py`.
  (First run had a sign slip in my statement of the cross-derivative identity; fixed, the mathematics was right.)
- **checks/check_generic.py** -> check_generic.txt: 12 identities, PASS, exit 0, 5 s. (F4) for m <= 6 with generic
  higher-order terms. Two earlier slower forms were stopped by time limits (sympy series; then truncation degree
  m+3 passed m <= 4 in 100 s). The committed form truncates at degree m+1.
- **checks/check_system.py** -> check_system.txt: PASS, exit 0, 72 s. Whole induction step of Lemma F as one linear
  system (no hand reduction), exact RREF over Q(i), m = 2..5, 8 parameter cases x 4 modes; m = 1 Steps 1-3.
  An earlier form using sympy nullspace was stopped at 540 s after m <= 3 (not a result).
- Page counts: link 6 (X151, X153) cites X87 zeros.md/poles.md (counted in overview group 4), and none of X152,
  X159, X160, X161, X165, X158 except one "compare". So with a non-closed line about 77 of group 4's 82 pages
  drop, plus X151 quartic.md. Text search only; proofs not re-read for hidden dependence.
- Observation: during one run `swarm/sw` printed "line 425: syntax error" after its timeout message; the script
  seems to have been edited while running. Not touched.

## Key ideas (for a fresh agent)

- M180 item 6 is replaced by: dF^dG=0 near the axis makes F along a field line solve a scalar autonomous ODE, so
  monotone or constant; Poincaré recurrence on the torus forces constant; so G=0.
- After [R,B]=0: K and R both lie in ker dF ∩ ker dG on a dense open set, so K∥R; div-free gives a constant
  factor on orbits; periods give ±1.
- Hess Psi(b,b) != 0 on the axis <=> dF^dG != 0 on the axis; then K = ±(T/2π) grad F x grad G is analytic.

## State at the end

All three exact checks finished with PASS. No run is pending and there is no cluster request. result.md is final.
A fresh agent would start from result.md "Not pursued, and next steps".

## Dead ends / not done

- No reduction of the level-six (P6) test with zero remainder (overview group 3) found. Tried: K as a solution of
  the overdetermined linear system [K,B]=0, L_K B^flat=0, div K=0 (prolongation leads back to the near-axis rows);
  the K-averaged metric and its volume excess (K is Killing iff the averaged metric has the Euclidean volume; no
  equation controls the excess); K = A (grad F x grad G)/(B . grad F x grad G) as an explicit analytic field
  (a reformulation, equivalent to M180's identities); intrinsic Killing property of K on each torus
  (equivalent to K|grad Psi| = 0, the known area condition).
- No soft exclusion of a nonzero defect when all lines close (it is consistent with (B, B^flat, volume);
  flatness of the metric must enter).
- §5.5 now has a complete proof (flat dPsi along a curve => flat return displacement => Łojasiewicz gives a curve
  of fixed points => integer transform on an interval => bounded periods contradict the flat speed, unless
  resonant). It shows the flat residual minimum of X157 is empty for analytic fields, but saves no pages there:
  X157's slice argument does not depend on the order of the minimum (X157 REVIEW line 107). X157 read in
  constant.md §§1-2 and the referee's summary only.
- 00:35 self-referee pass over proof.md after the late §5.5 change: every step of §§1-5 re-derived by hand
  (identities (1.0)-(1.5), Theorem B, (F4), (F5) coefficients, Theorem A Steps 1-5, Corollary D, 5.2-5.5). No
  error found; two wording fixes in §5.5 (sign convention of E, the last line now cites Theorem B(i)).
