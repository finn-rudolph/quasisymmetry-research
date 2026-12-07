Last updated 2026-12-07 by the brief writer of M161 (Claude Opus 5.5, cores 12-15)

# M161 (S3-4 / M149-b screening): notes. No brief written.

**Closest earlier work.** M149 (idea 2: a sum-of-squares certificate $Df+\sum\lambda_iR_i=w|a'|^2$; §4: real
level-4 helices with $h_F<0$, a centre pair and $d\Xi_4\cdot v=0$, `swarm/M149/lane/work/hopf2.py`); M149 REVIEW, Tools
and techniques (the helix test as a necessary condition on a candidate); S3, `rounds/R18/strategy/strategy.tex`
Sec. 3.3 (the test "cannot show that no identity exists"; screening with a kill criterion). Related negative facts:
[43a6f663] (M140: no weak signed identity at critical points of $k$ below order 5), [4334e3e6] (X67: no first-power
identity near a resonant helical jet).

**What is new.** At level 4 the helix test is not only a filter: it is a necessary condition for *existence*, and it
fails.

## First test

S3's literal test (the level-4 linear search at one random constant point, degree as high as fits in 30 min) was not
run, for two reasons found first:
- *It cannot reach a meaningful degree.* At random constants $R_0$ has 479 chart monomials (radial weight $-2..8$),
  and $D^jR_0$ grows about 2.5 times per derivative (1438, 3562, 7925 terms for $j=1,2,3$; weights $[-2-2j,8+j]$;
  `brief/support.txt`). A certificate that uses $R_0$ to cut the 7-dimensional phase space down to points needs
  about seven derivatives, so $f$ in a box of radial width about 30 (order $10^7$ monomials; heuristic count); what
  fits 4 cores and 1 GB for 30 min (a few thousand unknowns) allows $f$ up to radial weight about 6 with one inverse
  power, below the weight 8 of $R_0$ itself. "None found" would be all but certain and would say nothing.
- *A positive answer at random constants would mean nothing.* Integrating by parts, every identity is
  $Df+\Lambda R_0=g$, i.e. $g\in D(A)+I_\infty$ with $I_\infty=(D^jR_0)_j$. At random constants no helix satisfies
  $R_0=0$ and the non-Killing level-4 solutions occur only at special constants (P* [42a45e8c], census [85a384b9],
  heuristic), so $I_\infty$ should be the unit ideal and an identity exists trivially (an emptiness certificate).
  The same holds at level 5 for every reason: by (T) [a282cf5c] and [c398917b] the level-5 invariant variety at any
  fixed constants with $w_0h_F\ne0$ carries only stationary points, so a level-5 identity, where it exists, is a
  certificate of (T) with periodicity as slack, not a new mechanism (my reading, not checked further).

What I ran instead (floating point, `swarm/M161/brief/`, all through `swarm/sw run M161`, under 1 GB, seconds each):

**The obstruction.** Let $P_0$ be a real helix ($D(P_0)=0$, $R_0(P_0)=0$), $J=dD(P_0)$ invertible, with a centre pair
$\pm i\nu$, eigenvector $V$, $dR_0\cdot V=0$ (M149's degenerate helices; real coordinates of the real locus). Expand
any identity $Df+\sum_j\lambda_jD^jR_0=w\,Da\,D(a+\delta t)$ (or $Df+\Lambda R_0=wg$) with $C^2$ coefficients at $P_0$.
Order 1 gives $J^T\nabla f=-\Lambda(P_0)\nabla R_0$. Order 2, evaluated on $x_1(s)=\operatorname{Re}(Ve^{i\nu s})$ and
averaged over $s$ (the Hessian term of $f$ averages to zero since $x_1'=Jx_1$, and $\nabla R_0\cdot x_1\equiv0$):
$$\Lambda(P_0)\,\beta=w(P_0)\,\langle|dDa\cdot x_1|^2\rangle,\qquad
\beta=\tfrac12\langle R_0''(x_1,x_1)\rangle-\tfrac12\nabla R_0\cdot J^{-1}\langle D''(x_1,x_1)\rangle .$$
$\beta$ is the harmonic-0 part of the second-order equations along the mode (M149 REVIEW verdict 9, there for all
rows). With one row the cokernel is one-dimensional, so where $\beta=0$ and $a'$ moves on the mode, **no identity
with $w(P_0)\ne0$ exists at those constants, of any degree**; the same for any right side $\sigma\ge0$ whose quadratic
part is positive on the mode.

**The numbers.** `helix_beta.py`, `check_example.py`: reproduces M149's first example (spectrum, $h_{FF},\ell_{FF},
h_{FFF}$) and gives $\beta=-9.95$ (terms $-115.9$, $-105.9$). `helix_walk.py` (`helix_walk_s2.txt`): 108 points of
random walks on the 4-parameter real family near M149's two examples, $\beta<0$ throughout, $\beta$/scale in
$[-0.061,-0.014]$. `helix_zero.py` (`helix_zero_s3.txt`) finds a zero; `helix_bracket.py` (`helix_bracket.txt`) shows
a transversal sign change on the family: at $\omega=1$, $(t,\operatorname{Re}q,\operatorname{Im}q,\omega_F,\omega_G,
\ell_{FG},\ell_{GG})=(1.59409501,-1.45566318,-1.21260943,5.32658142,-8.57271198,1.21442803,-1.55582729)$,
$h_F=-1.7974$, $h_{FF}=-195.04$, $\ell_{FF}=-151.79$, $h_{FFF}=16038.3$, spectrum $-11.54$, $-0.485\pm4.194i$,
$\pm0.8639i$, $2.675$, $9.771$; $\beta$/scale $=\pm2.1\cdot10^{-4}$ at $\pm0.03$ along the family (linear in the
step; family residuals $\le10^{-12}$), $\langle g_2\rangle=0.029>0$. `beta_fd.py`: finite differences of the field and
of $R_0$ (no analytic Hessians) give $+1.8\cdot10^{-4}$, $-1.6\cdot10^{-4}$ at the two sides. Grade: numerical (double
precision, internally cross-checked); a Krawczyk test on the square system would make it exact.

So the level-4 half of S3-4 is decided without a degree search: no identity of S3's form (any degree, any positive
weight) at the constants of a real hypersurface of degenerate helices with $h_F<0$; in particular no identity
uniform in the constants. The identity sees only the mean of the second-order obstruction; local rigidity can come
from its second harmonic. This is also why the helix test bites at level 4 and not at level 5 (S3 is right there):
with four genuine rows the bracket is a vector, which does not vanish on M149's curves.

## Likely failure point (of the lane as posed)

Level 4: the obstruction above (any degree). Level 5: nothing kills it, but existence is inherited from the local
theorem, so the search is for a low-degree Nullstellensatz certificate of (T); the supports above make one far out of
reach, and a random-constant search cannot tell it from an emptiness certificate.

## Recommendation

Do not launch S3-4 as posed; close M149-b for R18. The kill criterion is met by the argument above, not by a
degree bound. It serves R18's aim only by closing a door the user cared about, with a reason.

Optional, small (M161-a, Opus, 2 cores, 1 h, repository): certify one $\beta=0$ helix (square polynomial system:
helix parameters with three fixed, $\nu$, $V$; Krawczyk in mpmath) and write the obstruction lemma (one page) as a
negative fact beside [43a6f663] and [4334e3e6]; reuse `swarm/M161/brief/helix_beta.py`. Not needed for (N).

Outside the task: the $\beta=0$ helices are where the level-4 system's second-order mean obstruction vanishes; for
Q8 [4b1dee36] (level-4 periodic orbits in $\Xi_4=$ const) they are the first place to look (the second harmonic is
then the remaining second-order condition).

Against the problem as given: no brief; S3's degree search replaced by a degree-free necessary condition; corrected
two premises (a positive at random constants would be an emptiness certificate, not "the huge result"; the helix
filter does decide existence at level 4).
