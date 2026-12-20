# X313 brief notes

**Closest earlier work.**
- [X312](../X312/result.md), [review](../X312/REVIEW.md) ACCEPTED. It proposed the P5-first cut and proved both
  endings ([conics.md](../X312/conics.md); [scalar.md](../X312/scalar.md) and [jacobi.md](../X312/jacobi.md)). It
  wrote no route and priced neither ending against the Lean modules. Step 2 of its referee's next steps is this lane.
- [X164](../X164/REVIEW.md#why-p5-suffices-for-the-early-transport-tests) (`cba99382`) shows that P5 suffices for the
  early-transport tests. Its items 3, 4 and 6 replace P6 steps of X152 and X151.
- [X158](../X158/places.md) (`ad58b373`) gives cubic-first places at P5: L, C, T and S.
- X151 Q, R (`b2332274`) are 23's present ending. [X209](../X209/REVIEW.md) reduced 23 to three finite calculations.
  [X250 §5](../X250/REVIEW.md) accepted a three-coefficient half-speed projection. [X225](../X225/REVIEW.md) checked
  23's three original half-speed comparisons in Lean.
- [M273](../M273/cost_map.md) supplies the build times. It ended 20 Dec 03:45 with a measured map, under review; the first test used its records.

**What is new.** The P5-first route has not been assembled as statements that cover every branch. Nobody has priced
its two endings, or the two cubic options, against what the Lean build actually spends.

**First test.** Two scripts in `brief/`, each run in under a minute with 1 GB.
- [level_split.txt](brief/level_split.txt) measures the build payoff by a text proxy: does a module's source name a
  P6 row, the fifth shape or a quintic correction?
  - Of about 223,000 recorded seconds in the home modules of 20–30, about 40,000 are in modules that touch P6.
  - Of those, 31,000 are in 25 (47 % of 25), and four of these modules hit a time limit or error, so their times
    are lower bounds.
  - The proxy undercounts 23. By role, 9,660 of 23's 11,481 seconds are the P6 conic tests with their lower jets;
    the rest is X85's constant-curvature tables.
  - The P5-first route can therefore remove roughly a fifth of the definite branch's recorded build. Its larger gain
    is mathematical: the P6 case trees in 23, 25 and 26.
  - What stays: 13 and 20's corrected rows, 21's mixtures, 25's P5 poles, 27 and 28.
  - What is new to formalize: the projected coefficients or the pole parts, X164's P5 replacements inside 25, and
    X158 L if it is chosen.
- [lorentz_frame.txt](brief/lorentz_frame.txt) puts X312's first disk metric on a spacelike axis in $\mathbb R^{2,1}$
  with timelike binormal. Exact sympy, the Euclidean case checked against X312's frame.py.
  - $G=p^2+Y^2$ becomes $Y_L^2-p^2$.
  - $\operatorname{tr}M\ge2$, behind $A>1$, is lost.
  - Riccati's $k^{-2}$ term flips sign. A current-free circle is then possible at $k=1$, which reproduces
    M126 Theorem 2.
- **Coverage, by reading.** Every case of 29 reaches one of four conic families, or constant curvature, through
  accepted P5 results: X312's review, "Known inputs". No gap was found. The lane is asked to recheck every leaf for a
  hidden P6 use.

**Likely failure point.**
- The local ending's coefficients may not be cheap to evaluate. [conic.py](../X312/conic.py) computes the full rows
  before projecting, and nobody has shown that the six (full speed) or two (half speed) coefficients come without
  the lower shapes with waves and the whole unsolved fifth curl. If they do not, the Lean saving at 23 is small.
- Second risk: the P5 dependent-clock argument is spread over X152, X159 and X164 with local modifications. Turning
  it into one box may expose a P6 use, or may require new formalization in place of cutting 25's present modules.
- Third: the P6 modules are exactly the ones whose times are lower bounds, so the pricing may only bound savings
  from below.

**Recommendation.** Launch.
- How it serves the aim: it is the change the X312 referee judged most reliable. It removes general level-six
  calculation from the definite branch, which `QS.Rigidity` also needs.
- What the brief changed against the problem as given:
  - The deliverable is concrete: route statements, a coverage table, an interface for 19 → 29′, pricing per box
    and a recommendation.
  - The first test's scale is in the brief, so the lane does not oversell the build gain.
  - "Early pairs excluded" is a separate box, so that M276's closed-line proof can fill it.
  - The pricing has a "where reality or definiteness enters" column.

**The $\mathbb R^{2,1}$ remark.**
- I used it only as that column. Ring identities hold verbatim in $\mathbb R^{2,1}$, so the column marks where
  definiteness is spent. That is also a certificate cost (ring identity, real sign, interval or Fourier estimate).
- I did not make "must fail in $\mathbb R^{2,1}$" a test the route has to pass. The only recorded $\mathbb R^{2,1}$
  example, M126 Theorem 2, is Lorentz-rotation invariant, so it satisfies the analogue of 44's conclusion. No
  recorded example shows that 44 itself fails in $\mathbb R^{2,1}$.
