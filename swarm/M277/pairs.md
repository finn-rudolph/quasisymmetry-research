# Transported pairs with shear at third order: three conventions, and the complete list on conics

Lane M277, 20 December 2026, in answer to ORCH's note of 07:55 (M278's pitfall). Scripts:
[pairs_shear.py](pairs_shear.py) (X87 engine, exact over $\mathbb Q$; outputs in [pairs/](pairs/)),
[pairs_analyze.py](pairs_analyze.py) → [pairs_analyze.txt](pairs_analyze.txt) (reduction, real points, and the check
with X162's engine), [pair_parts.py](pair_parts.py) → [pair_parts.txt](pair_parts.txt).

## 1. The three conventions

The first pair $(a,b)$, $D(a+ib)=in(a+ib)$, is the kernel of the transport of $\beta_1$; the second pair $(c,d)$,
$D(c+id)=2in(c+id)$, that of $\beta_2$. The shear $j_2$ meets a pair of degree $j$ first in the radial force equation
of degree $j+2$ (the term $j_2\,q\,R\,\ker_j$), which has no periodic solution unless it is balanced.

| Convention | What is imposed | Pairs and shear |
|---|---|---|
| **literal** | only the rows $Q_2,C_{32},Q_3$ (they read $b$ through degree 3 and $\beta$ through degree 2) | independent unknowns |
| **plateau** | X162's `raw(plateau=True)`: a pair is admitted only with $j_2=0$ | all entries of `components.json` before 08:30 with a pair |
| **radial** | literal, and the radial equation $(D+\omega R)H=p_\psi(S-S_*)$ of [X166 core.md (3)](../X166/core.md) solvable in periodic functions through degree $b_*$, where $b_*=3$, and $b_*=5$ if $\mathrm{pp}=0$ | first pair $\ne0\Rightarrow j_2=0$ (always, $1+2\le3$); second pair $\ne0\Rightarrow j_2=0$ **only if** $\mathrm{pp}=0$ ($2+2\le b_*$ needs $b_*=5$) |

The radial convention is the one that follows from "$|B|$ is quasisymmetric through $r^3$ for an actual equilibrium
with a closed axis" by X166 §2 (CLAIM there). Under it a second pair with shear is **allowed** when
$\mathrm{pp}\ne0$: the degree-4 radial equation then has the free non-symmetric part of $b_4$ on its right side.

*Why the radial convention reads as stated (by hand from the transport equation of
[X162 cartesian.py](../X162/cartesian.py), `data`; not machine-checked).* The equation is
$(D+nR)\beta_m+j_2\,q\,R\beta_{m-2}=\mathrm{rhs}_m$, with $\mathrm{rhs}_3=\mathrm{pp}\,S_3+\mathrm{pp}_2\,qS_1$ and
$\mathrm{rhs}_4=\mathrm{pp}\,(S_4-\overline{S_4})+\dots$, $S=(G+\omega I)/b^2$.
- *Degree 3.* With $b$ independent of $l$ through degree 3, $\mathrm{rhs}_3$ is independent of $l$. The first pair
  contributes $-j_2\,q\,R\ker_1=-j_2\,q\,(bu-av)$, which is in the kernel of $D+nR$ on $q\cdot$(index 1): the solution
  is $\beta_3\ni q\operatorname{Re}[\,i\,j_2\,z_1\,l\,e^{inl}(u-iv)]$, secular in $l$. Periodicity gives $j_2z_1=0$.
- *Degree 4.* The same resonance, $-j_2\,q\,R\ker_2$, but now $\mathrm{rhs}_4$ contains $-2\,\mathrm{pp}\,b_4$ and
  $b_4$ is not constrained at third order. The resonant term is cancelled exactly by the fourth-degree strength term
  $$
   \delta b_4=-\frac{j_2}{2\,\mathrm{pp}}\,q\,R\ker_2=-\frac{j_2}{\mathrm{pp}}\,q\,\big[d\,(u^2-v^2)-2c\,uv\big],
  $$
  which has zero angular mean and oscillates along the axis with the pair. So for $\mathrm{pp}\ne0$ **a second pair
  with shear is a third-order solution whose fourth-degree strength must contain this symmetry-breaking term**; for
  $\mathrm{pp}=0$ nothing can cancel it and $j_2z_2=0$. (This is consistent with M278: at fourth order the same
  family needs $j_2=0$ or leaves the strict notion.)

**Fact (exact, [pair_parts.txt](pair_parts.txt)).** In X162's rows with free shear and both kernels,
$$
 Q_2\ni\tfrac23\,(p\,a+n\,b),\qquad C_{32}\ni-\tfrac12 d+(\text{21 terms linear in }a,b),\qquad
 Q_3\ni 2p\,c+3n\,d+\tfrac{1}{2K}a^2+(\text{91 terms linear in }a,b),
$$
and **no monomial contains both $j_2$ and a pair variable**. So at literal P4 the shear and the pairs do not interact;
the plateau convention is the slice $j_2=0$ of the literal one.

**Proposition G (pairs are read off from the defects of the particular rows; exact, on every orbit).** Write
$Q_2^\circ,C_{32}^\circ,Q_3^\circ$ for the rows without pair terms, at the same orbit and constants.
- *Second pair alone.* Literal P4 holds iff
  $$
   Q_2^\circ=0,\qquad (D^2+4n^2)\,C_{32}^\circ=0,\qquad Q_3^\circ+\frac{2p}{n}\,DC_{32}^\circ+6n\,C_{32}^\circ=0,
  $$
  and then $d=2C_{32}^\circ$, $c=DC_{32}^\circ/n$. So a second-pair solution is a solution of the *particular*
  second-order row whose $C_{32}$ defect is a sinusoid of frequency $2n$; the particular branch is $C_{32}^\circ=0$.
- *First pair.* $p\,a+n\,b=-\tfrac32Q_2^\circ$ and, differentiating with $a'=-nb$, $b'=na$,
  $(p'+n^2)\,a-np\,b=-\tfrac32DQ_2^\circ$; the determinant is $-n(p^2+p'+n^2)$, so where it is nonzero the pair is
  an explicit function of the $Q_2$ defect and its derivative, and its transport and the rows $C_{32},Q_3$ (which
  then contain it, $Q_3$ quadratically) are the conditions.

(Immediate from the displayed pair parts and $c'=-2nd$, $d'=2nc$.) This reduces the transported branch on any orbit
to conditions on the particular rows; it was not exploited further here.

## 2. Theorem F: conics with pairs, literal P4

Conic: $K=A+e\cos2\omega l$, $\sigma=D\log k/\omega$, $\tau=J-\omega/K$, $I_2=J+(n-\omega)A$; $\lambda=n/\omega$,
$W=\omega$. Put $\xi+i\eta=(K-A)+i(-kk'/\omega)=e\,e^{2i\omega l}$.

**Theorem F (exact; two engines for the four families, internally checked).** On a conic, a nonzero pair satisfies
literal P4 only in the following four cases, and never two pairs at once.

| | pair | $\lambda=n/\omega$ | form | literal family | dim | plateau slice ($j_2=0$) | radial convention |
|---|---|---|---|---|---|---|---|
| **S+** | second | $1$ | $(c+id)=iV(\xi+i\eta)$ | all $(n,A,I_2,j_2)$; $V=\tfrac n4(1-2AI_2^2)-j_2$ | 4 | `t_second` (dim 3) | all members with $\mathrm{pp}\ne0$; at $\mathrm{pp}=0$: $j_2V=0$ |
| **S−** | second | $-1$ | $(c+id)=(U+iV)(\xi-i\eta)$ | conics with $H_{-1}(A,W,I_2)=0$ (X31's condition at $\lambda=-1$); $U,V$ **both free** | 4 | $H_{-1}=F_{-1}=0$, a real curve of conics, $U,V$ free (dim 3) | as S+ |
| **F−** | first | $-2$ | $(a+ib)=iV_1(\xi-i\eta)$ | **every** conic with $\omega=-n/2$: all $(A,W,I_2)$ | 3 | `t_first` (dim 2) | `t_first` only |
| **F+** | first | $2$ | $(a+ib)=iV_1(\xi+i\eta)$ | $(A,W,I_2)$ and a real root $\mathrm{pp}$ of a quadratic | 3 | $\Phi(A,W,I_2)=0$, real surface with $V_1\ne0$ (dim 2) | the plateau slice only |

Details (complete expressions in `pairs/pairs_<λ>_<pairs>_shear.json`, key `solved`):

- **S+.** $U=0$; $b_{11}=0$, $c_{21}=c_{03}$, $b_{20}=b_{02}+\tfrac12$, $c_{30}=c_{12}+\tfrac16$, and
  $b_{02},\mathrm{pp},c_{12}$ are M23's (Theorem 6); only $I_4$ and $V$ contain $j_2$:
  $I_4=I_4^{\rm M23}+A\,(j_2-j_2^{\rm M23})$, $V=j_2^{\rm M23}-j_2$, $j_2^{\rm M23}=\tfrac n4(1-2AI_2^2)$.
  `m23` is $V=0$, `t_second` is $j_2=0$. This is X152 §4.2's "shear compensation" and the degree-3 instance of the
  exact-gradient trade of [X166 core.md §4](../X166/core.md) ($j_2\mapsto j_2+\delta$, $I_4\mapsto I_4+A\delta$,
  $V\mapsto V-\delta$); M278 found the same line one order up (`swarm/M278/quad_shear.txt`).
- **S−.** The only remaining equation is X31's $H$ at $(n,\omega,J)=(-W,W,I_2+2AW)$, unchanged by the pair. The pair
  enters only through $c_{21}-c_{03}=U/(3W)$ and $c_{30}$ (affine in $V$; $c_{12}$ follows $c_{30}$). $j_2=-\tfrac W4F_{-1}$,
  $F_{-1}=40A^3W^2+40A^2I_2W+10AI_2^2+56AW^2-48I_2W-25$; $\mathrm{pp}$, $b_{20}$, $b_{02}$, $I_4$ are X31's.
  So on every $\lambda=-1$ member of `x31` the second pair is a free two-parameter addition, traded against the
  third-degree strength coefficients. X152 §4.1 removes this case at the next level ($C_{42}[4,0]=-48n^3/5$).
- **F−.** $b_{11}=0$ and $U_1=0$ (the factor $D=54A^4W^2+36A^3I_2W+6A^2I_2^2+72A^2W^2+12AI_2W+5A+2I_2^2+18W^2$ is
  positive); $b_{20}$ is solved from $Q_3[0,0]$ (coefficient $12W^2D$); then
  $$
   V_1=\frac{2\,H_{-2}(A,W,I_2)}{W\,D},\qquad j_2=-\tfrac W2\big(63A^3W^2+42A^2I_2W+7AI_2^2+81AW^2-54I_2W-14\big),
  $$
  with $H_{-2}$ = X31's $H$ at $\lambda=-2$. So **the pair amplitude is X31's obstruction**: `x31`$\cap\{\lambda=-2\}$
  is $V_1=0$, and `t_first` is $j_2=0$ (its condition $14=W^2D_*$).
- **F+.** $U_1=0$, $b_{11}=0$; $C_{32}[0,0]$ is a quadratic in $\mathrm{pp}$ with leading coefficient $-1$; real roots
  exist on an open set of $(A,W,I_2)$ and not on another (four sample points, two with two real roots, two with
  none); $V_1=(8A^4W^4-16A^3I_2W^3+8A^2I_2^2W^2+16AI_2W^3-6AW^2-8I_2^2W^2+4I_2W-8W^4-\mathrm{pp})/(2AW)$.
  On the plateau a second quadratic ($Q_3[2,0]$) gives $\mathrm{pp}$ rationally and one equation $\Phi(A,W,I_2)=0$;
  2252 real grid points with $1<A<5$, all with $V_1\ne0$ (numerical). X152 §4.1 removes $R=\tfrac12$ at the next level
  ($Q_4[4,0]=6V_1n^3/5$).

*Proof.* (i) *Frequencies.* On a conic all pair-free terms have period $T=\pi/|\omega|$. If the first pair is not
$T$-periodic, its part $\tfrac23\operatorname{Re}[(p-in)z_1e^{inl}]$ of $Q_2$ has Floquet multiplier $e^{inT}\ne1$
and must vanish by itself (for multiplier $-1$ this would need $p=n\tan(nl+c)$, unbounded); $p-in\ne0$, so $z_1=0$.
Hence $\lambda\in2\mathbb Z$ for the first pair. Then all first-pair terms are $T$-periodic, and the part
$-\tfrac12\operatorname{Im}[z_2e^{2inl}]$ of $C_{32}$ gives $z_2=0$ unless $\lambda\in\mathbb Z$.
(ii) *Degrees.* With $d_1=\lambda/2$, $d_2=\lambda$ the pairs are $z_h(\xi\pm i\eta)^{|d_h|}$, of Laurent degree
exactly $2|d_h|$ in $k$. The pair-free rows have degree $\le2$ in $k$ on a conic. Computed: for $d_2=\pm2,\dots,\pm5$
the top coefficients of $C_{32},Q_3$ are nonzero constants times $U,V$ (so the second pair vanishes), and for
$d_1=\pm2,\pm3,\pm4$ those of $Q_2$ (so the first pair vanishes); at $\lambda=\pm2,\pm4$ with both pairs symbolic the
second pair vanishes. For larger $|d|$ the same count is X152 §4 ("compare highest powers"); **not recomputed here
beyond $|d|\le5$.** (iii) The four remaining cases are solved exactly by `pairs_shear.py` (monomial pivots, then the
displayed non-monomial steps in `pairs_analyze.py`). $\square$

*Checks.* The solved constants and pair amplitudes of all four families (literal), and of the two new plateau
slices, were substituted into **X162's independent rows** with free shear and both kernels, on the conic in 40-digit
arithmetic, at 2–4 real parameter points each: $|\text{row}|/|\text{largest term}|\le2\cdot10^{-39}$, 13 points, all
pass ([pairs_analyze.txt](pairs_analyze.txt)). Controls inside the same computation: S+ at $j_2=0$ reproduces
`t_second`, F− at $j_2=0$ reproduces `t_first`'s condition, S− and F− at zero amplitude reproduce X31's $H$ exactly.

## 3. What this changes in the classification

1. **Coverage.** `components.json` before 08:30 listed pairs only in the plateau convention, and only `t_first`
   ($\lambda=-2$) and `t_second` ($\lambda=1$). That list was incomplete **even in the plateau convention**: the
   plateau slices of S− (second pair at $\omega=-n$) and F+ (first pair at $\omega=n/2$) are real families at third
   order. Both are known to X152 §4.1 as cases that die at level 4; they had not been recorded as third-order
   solutions.
2. **M278's pitfall, one order down.** A first pair with shear at literal third order exists on every
   $\omega=-n/2$ conic (F−, three parameters) and on $\omega=n/2$ conics (F+). Under the radial convention these
   reduce to their plateau slices.
3. **A second pair with shear is not a convention artefact when $\mathrm{pp}\ne0$**: S+ and S− pass the radial
   convention too. In particular `m23` and `t_second` are two points of one line ($j_2$ free) over every M23 conic,
   and every **closed** M23 conic (M23 §8; three certified in X31 closure_proof.md, with
   $\mathrm{pp}=-0.666,-0.336,+0.079$) carries that whole line: closed third-order solutions with an active second
   pair and nonzero shear. The line is the exact-gradient trade of X166 §4, so its members share the geometry through
   the degrees tested; they separate at fourth order (M278's surface $\Sigma$).
4. Every entry of `components.json` now states its convention.

**Remark (constant data).** On Killing data (constant $k,\sigma,\tau$) no pair is active in any convention: all
pair-free terms are constant, the first pair enters $Q_2$ as $\tfrac23\operatorname{Re}[(p-in)z_1e^{inl}]$ and then the
second enters $C_{32}$ as $-\tfrac12\operatorname{Im}[z_2e^{2inl}]$, so $z_1=z_2=0$. (Exact, from the pair parts.)

## 4. Closed members (numerical, float64; twelve certified)

[closed_pairs.py](closed_pairs.py) → [closed_pairs.txt](closed_pairs.txt) evaluates each family's condition along
the closed conic geometries of [forcefree_scan.py](forcefree_scan.py) (14 rational angles $\pi p/q$, $q\le7$,
$\rho=J/\omega\in[-2,2]$; 22 curves, 1781 points), polishes sign changes by Newton and integrates the whole curve.

- *Control.* M23 force-free ($n=\omega$, $\mathrm{pp}=0$): for $q=3$ the member is at $I_2/n=0.365553$,
  $A=1.965108$, $\omega=0.810896$, between M23's values at $I_2/n=0.2$ ($\mathrm{pp}<0$) and $0.4$
  ($\mathrm{pp}>0$), as M23 §8 states.
- **S+**: every closed M23 conic, for every $j_2$ (no computation needed).
- **S−** ($\omega=-n$, $H=0$): 13 isolated closed geometries found, six polished, e.g. $p/q=1/4$:
  $A=1.160675859$, $\omega=0.435369773$, $J=0.520339648$, $I_2=-0.49030672$, $\mathrm{pp}=-0.224536$,
  $j_2=-0.077171$, $2w=-4$; closure of the whole curve $4\cdot10^{-12}$. In all six $\mathrm{pp}\ne0$ (one has
  $\mathrm{pp}=-0.0008$), so they are admissible in the radial convention, each with a free two-parameter second pair.
- **F+ on a plateau** ($\omega=n/2$, $j_2=0$): 38 sign changes of $\Phi$, six polished (eight Newton runs did not
  converge: no result for those), e.g. $p/q=1/3$: $A=2.081924010$, $\omega=0.933741968$, $J=-0.322949969$,
  $n=1.86748394$, $I_2=1.62102985$, $\mathrm{pp}=-8.943926$, $V_1=6.895809$, $w=3$; closure $2\cdot10^{-12}$.
  **Closed third-order solutions on a plateau with an active first pair at $\omega=n/2$**: not in any list before.
- **F− on a plateau** (`t_first`): two closed geometries in the scanned range, at $p/q=4/5$ and $5/6$ ($w=-5,-6$),
  consistent with X165's closed members at large $m$.
- The crude embedding test (least distance between non-neighbouring points on $300q$ points against 2 % of the
  diameter) passes for most of them and fails for some; it proves nothing either way.

**Proposition I (interval arithmetic, internally checked).** *There are closed, embedded third-order solutions on a
plateau ($j_2=0$) with an active first pair:* two members of F+ ($n=2\omega$, $I_2=J+\omega A$, $\Phi=0$), each
inside the stated box:

| $p/q$ | $A$ | $\omega$ | $J$ | $I_2$ | $\mathrm{pp}$ | $V_1$ | $w$ | length |
|---|---|---|---|---|---|---|---|---|
| 1/3 | 2.0819240099025267084 | 0.9337419683668488604 | −0.32294996921166004942 | 1.621029853784928178 | −8.94392561324 | 6.89580885706 | 3 | 10.093557192522559682 |
| 1/4 | 1.4974260665268326026 | 0.8687119879355737510 | −0.40976042239124087216 | 0.8910715526478305887 | −6.50459552074 | 3.74371910384 | 4 | 14.465519975408848791 |

*Proof* ([closed_certify.py](closed_certify.py), [closed_certify.txt](closed_certify.txt)): as Proposition H of
[classification.md §7](classification.md): a Krawczyk test with $\rho$ an interval gives a continuous branch of
closed geometries; $\Phi$ has opposite signs at the two ends ($\mp1.2\cdot10^{-16}$, $\mp3.3\cdot10^{-18}$, errors
below $10^{-23}$); on the whole box the leading coefficient of $C_{32}[0,0]$ in $\mathrm{pp}$, the denominator of
$\mathrm{pp}(A,W,I_2)$ and $V_1$ are certified nonzero. That $\Phi=0$ with these constants is third order on a
plateau is Theorem F (the two equations left by the exact run `pairs/pairs_2_1_plateau.json`). Embedding: X31's test
on the whole box. $\square$

At the refined midpoints X162's rows with the kernels vanish to $5\cdot10^{-32}$ and $j_2$ comes out as $10^{-30}$
([closed_check_rows.txt](closed_check_rows.txt)). **Both are certified unknotted**: each winds exactly once about a
line with angular momentum of one sign on the whole box ([unknot_certify.txt](unknot_certify.txt); see
[classification.md §7](classification.md)). They are admissible in all three
conventions; at fourth order X152 §4.1 removes them.

**Proposition I′ (interval arithmetic with a tail bound of this lane, not reviewed).** With the generalised tail
bound of [closed_certify2.py](closed_certify2.py) (see [classification.md §7](classification.md), Proposition H′):

*F+ on a plateau*, four more closed, embedded members with $V_1\ne0$
([closed_certify2_fp.txt](closed_certify2_fp.txt)):

| $p/q$ | $A$ | $\omega$ | $J$ | $\mathrm{pp}$ | $V_1$ | $w$ | shape (numerical) |
|---|---|---|---|---|---|---|---|
| 1/3 | 1.3796738119261201924 | 0.7874713046281128701 | 0.66350223100904084159 | −4.75965714702 | 4.55203757042 | 3 | closed 2-braid (certified); trefoil |
| 2/3 | 3.2434332496859334753 | 0.49357040415396405420 | −0.35222608121230874474 | −1.08902330930 | 1.75995688894 | 3 | winding −1, unknotted |
| 1/4 | 1.2183120270674104472 | 0.67528610829109798508 | 0.56322820476322427975 | −2.31576240466 | 2.48695602301 | 4 | closed 3-braid (certified); 8 crossings of one sign, determinant 3 (as the torus knot (3,4)) |
| 3/4 | 2.1819689860826459082 | 0.42082170393244679162 | −0.37983541035228551731 | −0.415662261815 | 0.389780625605 | 4 | winding −1, unknotted |

*S−* ($n=-\omega$, $H=0$; second pair free, shear $j_2$ as on `x31`), six closed geometries, each with
$\mathrm{pp}$ certified nonzero, so admissible in the radial convention
([closed_certify2_sm.txt](closed_certify2_sm.txt)):

| $p/q$ | $A$ | $\omega$ | $J$ | $\mathrm{pp}$ | $j_2$ | $2w$ | embedding; shape (numerical) |
|---|---|---|---|---|---|---|---|
| 1/4 | 1.1606758585961574006 | 0.43536977294679077854 | 0.52033964809432054990 | −0.224535948584 | −0.0771706287293 | −4 | **certified embedded**; closed 5-braid (certified); 16 crossings of one sign, determinant 5 (as the torus knot (4,5)) |
| 3/4 | 1.6296212633009390827 | 0.33979480296536830837 | 0.32424525913582318669 | 0.227495748904 | −0.00209498752814 | −4 | **certified embedded** (midpoint curve + perturbation bound); winding 3, shape not determined (the determinants of the projections disagree) |
| 1/5 | 1.0252207697879635587 | 0.62534141842971708677 | 0.61088727818245407351 | −0.770996248015 | −3.35000551802 | −5 | **certified embedded**; closed 4-braid (certified); 15 crossings of one sign, determinant 5 (as the torus knot (4,5)) |
| 1/5 | 1.1335620215860339584 | 0.45110014511640973868 | 0.54420867697384542240 | −0.284452532582 | −0.184431763418 | −5 | undecided: passes within 0.001 of its symmetry axis |
| 4/5 | 1.6184047075343060769 | 0.33622832297134575537 | −0.120979721299649195709 | 0.417151837083 | −0.420222405057 | −5 | **certified embedded** (midpoint curve + perturbation bound); winding −1, **unknotted** (numerical: a projection with four crossings and determinant 1) |
| 4/5 | 1.5837692478730478752 | 0.28373233810051166094 | 0.46002743104412581695 | −0.000808838911061 | 0.605311390997 | −5 | **certified embedded** (midpoint curve + perturbation bound); winding −1, determinant 1, knot type not determined |

For the rows marked "midpoint curve + perturbation bound" the enclosure of the long curve with parameter balls
became too wide in `closed_certify2.py` ($a>5$); [embed_thin.py](embed_thin.py) → [embed_thin.txt](embed_thin.txt)
runs the same test on the curve with the midpoint parameters and transfers it to the box by
$|x_\theta-x_{\theta_0}|(t)\le\delta\,(t^2/2+a_{\max}t^3/6)$ (the frame equation is an isometry; derivation in the
file header; here the bound is below $10^{-15}$). So **closed, embedded third-order solutions with a second pair and
nonzero shear at $\mathrm{pp}\ne0$ exist off M23's conic**: five are certified, and one of them (the first $4/5$
row) is unknotted (numerical). The generalised tail bound agrees with X31's independent mpmath integrator to
$4\cdot10^{-61}$ at four parameter points outside X31's range ([tail_check.txt](tail_check.txt); a check, not a proof).
All ten members of this proposition pass X162's rows with the
kernels at 40 digits ($\le10^{-30}$, [closed_check_rows2.txt](closed_check_rows2.txt); S− with the pair values
$a_{2C}=0.37$, $c_{30}=-0.21$). Shapes: [knot_type2.txt](knot_type2.txt).

## 5. Open

- Pairs on orbits that are not conics (all conventions).
- Closed members: §4 is a numerical scan for $q\le7$, $|\rho|\le2$; no certificate, no embedding proof, and the
  literal families F−, F+ (curves of closed members per rational angle) were not followed.
- The degree count for $|d|>5$ rests on X152 §4.
