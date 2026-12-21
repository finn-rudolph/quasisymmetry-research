# M296 · Brief notes

- **Closest earlier work.**
  - X312 [frame.md](../X312/frame.md): constant $F,G$ suffices, ACCEPTED. The forcing step is open.
  - X312 [vcircle.md](../X312/vcircle.md) and [lperiod.md](../X312/lperiod.md): periodic rigidity near circles in V,
    and a periodic proof in L, both CLAIM.
  - M276 §2.2: definite $Q_2$ as a second-order equation for $G$, exact.
  - The current proof of 13 is X157's algebraicity, poles and bounded, fast and linear ends. For 20–22 it is
    X153, X151 and X87.
- **What is new.**
  - No earlier lane tried to force $F,G$ directly on a period. I found no fact in the graph and no lane result that
    does this.
  - The brief adds the V form of $R_{20}$ below.
- **First test** ([brief/vq.py](brief/vq.py), [brief/vq_form.py](brief/vq_form.py) →
  [vq_form.txt](brief/vq_form.txt), exact sympy, PASS).
  - I regrouped X157's V row $Q=R_{20}$ by $G$ and $F$.
  - It is $\tfrac43G''-(\tfrac83p+\tfrac23x)G'+c\,G-\tfrac4{3K}G\theta'$, plus $\tfrac d3F$, plus
    $\tfrac23K(p'-3xp)$, plus terms affine in $(p,Y)$.
  - This is the same structure as the definite $Q_2$. Both invariants appear explicitly in the first row.
  - It shows where a transport identity could start. It is not yet a sign identity: the $G'$ coefficient has no
    periodic integrating factor in general, and $K(p'-3xp)$ is not yet in $F$-form.
- **Likely failure point.**
  - Every first-variation route fails: linearized six-row solutions at each harmonic $n\ge2$ vary $F$ at first order
    (vcircle §2). Any identity must be at least quadratic and use several rows.
  - The definite case needs P5 against 21's P4 example, which makes it heavier than V.
  - In 27 the clock may prevent a period argument.
- **Recommendation: launch.**
  - Success in V removes most of 13's case tree, the largest home time listed. In the definite case it would bypass
    20–21 for periodic consumers. Both fit the round's aim of a simpler proof and a lighter build.
  - It does not shrink the exceptional set: the conics and closure remain.
  - Changes against the request:
    - V is fixed as the first target, as X312 suggests.
    - The brief requires a check of which consumers need only periodic data, because 20–22 are local statements.
    - The brief names the controls the argument must respect.
