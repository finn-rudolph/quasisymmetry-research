# M154 brief notes (brief writer, 7 Dec)

**Closest earlier work**
- **M146** (S2-1, independent lane, Fable; `swarm/M146/`) started at $t=\infty$, at the inflection stratum. The
  statement was not answered. ACCEPTED from it:
  - Theorem 1: no surface over a position curve, all constants;
  - Lemma A and Corollary A1;
  - Lemma 4.1 and Prop. C;
  - Prop. E.

  Its referee recommended this lane at $t=0$.
- **The known proofs this lane would merge:**
  - curves at $t=0$: [58f63063] and [c398917b] (X73, X75, M137);
  - surfaces at $t=0$: [0e11e0c0] (X84), with X83 [1acb4528], X78 [0d12eb98] and [a5f03b8f], and X75 [b400eeac];
  - the language: M152's lemma and certificate format.
- **Earlier work at $h_F=0$:**
  - X83 `tree.md`: four D-regular nodes open at $h_F=0$;
  - X89: the threefold half of (T) at $h_F=0$;
  - M144: (T) at $h_F=0$ implies (D).

**What is new**
- The lane starts at $t=0$.
- It must give one case table for curves and surfaces together, and a ledger of where $h_F\ne0$ is used.
- It gets a precise target at $h_F=0$, obtained from reading the graph and from the first test:
  - Theorem 1 removes the surfaces over a position curve.
  - X84 (ii), (iii) remove the $(t,x)$-curve case at every $h_F$ (`algebraic_centre.md` uses $h_F$ only as a
    parameter).
  - X84 (i) removes the transverse branch and the branch where $Dx$ carries the loss, at every $h_F$.
  - X83's "$X=0$" nodes do not arise, because $X$ is transcendental at the generic prime of the $(t,x)$ projection.
  - Left: the D-regular nodes $0<w\le1$ with varying $X$. The first test closes $w=1$.

**First test** (`swarm/M154/brief/`, `run_firsttest.sh`, 56 s, exact over $\mathbb Q$, one engine)
- **What I ran:** X83's square-root-wall exclusion (`swarm/X83/wall.md`) at $h_F=0$.
- **Setup:**
  - Faces from the same engine (X78 continuation referee's `own_engine.py`), with $h$ and the slope residue
    $\bar\partial X=h-X^2$ as the only change.
  - At $h=1$ the faces are byte-identical to X83's.
  - At $h=0$, X83's $H=h_F/X^2$ is identically 0, so its resultant argument over $\mathbb Q(b)$ with $H$
    transcendental does not apply. I scaled by $X$ instead, which gives an autonomous field on $(b,l,p)$.
- **Profile-free conditions:**
  - W31: $N=F\,G_0$, where $F$ is X83's factor and is invariant;
  - C3: $E^2f-2Ef=0$, from $q(X)=\omega_FX^2+h_{FF}$ ($\omega_G$ drops out at $h_F=0$);
  - H33 vanishes identically.
- **Results:**
  - Moving $b$ is impossible: $\operatorname{Res}_l(J,EJ)$ on $F$ is nonzero of degree 30 in $b$; on $G_0$ a double
    resultant is nonzero of degree 530.
  - Constant $b\notin\{0,1,4\}$: the gcd is 1, and there is no fixed point.
  - $B=1$: no invariant divisor.
  - $B=4$: two survivors, $L=4X/3$ and $L=4X$, on explicit profile strata with $\omega_G,\ell_{GG},m_{GGG}$ free.
    At $h_F\ne0$ X83 had only the first.
  - X83's first transverse order (its `wall_normal.py`, adapted to $h_F=0$, both signs of $A$): the columns
    $n_0,n_1,n_2,v_0,\dots,v_3,T$ have rank 8 for **every** value of the free profiles. The seven non-$T$ columns
    have rank 7 and are free of the profiles. The conditions for the $T$ column to lie in their span, coefficient by
    coefficient in $X$, generate $(1)$.
- **Conclusion:** at $h_F=0$, no D-regular prime on the square-root wall with varying centre. Grade: CLAIM
  (internally checked, one engine, the same engine as X83's ACCEPTED $h_F\ne0$ result). The brief asks the lane for
  a second derivation.
- **A failed attempt:** a Singular run of the whole ideal stopped early (fail-closed: no end marker). It was not
  used and its script is deleted.

**Likely failure point**
- **Problem 1 (one argument) may come out as a reorganization only.**
  - Transversal surface divisors already reduce to curve places, through [b400eeac].
  - The tangent entries, D-regular or with the loss carried by $Dx$, belong to surfaces only.
  - Curve types (ii) and (iii) are finite-time places with no D-regular surface analogue.
  - The one place where a single computation looks plausible is the D-regular wall. There X83's scaled residue
    system has the invariant lines $H\equiv1$ (the curve data of type (i)) and $H\equiv0$ ($h_F=0$) (heuristic).

  M155's brief writer (unrefereed) supports this: at a type-(i) curve pole C3 gives
  $h_{FF}+\omega_F+2\omega_G=6+3R/2$ at $h_F=1$, which is X78's stationary-wall relation at $B=0$ when $R=2$. I
  checked it against the C3 face of my $h=1$ face file. The brief cites it as unrefereed.

  So expect one table with shared and unshared entries. The gain in length is uncertain; M146's referee says the
  same.
- **Problem 3 ($h_F=0$) stops, if anywhere, at $0<w<1$ with varying $X$.**
  - Per X83's tree, the first faces give $(4X-3L)(2X-L)=0$, and at $L=2X$ the Riccati equation
    $\bar\partial P+P^2=XP$, which allows $P=0$.
  - The $h_F\ne0$ device needs a nonzero speed, which is not available there.
  - It needs sub-wall faces with a fractional $w$, as a parametric family in $w$ like M137's $(r,q)$, and
    probably a transverse order.
  - The scaling trick of the first test applies at every $w$.

**Recommendation:** launch, with the changes below. What the brief changed against the problem as given, and why:
1. "One argument" is defined as one case table with each entry closed once. A result "not shorter" is allowed, so
   that the lane reports honestly rather than forcing a merge.
2. The $(t,a)$ fibration: X84 `algebraic_centre.md` already closes this case at every $h_F$. The brief caps a
   rewrite in the style of M148's Prop. 1 at an hour and warns against a $t=0$ treatment of it, which at $h_F=0$
   meets X83's open $X=0$ nodes.
3. The $h_F=0$ option is made precise. After the reading and the first test, one local node is left
   ($0<w<1$, varying $X$). The brief also asks for a second derivation of the first test's $w=1$ result, since
   X89-b would rest on it.
4. M146's inflection stratum is dropped.
