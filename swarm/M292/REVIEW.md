# M292 review · the closure web of the conic family is a Painlevé III structure

Referee of lane M292, 20 Dec 2026 (Claude Opus 5.5, cores 4–5). I read `BRIEF.md`, `BRIEF_NOTES.md`, `result.md`,
`structure.md`, `NOTES.md` and the scripts that `result.md` cites, and the X312 notes the lane builds on
(`harmonic.md`, `jacobi.md`, `nearrows.md`, `REVIEW.md`). I reran all the lane's scripts and the brief's two.
For the decisive statements I wrote a second engine that starts from the brief's curve family itself: Frenet–Serret in
arclength from $k^2=A+\sqrt{A^2-1}\cos2\omega l$, $\tau=\alpha-\omega/K$, with no one-harmonic frame and no Lax pair.
Beside it I wrote my own Painlevé side (orbit, exponent, Jacobi field) and my own exact check of the zero-curvature
identity. My files are in `swarm/M292/review/` (not committed).

**In one paragraph.** The structural core holds, and I accept it. In the variables $p=\cosh(\rho/2)/\omega$,
$q=\sinh(\rho/2)/\omega$, $r=\alpha/\omega$:
- the field $V=(1-r)p\partial_p+(1+r)q\partial_q+(p^2-q^2)\partial_r$ preserves the cell's monodromy angle; along $V$
  the curve parameters solve the radial sinh-Gordon Painlevé III;
- the angle is $\Theta=\tfrac\pi2(1+r_0)$, with $r_0\in(-1,1)$ the backward limit of $r$;
- the pitch is $\pi J$, for the Jacobi field $J$ of the orbit;
- the closed curves of the family are the zeros of $J$ on orbits with rational $r_0$.

My Frenet engine confirms the angle formula and the pitch formula at 24 random points (to $7\cdot10^{-14}$ and
$3\cdot10^{-12}$). It confirms that the angle stays constant along $V$, the Sturm bound, and Theorem 7. I built 35 closed
curves from the triples $(p/q,c_0,m)$ and integrated each through its $q$ cells: all close, to $3\cdot10^{-12}$. I
checked the connection formula (result 9) in the source paper. The paper states that its hypotheses cover the lane's
purely imaginary case, and my own integrator reproduces the complex amplitude to $O(1/x)$.

So closure on $\Gamma_0,\Gamma_1,\Gamma_3$ is reformulated exactly as "is $r_0$ rational at a meeting point of
$\Gamma_j$" — the lane's (U). (U) is not decided. The claim that it is out of reach is a heuristic. Two corrections:
- the bijection of Corollary 6 must exclude points with $U=0$;
- result 9 should be attributed to the complex form of the formula (Its–Novokshenov 1986; FIKN 2006), not to the
  real-solution paper of 1985.

The lane also did not cite X312 `nearrows.md` §1, which already had result 1 and the 1-form of result 8.

The brief writer's two observations are correct (exact, by hand), and so are the brief's data.

## Verdicts

Notation as in [structure.md §0](structure.md#0-variables). "Frenet engine" = [review/engine.py](review/engine.py)
(`frenet_cell`), independent of the lane's `lib.py`.

| # | Result (hypotheses, scope) | Grade | Evidence | Missing |
|---|---|---|---|---|
| B1 | **Brief, constant elongation.** For the conic with $\sigma=D\log k/\omega$, the matrix $M=[[1/k,0],[k\sigma,k]]$ has $\det M=1$ and $\operatorname{tr}MM^\top=2A$. $\sigma=D\log k/\omega$ is M278's definition on all three curves ([M278 result.md l. 76](../M278/result.md)). | **ACCEPTED** (exact) | By hand: $\sigma=-B\sin2\varphi/K$. Then $K^2+B^2\sin^22\varphi+1=2AK$, using $B^2=A^2-1$. [brief/bishop.py](brief/bishop.py) reruns identical. In the one-harmonic frame $M$ is the fixed ellipse $e^{-\rho/2}\cos(\vartheta-\varphi)E_1+e^{\rho/2}\sin(\vartheta-\varphi)E_2$ ([structure §0](structure.md#0-variables)); I checked the $E_1$ coefficient by hand. | — |
| B2 | **Brief, two-frequency Bishop curvature.** $ke^{i\int_0^l\tau}=e^{i\alpha l}(\cosh\tfrac\rho2e^{-i\omega l}+\sinh\tfrac\rho2e^{i\omega l})$, with $\int_0^l\omega/K=\arctan(e^{-\rho}\tan\omega l)$ on its continuous branch. | **ACCEPTED** (exact) | By hand: $K=e^\rho\cos^2\omega l+e^{-\rho}\sin^2\omega l$. So $k\,e^{-i\arctan(e^{-\rho}\tan\omega l)}=e^{\rho/2}\cos\omega l-ie^{-\rho/2}\sin\omega l$. Rerun identical, 1 s. | Literally, the arctan formula holds only for $\lvert\omega l\rvert<\pi/2$; beyond that, read it as the continuous branch. |
| B3 | **Brief, "doubly confluent Heun".** | **accepted in outline** | The system in $x_*=e^{i\varphi}$ is $A_0+A_1/x_*+A_2/x_*^2$ with $A_0,A_2$ invertible ([review/lax_ref.py](review/lax_ref.py)): two irregular points of Poincaré rank 1, which is the Painlevé III ($D_6$) Lax form. The scalar form with its apparent singularity (structure §2, Remarks) I did not check. | — |
| B4 | **Brief data** ([brief/angles.txt](brief/angles.txt)). | **ACCEPTED** as a reading of M278's float data | Rerun identical. | — |
| 1 | **Sym formula** (Theorem 1). $\partial_rM\,M^{-1}=-\tfrac i2Y\cdot\sigma$, hence $z=2\partial_r\Theta$ where $\sin\Theta\ne0$. | **ACCEPTED** | I read the proof line by line, and also checked that the $e$-component of $\partial_rM\,M^{-1}$ is $-i\partial_r\Theta$. [sym.txt](sym.txt) reruns identical (256 s). Implied by my checks of Theorems 3 and 4: Frenet pitch $=\pi J/\omega$ and $J=\partial_rr_0$ to $1.6\cdot10^{-9}$ ([review/check_thm.txt](review/check_thm.txt) (a,b)). **Already in X312:** [nearrows.md §1](../X312/nearrows.md), $\Phi_r=\pi z_0$ (X312 REVIEW: ACCEPTED). | — |
| 2 | **Isomonodromic field** (Theorem 2). $V\Theta=0$. Along $V$: $U_{xx}+U_x/x+\sinh U=0$, $r=-\tfrac12xU_x$, with $s=\log x$. In the brief's chart: $\rho_s=2r\sinh\rho$, $(\log\omega)_s=r\cosh\rho-1$, $r_s=\omega^{-2}$. | **ACCEPTED** | Proof read. [review/lax_ref.py](review/lax_ref.py) (exact, my code): the zero-curvature identity holds identically, in $\varphi$ and in $x_*$, together with the two symmetries; it also checks the reduction to Painlevé III, the brief-chart form and the $(A,r,y)$ form. Frenet engine: the angle is constant along $V$ to $5\cdot10^{-13}$ on four orbits, while $A$ runs over $1.2$–$35$ and the pitch over $10^{-4}$–$2.8$ ([check_thm.txt](review/check_thm.txt) (c)). The lane's [isomono.txt](isomono.txt) reruns identical. | — |
| 3 | **Angle = exponent** (Theorem 3). Every orbit with $pq\ne0$ converges backward to $(0,0,r_0)$ with $\lvert r_0\rvert<1$, and $\Theta=\tfrac\pi2(1+r_0)$. | **ACCEPTED** | Proof read: steps (i)–(iv), Lyapunov function $E$, the exclusion of $r_0=\pm1$ by $D=p^2+(1-r)^2$. $VE=a^2+b^2$ and $V D=2(1-r)q^2$ are exact ([lax_ref.txt](review/lax_ref.txt)). Frenet engine against my own backward exponent: 24 random points with $A\in(1.05,12)$, $\lvert r_0\rvert\le0.62$; largest difference $7\cdot10^{-14}$ ([check_thm.txt](review/check_thm.txt) (a)). | — |
| 4 | **$q=1$ impossible**, $\Theta\in(0,\pi)$. | **ACCEPTED** | Follows from 3. A second proof of an X312 result ([REVIEW](../X312/REVIEW.md), "one-cell frame return is impossible", ACCEPTED). | — |
| 5 | **Pitch = Jacobi field** (Theorem 4). $z=\pi J$, $J''+J'/x+\cosh U\,J=0$, $J(0)=1$; $J=\partial_rr_0\rvert_{a,b}=\partial U/\partial c_0\rvert_{x,r_0}$. | **ACCEPTED** | Proof read. Transport of the Hamiltonian vector field of $r_0$ under the flow with $H=-r^2-\tfrac12e^{2s}\cosh U$; boundary values from the analyticity of $r_0$ near the fixed line. Frenet $\lvert$pitch$\rvert$ against $\pi\lvert J\rvert/\omega$: relative difference $\le3.4\cdot10^{-12}$ at 24 points; $J$ against $\partial_rr_0$ by differences: $1.6\cdot10^{-9}$ ([check_thm.txt](review/check_thm.txt)). | — |
| 6 | **Sheets** (Corollary 5). The zeros of $J$ are simple and infinite in number, with $x_m\le j_{0,m}$ (in fact $<$). $S=\bigsqcup S_m$, each sheet a graph over $(r_0,c_0)$; $S$ is not algebraic. | **ACCEPTED** | Sturm–Picone checked: $W=x(y'J-yJ')$, $W'=xyJ(\cosh U-1)\ge0$, $W(0)=0$. $U\not\equiv0$ except on the trivial orbit, where $J=J_0$. Engine: $x_m<j_{0,m}$ for $m\le8$ on 6 orbits ([check_thm.txt](review/check_thm.txt) (d)). "Not algebraic": infinitely many components (Whitney). | — |
| 7 | **All closed curves** (Corollary 6, Proposition 3′). | **ACCEPTED with a correction** (see Errors) | Proposition 3′ read: integral equation, ball, contraction. Engine ([review/check_closed.txt](review/check_closed.txt)): 35 curves with $p/q\in\{1/2,1/3,2/3,1/4,3/5,2/7\}$, $c_0\in\{-1,0,0.7,2\}$, $m\le3$. Each was integrated by Frenet–Serret through $q$ cells: $\lvert g(qP)\rvert,\lVert F(qP)-I\rVert\le3.4\cdot10^{-12}$, while $\min_{k<q}\lVert F(kP)-I\rVert\ge1.2$. The other triples land at $U<0$ (mirror) or, for $(1/2,0,m)$, on the trivial orbit $U\equiv0$. | Exclude $U(x_m)=0$. |
| 8 | **Contact structure** (Theorem 7). At a meeting $d\Theta=\tfrac\pi4J_s\eta$, $\eta=dU+2r\,ds$; the web is the set of rational leaves of the characteristic foliation of $S$; web curves are Legendrian. | **ACCEPTED** | Proof read. $\eta(\partial_r)=\eta(V)=0$, $\eta\wedge d\eta=2\,dU\wedge dr\wedge ds$, and the form of $\eta$ in $(A,y)$ is exact ([lax_ref.txt](review/lax_ref.txt)). Frenet engine, gradient by differences at 6 refined meetings: relative $3\cdot10^{-10}$–$2.5\cdot10^{-6}$, $\partial_r\Theta\le1.6\cdot10^{-10}$ ([review/check_contact.txt](review/check_contact.txt)). **The 1-form is X312's** [nearrows.md (1)](../X312/nearrows.md) ($d\Phi=-\pi\eta_{X312}(r\,d\log X+\tfrac{1-rA}{A^2-1}dA)$ at a meeting, ACCEPTED). New here: the factor $\tfrac\pi4J_s$ and the contact/envelope reading. | — |
| 9 | **Connection formula.** $\sin\Theta=\cosh(c_0'/2)e^{-\pi c^2/16}$, and $(\Theta,c_0')$ are the monodromy coordinates $\sigma=\Theta/2\pi$, $\eta=\tfrac14+ic_0'/4\pi$. Amplitude and phase $B=-ib_+$. | **ACCEPTED** (cited theorem + checked translation) | I read the source PDF, Its–Prokhorov, IMRN 2016 (arXiv:1506.07485v4), eqs (4)–(9): the quotation in structure §6 is exact. After (9) the source adds that the admissible set contains **"all pure imaginary pairs such that $\lvert\alpha\rvert<2$"**; that is the lane's case, $\alpha=-2ir_0$, $\beta=ic_0$, so the hypothesis the lane left open is settled. I redid the translation by hand ($2\pi\sigma=\Theta$, $2\pi\eta=\tfrac\pi2+\tfrac i2c_0'$). My integrator ([review/check_novok.txt](review/check_novok.txt)): on 6 orbits with $\lvert r_0\rvert\le0.85$, the relative difference $\lvert B_{\rm num}-B\rvert/\lvert B\rvert$ falls by $3.99$–$4.00$ per factor 4 in $x$, down to $2$–$6\cdot10^{-5}$ at $x=1.6\cdot10^4$. $\operatorname{Im}\nu\approx10^{-32}$; $b_-=-\bar b_+$ exactly. | Attribution (see Errors). |
| 10 | **QS surfaces not $V$-invariant:** $F=0$, $D_0=0$, $D_1=0$, $F_s=0$. | **ACCEPTED** (exact; reruns identical) | The polynomials match M185 `branches.py` and M278 `curve.txt` ($v\to r$, $W^2\to y$). $V$ in $(A,r,y)$ re-derived in [lax_ref.py](review/lax_ref.py) (4). | Limited reach; see Relation, item 4. $G_s$ not tested. |
| 11 | **Recorded meetings in the new coordinates** (216 of 231 placed on sheets; indices; transversality and non-Legendrian at 7). | **CLAIM** (numerical, float64, on other lanes' float data), spot-checked | [edge.txt](edge.txt) reruns identical (168 s). From full-precision source data, my engine reproduces $1-\lvert r_0\rvert$, the sign of $r_0$ and the sheet index $m$ at 27 of 28 sampled rows on all four arcs, up to $m=166$, with pitch $\le10^{-3}$ ([review/check_rows.txt](review/check_rows.txt)). The 28th row ($\Gamma_1$, $A=1.032594$, $1-\lvert r_0\rvert=4.6\cdot10^{-5}$) defeats my simple tail. My implementation of the exact tail of Lemma 3″ gives the lane's value $4.618143\cdot10^{-5}$, which agrees with the Frenet angle to $2\cdot10^{-11}$ ([review/check_edge.txt](review/check_edge.txt) (a)). | Certified enclosures, if ever needed. |
| 12 | **Frenet cross-check** in the brief's terms. | **ACCEPTED** (numerical) | Superseded by my engine. [frenet_check.txt](frenet_check.txt) reruns identical. | — |
| 13 | **Helix face and edge** (Lemma 3″, Corollary 3‴). | **ACCEPTED** for parts 1–3 and 3‴; the kink-chain picture is heuristic | Proof read; I re-derived the face monodromy $M=-\exp(-\tfrac{i\pi}2(p\sigma_2-u\sigma_3))$. (3.1) is exact. The sawtooth limit holds at $q=10^{-6}$ on 6 face points to $10^{-12}$; the exact tail reproduces the five resolved near-edge rows ([check_edge.txt](review/check_edge.txt)). | — |
| 14 | **Staircase** (Corollary 5′). | **ACCEPTED** (proof); the data statement is a numerical CLAIM | Proof read (zeros continuous on compact parts of $\lvert r_0\rvert<1$). The sheet indices I recomputed agree (item 11). | — |
| — | **(U) and the equivalence.** Closure on strict jets holds nowhere iff (U). | **ACCEPTED** as a reformulation, given 3, 5 and M278 Theorem 1(b) (conditional on (K)) | Closure after $q$ cells $\iff z=0,\ \Theta/\pi=p/q$ (X151; M185 review verdict 1) $\iff J=0,\ r_0=2p/q-1$. | (U) itself is open. |
| — | **"Closure is unstable"; "(U) is of a known hard type, true and unprovable".** Umemura–Watanabe: no leaf is algebraic. | **heuristic** / cited | The instability needs $d\Theta/dt\ne0$ along $\Gamma_j$ at the meetings: numerical, 7 meetings ([qs_vs_p3.txt](qs_vs_p3.txt)). The Siegel–Shidlovskii remark is correct as a statement. | — |
| — | Stokes, Mathieu and Smyth remarks (structure §2). | **CLAIM**, not checked | — | — |

## Errors and overstatements

1. **structure.md l. 255–258 (Corollary 6), result.md row 7.** On the trivial orbit $(r_0,c_0)=(0,0)$, $U\equiv0$, and
   in general wherever $U(x_m)=0$, the point lies on $b=0$. That is the planar limit $A=\infty$, $k_{\min}=0$, outside
   the family. Correct statement: *up to rigid motion and reflection, the closed curves of the family correspond
   bijectively to the triples $(p/q,c_0,m)$ with $U(x_m;2p/q-1,c_0)\ne0$. For $U>0$ the point is the curve itself; for
   $U<0$ it is the mirror image of the curve with data $(1-2p/q,-c_0)$.* "Up to similarity" is harmless (the family is
   normalised by $k_{\max}k_{\min}=1$).
2. **structure.md l. 287 and 296, result.md row 9 and l. 104.** "Novokshenov's connection formula (1985)". Novokshenov,
   Sov. Phys. Dokl. 30 (1985) 666–668, is about the general **real** solution. The lane uses purely imaginary Cauchy
   data ($u=iU$). Its–Prokhorov's (9) covers this case explicitly and credits the complex form to Its–Novokshenov,
   LNM 1191 (1986), to Kitaev, and to the monograph of Fokas, Its, Kapaev and Novokshenov (AMS 2006). Correct
   statement: *the connection formula of Novokshenov in its complex form (Its–Novokshenov 1986; FIKN 2006), as
   stated in Its–Prokhorov, IMRN 2016, eqs (4)–(9); its domain contains every purely imaginary pair with
   $\lvert\alpha\rvert<2$.* That closes the item "hypotheses not checked" in result.md §§3, 6.
3. **Missing attribution, result.md rows 1 and 8, structure §§1, 5.** $\Phi_r=\pi z_0$ and the 1-form of $d\Theta$ at a
   meeting are [X312 nearrows.md §1](../X312/nearrows.md), eq. (1), ACCEPTED in the X312 review. New here are the
   factor $\tfrac\pi4J_s$, the identification of the 1-form as the contact form of 1-jets, and the envelope reading.
4. **result.md §2, "Why no structure links…", and §3.** The invariance test (result 10) checks only the surfaces $F$,
   $D_0$, $D_1$, $F_s$ — not $G_s$, and not whether $\Gamma_j$ lies on some other invariant algebraic surface. The
   stronger statement in Relation, item 4 makes the test unnecessary.
5. **result.md l. 158 (reproduction).** `edge.py` took 168 s, not 15 min. Trivial.

Nothing else is wrong, as far as I checked. In particular the scope of every theorem is stated correctly: arbitrary
real $(A,\omega,\alpha)$ with $A>1$, $\omega>0$, and no QS rows in §§1–6.

## Is anything unfinished?

The lane's documents are final in content. Its **last edits are not committed**:
- the Novokshenov rewrite of result.md and structure.md (`git diff`: 58 lines);
- `novok.py` and `novok.txt`, which are untracked although result.md and structure.md cite them as evidence.

Every other cited file is in git (`git ls-files` on all relative links of both documents). The open items the lane
lists itself remain open: the 15 near-parallel meetings in multiprecision, and the arcs not traced.

## Relation to the graph

1. **New fact (proposed, proved).** *The closure web of the conic family is a Painlevé III structure (M292).*

   Take arclength curves with $K=k^2=A+\sqrt{A^2-1}\cos2\omega(l-l_0)$, $\tau=\alpha-\omega/K$, real constants $A>1$,
   $\omega>0$, $\alpha$; no QS condition. Put $A=\cosh\rho$, $p=\cosh(\rho/2)/\omega$, $q=\sinh(\rho/2)/\omega$,
   $r=\alpha/\omega$, $x=2\sqrt{pq}$, $s=\log x$, $U=\log(p/q)$. Let $\Theta\in[0,\pi]$ be the SU(2) angle of one cell
   (meeting angle up to $\theta\mapsto\pi-\theta$), and $z$ the cell pitch in units of $1/\omega$.
   - (i) $z=2\partial_r\Theta$.
   - (ii) $V=(1-r)p\partial_p+(1+r)q\partial_q+(p^2-q^2)\partial_r$ preserves $\Theta$. Along $V$,
     $U_{xx}+U_x/x+\sinh U=0$ and $r=-xU_x/2$.
   - (iii) Every orbit tends, as $s\to-\infty$, to $(0,0,r_0)$ with $\lvert r_0\rvert<1$; $\Theta=\tfrac\pi2(1+r_0)$.
   - (iv) $z=\pi J$, $J''+J'/x+\cosh U\,J=0$, $J(0)=1$. Its zeros are simple and infinite in number, with
     $x_m<j_{0,m}$.
   - (v) The closed curves correspond bijectively (up to rigid motion and reflection) to the triples
     $(p/q,c_0,m)$ with $U(x_m)\ne0$, where $c_0=\lim(U+2r_0s)$. Each closes after $q$ cells.
   - (vi) At a meeting $d\Theta=\tfrac\pi4J_s\,(dU+2r\,ds)$.
   - (vii) $\sin\Theta=\cosh(c_0'/2)e^{-\pi c^2/16}$ with $c^2=\lim x(U^2+U_x^2)$, and
     $c_0'=c_0-6r_0\log2+2\log\frac{\Gamma((1-r_0)/2)}{\Gamma((1+r_0)/2)}$. This is the complex Novokshenov
     connection formula under $u=iU$ (cited).

   **Grade:** proved (ACCEPTED) for (i)–(vi); (vii) cited theorem with a checked translation.
   **Evidence:** M292 `structure.md` §§1–6; review files `lax_ref.py`/`.txt`, `check_thm`, `check_closed`,
   `check_contact`, `check_novok`. (i) and the 1-form in (vi) were already in X312 `nearrows.md` §1.

2. **For `b99627ae` (proposed addition, ACCEPTED as a reformulation).** On $F=D_0=0$ and $F=D_1=0$ ($\lambda=1$,
   $y=n^2=\omega^2$, $r=I_2/n$), and on M278's $\Gamma_3$, a real point closes after finitely many periods iff
   $J(x)=0$ there and $r_0\in\mathbb Q$.
   - This holds **unconditionally for the P5 loci of `b99627ae`**: it is a statement about the conic family.
   - The extension to all strict fourth-order jets needs M278 Theorem 1(b). That theorem is now conditional on (K)
     alone (M293): M294's review accepts the jet form of `365e972e` at $w_0=0$.
   - $q=1$ never occurs: a second proof, after X312.
   - Closure is the open statement (U).
   - Numerical CLAIM: the 216 resolved recorded meetings lie on sheets $m$ as in result 11; along each of the
     sampled arcs $\Gamma_j$ is transverse, with $d\Theta/dt\ne0$.

3. **Agreement with accepted facts.**
   - The lane's linearised large-$A$ picture reproduces X312's accepted asymptotics. Along $\Gamma_1$, $Ay\to t_*$
     gives $U\approx1/A=\sqrt{2/t_*}/x$. With $r_0\approx-\tfrac12xUJ_1(x)$ at $x\approx j_{0,m}$ this gives
     $\cos\Theta\approx(-1)^{m+1}/(2\sqrt{t_*m})$, X312's formula (my computation).
   - The near-parallel values $1-\lvert r_0\rvert$ (for example $8\cdot10^{-10}$ at $k=5$) agree with X312's singular-end
     asymptotic $\sin\Theta_j\sim2\sqrt{3j}e^{803/2592}(e^2/(36\sqrt3j^{3/2}))^j$: at $j=5$, $1.4\cdot10^{-9}$ against
     $\tfrac\pi2\cdot8\cdot10^{-10}=1.3\cdot10^{-9}$.
   - No fact is contradicted.
   - M185's proposed addition ("zeros of $z$ locally finite") follows from (iv) for any analytic curve not contained
     in $S$.

4. **A stronger form of result 10 (my remark, CLAIM; it rests on the classification as I recall it, which I did not re-read).**
   - A $V$-invariant algebraic surface in $(p,q,r)$ would be a one-parameter family of orbits. Each orbit would solve
     a first-order algebraic ODE in $(x,w,w_x)$, $w=e^{U/2}$, through $p=xw/2$, $q=x/(2w)$, $r=-xw_x/w$.
   - Here PIII has $\alpha=\beta=0$ in the $w$-form. There it has no Riccati (Bessel) family: the condition
     $\pm\alpha\pm\beta\in4\mathbb Z+2$ (Gromak) fails. Its only algebraic solutions are the constants $w^4=1$.
   - By the Umemura–Watanabe classification, the solutions that satisfy a first-order algebraic ODE are the classical
     ones. So **no algebraic surface is $V$-invariant**, and in particular no algebraic first integral exists.
   - The algebraic side ($\Gamma_j$) and the holonomy side (leaves of $V$) thus share no algebraic object beyond $V$
     itself.

## Open questions

1. **(U).** At a real meeting point of $\Gamma_0$, $\Gamma_1$ or $\Gamma_3$, can $r_0=2\Theta/\pi-1$ be rational?
   Equivalently, can the monodromy exponent $\sigma=\Theta/2\pi$ of the attached Painlevé III connection be in
   $\tfrac12\mathbb Q$? (Supersedes X312 REVIEW open question 1 as a formulation.)
2. **Infinitely many meetings on every end where $x\to\infty$.** Is $x=\sqrt2(A^2-1)^{1/4}/\omega$ unbounded on both
   arcs of $\Gamma_3$ and on the large-$A$ end of $\Gamma_0$? If so, those ends carry infinitely many meetings (see
   Tools, item 2); this would upgrade M278 review verdict 9's "numerically infinite".
3. **The near-parallel meetings.** What are the sheet indices of the 15 meetings at the edge $1-\lvert r_0\rvert<10^{-6}$?
   Does $1-\lvert r_0\rvert$ follow the kink-overlap product, and how does it match X312's $\sin\Theta_j$?
4. **Existence of closed literal jets.** Does M278's two-parameter surface $\Sigma$ (literal P5 with shear) contain
   closed curves? On $\Sigma\cap S_m$ the angle varies, so two certified meetings with $\Theta/\pi$ on either side of a
   rational $p/q$ would give one by the intermediate value theorem.
5. Is the sheet index $m$ the eigenvalue index of X312's Jacobi matrix (`jacobi.md` §1)?

## What it answers

- **The brief's question** asked for a structural reason why the meeting angle is or is not rational. The answer is
  correct and as complete as one could hope without a transcendence theorem.
  - The angle is the Painlevé III exponent at the origin. The QS curves are algebraic and transverse to the
    isomonodromic foliation.
  - Rationality is a property of the transcendental Riemann–Hilbert data at transcendental points. So closure is
    reduced to the named statement (U).
  - Decided: $q=1$ (impossible, already known from X312), and that $q=2$ has no extra coexistence obstruction.
  - The data patterns are explained: the limit $\pi/2$ at the large-$A$ ends (with X312's rate), and the near-parallel
    end at the helix resonances $\kappa\in2\mathbb Z$.
- **The premise** was sound. The two observations are correct, and the brief notes predicted this outcome ("likely
  failure point"). The lane delivers the "if it fails" branch, with the reduction.
- **For the round's aim** (Lean, simpler proof): nothing changes. The brief notes already said closure cannot replace
  level six. The value is the jet theorem's closure question, now stated sharply, and a set of exact tools for closure
  questions on the conic family.
- **For the equilibrium problem:** a closed strict fourth-order axis exists iff (U) fails (given (K)). Embeddedness
  remains untested.

## Tools and techniques

1. **Isomonodromy of a curve's frame.** When the Bishop curvature is a two-frequency sum, the cell monodromy is a
   Painlevé III Lax pair. The torsion offset $\alpha$ is the spectral parameter (Sym formula), so the meeting surface
   is the critical set of the quasi-momentum. This gives an exact, global set of coordinates for the closure web:
   $(r_0,c_0,m)$, with the closure web as straight lines on each sheet. It applies to every closure question on this
   family: M278's $\Sigma$, the P4 closures of `bec5ac7b`, and X312's late arcs.
2. **Sturm plus staircase as a certified meeting counter** (my addition, proof in outline from Corollaries 5 and 5′).
   - Let $\gamma$ be a continuous curve in the domain. By Sturm, the number $N$ of zeros of $J$ before the point
     satisfies $N(\gamma(t))\ge\#\{m:j_{0,m}<x(\gamma(t))\}$.
   - $N$ changes only at meetings, by $\pm1$, as long as $r_0$ stays in a compact part of $(-1,1)$. So the number of
     meetings on $\gamma([t_0,t_1])$ is at least $\lvert N(t_1)-N(t_0)\rvert$.
   - Consequently every curve along which $x\to\infty$ carries infinitely many meetings.
   - $J$ and $r_0$ can be enclosed by intervals, using the explicit contraction of Proposition 3′ for the tail. This
     gives cheap certified lower bounds on meeting counts and a completeness check for scans.
3. **The exact edge tail** $1-r_0=\lim\kappa_p$, with error $\le\int q^2$ (Lemma 3″). It resolves exponents down to
   $1-\lvert r_0\rvert\sim10^{-10}$ in float64, where a naive backward integration fails. My first engine failed exactly
   there (row $A=1.032594$).
4. **Connection data in closed form at large $A$** (Novokshenov's formula with phase). Combined with
   $J=\partial U/\partial c_0$, it should give $x_m(\sigma,\eta)$ asymptotically in $m$. That is the large-$A$ image of
   $\Gamma_j$ in monodromy coordinates, with all constants.

## Important

- **Commit the lane's final edits:** `swarm/M292/result.md`, `swarm/M292/structure.md`, and the untracked evidence
  files `swarm/M292/novok.py`, `swarm/M292/novok.txt` (cited in both documents).
- No accepted graph fact is shown wrong or incomplete.
- For the merge:
  - credit X312 `nearrows.md` §1 for result 1 and the 1-form of result 8;
  - restate Corollary 6 with $U(x_m)\ne0$;
  - attribute result 9 to the complex form of the formula (Its–Novokshenov 1986 / FIKN 2006, via Its–Prokhorov 2016).

## Next steps

1. **Closed literal jets on $\Sigma$** (open question 4). This is a short lane with X158's certified closure tool:
   certify two meetings on one arc of $\Sigma\cap S_m$ with $\Theta/\pi$ on either side of $1/2$ (or another simple
   rational), then apply the intermediate value theorem. It turns M278 Proposition 2's numerical closure into a
   theorem. About 2–3 h.
2. **Infinitely many meetings on $\Gamma_3$** (open question 2). The exact end asymptotics of $F_s=G_s=0$ as
   $A\to\infty$ (Newton polygon) show whether $x\to\infty$; then Tools, item 2 applies. About 1–2 h, exact.
3. **The 15 edge meetings in multiprecision** with the exact tail (mpmath, 60 digits), compared with X312's
   $\sin\Theta_j$. About 1–2 h.
4. **Large-$m$ asymptotics in monodromy coordinates** (Tools, item 4). This would describe the meetings of $\Gamma_j$
   at the large-$A$ end with explicit constants. It does not decide (U), but it is the natural form in which (U)
   could be posed to a transcendence specialist.
5. I do not recommend a denominator search or a transcendence attack on (U) inside the project.

## Reproduction

From the repository root:

```sh
bash swarm/M292/review/rerun.sh brief/bishop.py isomono.py exponent.py jfield.py closed.py local.py qs_vs_p3.py \
  frenet_check.py helix.py novok.py sym.py exponent_mp.py meetings.py datacheck.py connection2.py edge_diag.py edge.py
SW_CORES=5 SW_THREADS=1 swarm/sw run M292 swarm/M292/review/lax_ref.py        # exact, 1 s
SW_CORES=5 SW_THREADS=1 swarm/sw run M292 swarm/M292/review/check_thm.py      # 3 s
SW_CORES=5 SW_THREADS=1 swarm/sw run M292 swarm/M292/review/check_closed.py   # ~4 min
SW_CORES=5 SW_THREADS=1 swarm/sw run M292 swarm/M292/review/check_contact.py  # ~10 s
SW_CORES=5 SW_THREADS=1 swarm/sw run M292 swarm/M292/review/check_novok.py    # 67 s
SW_CORES=5 SW_THREADS=1 swarm/sw run M292 swarm/M292/review/check_rows.py     # 38 s
SW_CORES=5 SW_THREADS=1 swarm/sw run M292 swarm/M292/review/check_edge.py     # ~10 s
```

- The rerun of all 17 lane and brief scripts took 780 s on one core
  ([review/rerun/SUMMARY.txt](review/rerun/SUMMARY.txt)); `brief/angles.py` was rerun separately.
- 10 of these 17 transcripts are byte-identical, and `brief/angles.py` is identical too. The other seven differ only in
  the RuntimeWarning lines that the lane's transcripts contain (my rerun writes stderr separately). One exception: in
  `local.py` one finite-difference residual is $3.5\cdot10^{-11}$ against the lane's $5.6\cdot10^{-8}$, both noise.
- `connection.py` was not rerun; `connection2.py` supersedes it.
- The overflow warnings in my own transcripts come from trial steps of the integrator near the mirror end. They do not
  affect the printed values: these agree with the exact identities and with each other to the stated precision.
