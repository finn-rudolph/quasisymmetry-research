# M189 brief notes · a shorter analytic proof of Question 1

**Recommendation: do not launch as posed.** No `BRIEF.md` was written. Analyticity of $B$ shortens the last step of the
proof, from a circular axis to one rotation, from about 46 pages to about one page (§3 below). It does not help with
circularity, which is about 190 of the 246 pages. The hardest part of circularity is the definite-Hessian test at level
six. That test is a statement about finitely many Taylor coefficients at the axis, so analytic and smooth fields give
it the same inputs. A shorter conceptual proof of that step would be a new proof of a formal theorem. It would then
apply to smooth fields as well, which is the general smooth proof the user called independent work.

## 1. Closest earlier work

- **X162 and [9bf982ee](../../knowledge/graph/9bf982ee.md):** the smooth Question 1 proof ([proof.md](../X162/proof.md),
  [REVIEW links 1–13](../X162/REVIEW.md#L17)). The [overview's page table](../../rounds/R24/Q1_proof_overview/Q1_proof_overview.tex#L434)
  splits the ≈246 pages into 12 (action, disk), 47 (ranks 0 and 1), 59 (shared algebra, P6 particular case),
  82 (transport in degrees 1–3) and 46 (circle to rotation).
- **X154 [circle.md](../X154/circle.md), [REVIEW item 1](../X154/REVIEW.md#L515) ([809fb40f](../../knowledge/graph/809fb40f.md)):**
  a circular axis gives $K=R$ to every order, in every Hessian rank, with angular defect, without pressure or transform
  guards. Item 2 (continuation.md, flat\*.md, zero_hessian.md, X155, R22 S6 553–731) turns this into actual equality on
  a tube and propagates it. Analyticity replaces item 2.
- **M180 ([da88e81d](../../knowledge/graph/da88e81d.md)):** for analytic fields, a QS shell gives a rotation. It uses
  9bf982ee as a black box. [Item 6](../M180/REVIEW.md#L28): in an analytic filling, one transverse angular torus rules
  out rank $\le1$ of the history differentials on any open set.
- **X7 Lemma 2 ([71397e8e](../../knowledge/graph/71397e8e.md)):** where $dF\wedge dG\ne0$, a commuting
  strength-preserving field is parallel to any symmetry of the field.
- **X80/X82 ([79ea58dd](../../knowledge/graph/79ea58dd.md), [256043c4](../../knowledge/graph/256043c4.md)):** on analytic
  filled tubes, $K$ is Killing iff curvature and $\operatorname{Hess}\Psi(N,L)$ are constant on an axis arc. This route
  reduces circularity to exactly what P6 computes. It does not shorten it.
- **X151, X153 and M185 ([3a5e47e5](../../knowledge/graph/3a5e47e5.md), [b2332274](../../knowledge/graph/b2332274.md),
  [b99627ae](../../knowledge/graph/b99627ae.md)):** real moving (non-circular) P5 arcs exist, including certified
  families with nonzero pressure slope. P6 excludes them. Closure at P5 is open.

## 2. What is new

- **The last step:** the one-page analytic proof in §3, which separates the field conclusion from invariance of the
  tori.
- **Circularity:** nothing new. Here is where analyticity enters each part of the circularity proof:
  - **Group 1 (action, disk):** analyticity does not shorten it.
  - **Group 2 (ranks 0 and 1):** it removes only the flat-residual subcase of rank one
    ([X157 constant.md](../X157/constant.md)), a few pages.
  - **Groups 3 and 4 (141 pages):** no effect.
    - X162 links 5–11 are differential identities among finitely many transverse jets.
    - The only flat alternative there is a flat difference $H$, which [X151/X153](../X162/proof.md#L37) already
      allows.
    - With analytic $B$, a nonzero defect $h$ forces one rational transform on the whole filling. That gives no
      contradiction, because $U$ can be arbitrarily thin.

## 3. First test

**(a) Where analyticity enters (argument).** Near the axis, an analytic $B$ equals its convergent transverse Taylor
series, so every finite-level row sees the same data as in the smooth case. Any proof that uses axis jets therefore
needs level six here as well (see (b)). A proof that avoids jets, such as an exact sign identity on tori, would also
work for smooth fields. That is the area-condition question [5c4e1065](../../knowledge/graph/5c4e1065.md). Even in
vacuum it was settled only through the level-five algebra ([d1f7594a](../../knowledge/graph/d1f7594a.md)).

**(b) Exact check.** [brief/p5_analytic.py](brief/p5_analytic.py) ran on cores 8–11 with 1 GB in a few seconds. It
printed PASS and exited 0; the output is in [brief/p5_analytic.txt](brief/p5_analytic.txt). The closable moving P5
geometry $K=k^2=A+\sqrt{A^2-1}\cos 2n(s-s_0)$ with $A>1$ satisfies two identities exactly:
$(k')^2=n^2(2A-K-1/K)$ and $k''=-n^2k+n^2/k^3$. It is positive, nonconstant and real analytic. Together with
M185's certified real families at nonzero pressure slope, this shows that real-analytic non-circular axis data pass
all of P5. So analyticity does not lower the level needed below six.

**(c) The analytic last step (CLAIM, internally checked, written here in full).**

*Hypotheses.* The angular filling of 9bf982ee holds, including:
- any Hessian rank, flat labels, resonance, and constant or nonmonotone pressure;
- $B$ real analytic on the connected set $U$, including at the axis (then $p$ is analytic too);
- the axis $\Gamma$ is a circle, which X162 links 2–11 provide unchanged.

Let $R$ be the unit rotation about the normal line $\ell$ through its centre, $F=|B|^2$ and $G=B\cdot\nabla F$.

1. **Resonant case.** Suppose some open interval of tori has $a=0$ (zero relative phase speed).
   - By [b018fce0](../../knowledge/graph/b018fce0.md), $B=c\nabla\phi_{\ell'}$ there for some line $\ell'$.
   - By analyticity the same holds on $U\setminus\ell'$, which is connected.
   - $B$ is bounded on $U$, while $c\nabla\phi_{\ell'}$ is not near $\ell'$. Hence $\ell'\cap U=\emptyset$.
   - So every field line, $\Gamma$ included, is a circle about $\ell'$. Thus $\ell'=\ell$, and every invariant torus is
     a union of $R$-orbits.
   - Since $F$ depends on the distance from $\ell$ alone, $G\equiv0$, and the helicity is $(1,0)$.
2. **Field symmetry.** Otherwise $a\ne0$ on a dense set of tori.
   - X154 item 1 gives $K-R$ flat on $\Gamma$. Here $K$ is smooth through the axis by
     [5a3f3149](../../knowledge/graph/5a3f3149.md).
   - $[K,B]=0$, so $V=[R,B]=[R-K,B]$ is flat on $\Gamma$.
   - $V$ is analytic, so $V\equiv0$ on $U$.
   - $J\times B$ is then $R$-invariant, so $d(Rp)=0$. Integrating over a closed $R$-orbit gives $Rp=0$.

   This step uses only formal rotation and analytic continuation. It says nothing yet about the given tori.
3. **Every given torus.** This step uses QS on each torus.
   - Step 2 gives $RF=RG=0$. On each torus, $KF=0$ and $[K,B]=0$ give $KG=0$.
   - If $dF\wedge dG\equiv0$, then $G$ is locally a function of $F$. Every history function is then a function of $F$,
     so the rank is $\le1$ on an open set. M180 item 6 excludes this here.
   - Hence $\{dF\wedge dG\ne0\}$ is open and dense. There the line $\ker dF\cap\ker dG$ contains both $K$ and $R$
     (X7 Lemma 2), so $K\wedge R=0$ on $U\setminus\Gamma$.
   - $K$ is nowhere zero, so $\ell\cap U=\emptyset$ and $K=fR$.
   - From $\operatorname{div}K=\operatorname{div}R=0$ we get $Rf=0$. Both fields have least period $2\pi$ on the same
     circles, so $f=\pm1$.
   - Therefore $R$ is tangent to every given torus. Zero linking gives $(M,N)=\pm(1,0)$.

**What this separates.** Step 2 gives the symmetry of the field. Step 3 needs QS on each torus. Without QS, an
$R$-symmetric field with constant pressure and only closed lines on a band can carry non-symmetric invariant tori.
Step 3 also has a one-torus form: in an analytic $R$-symmetric field, any single QS torus $S$ on which
$\{dF\wedge dG\ne0\}$ is dense is a torus of revolution. This covers the "non-symmetric choice of tori" caveat in
[Question 2](../../OPEN_QUESTIONS.md#L33) for QS tori outside that analytic set.

## 4. Likely failure point if launched as posed

The definite-case level-six exclusion, as explained in §3(a) and (b). Real P5 arcs exist and are analytic. Their
closure is undecided ([b99627ae](../../knowledge/graph/b99627ae.md)). The proof has to use P6, and analyticity gives
nothing at that level. Previous attempts at a conceptual route (X76, X77, X80, X82: bundle form, area excess,
off-diagonal strain) ended by reducing the question to the same two axis functions.

## 5. Recommendation and alternatives

- **Do not launch M189 on this problem.** Send §3(c) to a referee as a short CLAIM. If it is accepted, add it to the
  Question 1 overview as the analytic shortcut for its §5. That saves about 43 of the 246 pages; circularity is
  unchanged.
- **Use the slot for the round's aim.** The R24 proposal "Finiteness of QS tori"
  ([d26e56f8](../../knowledge/graph/d26e56f8.md), [M180 open questions 1–2](../M180/REVIEW.md#L114)) addresses
  finitely many tori in analytic fillings directly. I have not run a first test on it.
- **Only if a shorter Question 1 proof is still wanted:** frame a lane honestly as the general (formal) problem. The
  task would be to find a structural reason why the P6 rows force constant curvature and tilt, for example through
  X82's strain propagation with coefficient $m\nu$. I expect a low success rate within 4 h and would not launch it
  now.
- **Changes against the problem as given:** none, because there is no brief.
