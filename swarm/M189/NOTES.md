STATUS 00:12 | now: last review pass of proof.md §5, then final result.md | since last: Lemma F made unconditional; Corollaries D (no density hypothesis) and E; §5.2: one non-closed line => defect zero => X162 links 7-11 (82 pages) not needed; second exact check check_generic.py PASS | next: final sync by 03:00

# M189 notes

Deadline 03:27 EST (launch 23:27, 4 h). Inbox empty at 23:55 and 00:12.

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
    X162 links 7-11 (group 4, 82 pages) drop. In ranks 0 and 1, h = 0 always.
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

## Key ideas (for a fresh agent)

- M180 item 6 is replaced by: dF^dG=0 near the axis makes F along a field line solve a scalar autonomous ODE, so
  monotone or constant; Poincaré recurrence on the torus forces constant; so G=0.
- After [R,B]=0: K and R both lie in ker dF ∩ ker dG on a dense open set, so K∥R; div-free gives a constant
  factor on orbits; periods give ±1.
- Hess Psi(b,b) != 0 on the axis <=> dF^dG != 0 on the axis; then K = ±(T/2π) grad F x grad G is analytic.

## Dead ends / not done

- No reduction of the level-six (P6) algebra found.
- §5.5 (Łojasiewicz against the flat residual minimum of rank one): application to X157 constant.md not checked
  line by line; marked heuristic.
