# M153 brief notes (brief writer, 7 Dec 2026)

**Closest earlier work.**
- S2's proof map (`rounds/R17/N_proof_map/proof_map.tex`): per node the kind of proof, the engine and the size, and
  the remark that the algebraic core needs function fields with derivations, places and Puiseux series. It predates
  X89, M145, M147, M148 and M152, and says nothing about library coverage or how to check the computer steps formally.
- M147 (`result.md` §9, REVIEW Next steps 3): a Lean top layer with (C1)-(C6) as axioms, 500-1000 lines (estimate).
- M152 (`result.md` §2, §3.3; REVIEW verdict 2): a certificate format, counts of step types, and the measurement that
  `lift` cofactors are the wrong data (3.4 MB against 10 KB plus four recomputations).
- Nothing else in the repository on formalization (grep for Lean/mathlib: only these and the proof map).

**What is new.** The library map (what mathlib has, by name), the size and difficulty estimates per node, the trust
base step by step with a recommended formal route for each recomputation, and the order. All of it on the proof as
this round leaves it (M147 top layer, M145 hierarchy, X89 for threefolds), not on the round-16 proof the map describes.

**First test** (about 50 min, cores 8-11).
1. *The target.* Dependency closure of (N) through M147's direct inputs, with X89 in place of the threefold leaves
   and only the dominance half of [5d4db2d5] (`brief/closure_post_round.py`, output `brief/closure_post_round.txt`):
   **20 graph facts**, two of them tools (Singular, X64's export); the old closure had 27. Surfaces are still the
   X84/X83/X78/X75 tree; d5aef20e and 7f4c1a9f stay only because pruning (a) inside (T) is undecided.
2. *Tools.* No proof assistant on the workstation (no `lean`, `lake`, `elan`). Web search works.
3. *Library spot checks* (web search only, not verified against the current mathlib source):
   - present: `Polynomial.resultant` with the Sylvester matrix; Weierstrass division over complete local rings
     (`Mathlib/RingTheory/PowerSeries/WeierstrassPreparation`); `Algebra.trdeg`, `ringKrullDim`; harmonic functions
     on inner product spaces, real-analytic only in the plane (`Mathlib/Analysis/Complex/Harmonic/Analytic`);
   - not found: Newton polygons and Puiseux series (an Isabelle AFP entry `Formal_Puiseux_Series`, Feb 2026, proves
     Newton-Puiseux); Frenet-Serret; real analyticity of harmonic functions on R^3;
   - tools: `grind`'s ring solver in Lean core; arXiv 2604.13514 (Lean 4 tactics that check externally computed
     Gröbner bases and ideal membership through a computable polynomial type; no timings in the abstract).
4. *One recomputation step as stored data* (`brief/gcd_modp.py`, `brief/gcd_modp.txt`; `brief/gcd_cert_size.py` for
   the Bézout cofactors themselves). M152's alt-2 closing, branch $q\ne0$, ends with $\gcd(R_1,R_2)=1$ for two
   univariate resultants in $W_0$. On M152's intermediate pair (`scratch/M152/nz_RU.pkl`, degrees 434 and 543,
   coefficients up to 4787 and 5804 bits, 244 KB and 369 KB; the certified pair has degrees 408 and 509):
   - $\operatorname{Res}(R_1,R_2)$ has **4.9 Mbit** (596 KB), exact, 88 s. Bézout cofactors over $\mathbb Z$ have
     977 coefficients of that scale, so a stored Bézout identity is **about 0.6 GB** (an estimate from the measured
     size and the Sylvester-minor bound; flint's `xgcd` over $\mathbb Q$ on the pair did not finish in 15 min and was
     stopped by the limit: unfinished, `brief/gcd_cert_size.txt`).
   - Modulo 65521 and modulo 4294967291 both polynomials keep their degree and the gcd is 1. Since the degree is kept,
     the leading coefficient of $R_1$ is a unit at $p$, a common complex root would be $p$-integral and reduce to a
     common root mod $p$; so $\gcd=1$ over $\mathbb Q$ follows from **a few bytes** of certificate plus the reduction
     mod $p$ (milliseconds). The same argument with an a priori degree bound needs only $R_i\bmod p$, i.e. a modular
     resultant, not the 4.9-Mbit integers.

   So for this kind of step the choice of certificate decides between "infeasible to store" and "trivial to check".
   Whether the recomputation steps of the whole target admit such guarded modular certificates is a question for the
   lane's trust-base section; I put the fact in the brief as known, not the route.

**Likely failure point.**
- *Breadth against 3 h.* The surface half ([0e11e0c0] and the four facts under it, about 810 lines before this round)
  has no stored certificates and its computations are spread over X75, X78, X83, X84 scripts. The lane may only be
  able to classify its machine steps at the proof map's level of detail. That is acceptable if it says so.
- *Estimates without measurements.* Without a toolchain the kernel costs (polynomial identities of 10^3-10^5 terms,
  modular determinants) stay estimates from the literature. The lane should label them.
- *Geometric inputs.* [b400eeac] uses a smooth proper model of the surface, the saturated foliation and analytic
  leaf discs; X89 uses a finite family over a complete local ring, properness and semicontinuity; X88 uses Hilbert
  polynomials. Whether these can be restated in M152's valuation language (finite extensions, DVRs, which mathlib's
  Dedekind-domain theory supports) or are genuine library gaps is the most consequential judgement the lane makes,
  and the hardest to make in 3 h.

**Recommendation.** Launch as set up. The brief changes against the problem as given:
- it fixes the target as the post-round proof and lists the open choices inside it (pruning (a), dominance by X78 v1
  or M148, eight rows or four), so that the lane scopes one proof, not the graph's history;
- it adds item 5 (what should change in the proof), because the trust-base question is not only "what is trusted"
  but "which closings to redesign";
- it records that no proof assistant is installed. If the user wants measured kernel costs in this lane, install
  elan and a mathlib cache (several GB of disk) before launch and give the lane 4 GB; otherwise the measurements
  become a follow-up pilot, which the scoping should specify.
