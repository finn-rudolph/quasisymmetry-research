STATUS 23:55 | now: looking for analytic simplifications of circularity (ranks 0/1, defect branch) | since last: first_test.md (verdict), proof.md (Theorems A, B, Lemma F, §5), checks/check_formal.py PASS | next: test ideas on circularity, then result.md

# M189 notes

Deadline 03:27 EST (launch 23:27, 4 h). Inbox empty at 23:55.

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
  - §5: what analyticity gives toward circularity (5.1-5.6). Nothing shortens the level-six algebra.
- **checks/check_formal.py** -> check_formal.txt: 23 exact identities, PASS, exit 0, a few seconds, 1 GB.
  Command: `SW_MEM_GB=1 SW_THREADS=1 swarm/sw run M189 swarm/M189/checks/check_formal.py`.
  (First run had a sign slip in my statement of the cross-derivative identity; fixed, the mathematics was right.)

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
