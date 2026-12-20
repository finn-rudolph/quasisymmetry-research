# M299 brief notes

- **Closest earlier work.**
  - M277 completed the conic stratum ($u$ constant) on every branch: Theorems A and F, classification.md §3. It
    proposed this stratum as its idea 4, with the formulas for $p,Y,G$, but did not work on it.
  - M277's psearch (classification.md §6) looked for periodic non-conic solutions with two free functions, from
    random starts. It did not converge, so it gives no evidence either way.
  - X31 found the conic family `x31` and its obstruction $H$.
  - Nothing in the graph or in this round's reviews treats a non-uniformly turning ellipse of constant shape.
- **What is new.** The stratum. It is the first one beyond the conics on which (*) can be tested as a *finite*
  problem.
- **First test** (`brief/stratum.py`, `brief/orders.py`, 2 s each, cores 18–19):
  - (i) The stratum formulas hold exactly (sympy): $(p,Y)=(u/2-n)(a,b)$ with $a^2+b^2=e^2$, and
    $\operatorname{tr}MM^\top=2A$.
  - (ii) The orders of X162's rows:
    - $Q_2$ has jets up to $D^2$, $C_{32}$ up to $D^4$, $Q_3$ up to $D^5$;
    - each row is linear in its top jets, through $pP_j+YT_j$, with coefficients $\tfrac83$,
      $\tfrac13k^2/n$ and $-\tfrac23k^2x/n^2$.

  Hence:
  - on the stratum, $Q_2$ is an explicit ODE $u''=F$ away from $u=2n$ (pivot $(u/2-n)e^2/2$);
  - $C_{32}$ and $Q_3$ reduce to two functions on the 3-dimensional phase space $(\phi,u,u')$, affine in six
    constants that the flow does not involve.

  So the problem is to find the invariant curves of a 3-dimensional algebraic flow lying in the common zero set of two
  functions. This shows the problem is well posed and finite. It does not decide it.
- **Likely failure point.**
  - The elimination has 13 constants: 7 in the flow and 6 affine. A Gröbner basis over $\mathbb Q$ with all of them
    symbolic may be too large.
  - Mod-$p$ censuses can miss sporadic components over high-degree fields; the arc and the vacuum conic were both
    missed this way.
  - The likely way through is to use the affine constants first (rank conditions along the orbit), then the vacuum
    slice (10 constants: pp = I_2 = I_4 = 0), then the general case.
- **Recommendation.** Launch: it is cheap, finite, and decides a clean sub-case of (*). It is outside the round's aim
  (Lean simplification), as agreed for lanes until 13:00.

  What the brief changed:
  - The local question is the main target, and periodicity is the fallback. The algebraic structure suggests the
    local classification is within reach, and it is stronger.
  - It names where a counterexample to (*) can still live if the lane succeeds: ellipses that change shape, and
    constant curvature. So success is a test of (*), not a step toward its proof, unless the method extends to two
    free functions. The brief asks the lane to say whether it does.
  - It points to the possibility of branching from special conics, which local completeness at generic conics does
    not exclude.
