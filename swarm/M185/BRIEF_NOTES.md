# M185 brief notes · spatial closure at P5 with nonzero pressure slope

**Verdict: no launch.** The first test shows that no structure available at P5 decides the question. Both
remaining families contain genuine meeting points of the two extremal normal lines at nonzero slope. At each such
point a closed axis exists exactly if one specific angle is a rational multiple of $\pi$. The meeting points form a
discrete set, numerically infinite, and the angles show no algebraic structure. No finite computation can settle that,
and the X165 helix route does not apply at P5. All these candidates already fail at P6. No `BRIEF.md` is written.
Alternatives are given at the end.

## The problem as posed

[b99627ae](../../knowledge/graph/b99627ae.md) asks: for $A>1$, $x=n^2>0$, $p_\psi(0)\ne0$, do the real P5
families close after finitely many intrinsic periods, and can the closed curve be embedded? Both families share the
M23 geometry $K=k^2=A+\sqrt{A^2-1}\cos 2nl$, $\tau=I_2-n/K$, $\sigma=Dk/(nk)$, in the variables $(A,r=I_2/n,x)$:

- $\Gamma_0$, the particular branch: $F=D_0=0$ ([3a5e47e5](../../knowledge/graph/3a5e47e5.md), [M23 §7](../M23/theorem.md#L201));
- $\Gamma_1$, the quadratic branch: $F=D_1=0$, $V\ne0$ ([cba99382](../../knowledge/graph/cba99382.md), [X164 controls](../X164/controls.md)).

The other P5 alternatives are already nonclosing: the $a=2$ point (3a5e47e5), the cubic-first geometry
([ad58b373](../../knowledge/graph/ad58b373.md)) and the four $p_\psi(0)=0$ geometries
([4211353a](../../knowledge/graph/4211353a.md)).

**Both returns at once.** $k$ and $\tau$ are even about each extremum. One cell is therefore the product
$H_2H_1$ of the half-turns about the principal normal lines at consecutive extrema
([X151 periodic.md](../X151/periodic.md#the-spatial-test), [M23 §8](../M23/theorem.md)). Position and frame both
return after $q$ cells, i.e. $(H_2H_1)^q=\mathrm{id}$, exactly when the lines meet at an angle $\theta=\pi p/q$, or
when they coincide. M178's power-map criterion and rank two at a nonidentity closure
([M178 REVIEW](../M178/REVIEW.md#one-cell-its-powers-and-the-differential)) say the same thing. Closure is one real
condition (the lines meet, triple product $z=0$) plus one **arithmetic** condition (the angle is rational).

**Dimension count.** $\Gamma_0$ and $\Gamma_1$ are curves. The meeting condition cuts them to discrete points, so
no parameter remains to move the angle. Across the orders:

- P4: the families have at least two parameters. One is spent on the meeting condition and the other sweeps the
  angle through every $\pi/m$, so closed embedded axes exist (X165 helix).
- P5 at $p_\psi(0)=0$: the families are zero-dimensional, and an exact certificate shows nonclosure (X164).
- P5 at $p_\psi(0)\ne0$: one-dimensional families, so closure is arithmetic.
- P6: no moving data remain ([b2332274](../../knowledge/graph/b2332274.md), [1c5c866f](../../knowledge/graph/1c5c866f.md)).

## Closest earlier work

- **M23 §8 (round 3, CLAIM):** on $F_4=D_4=0$ (that is $\Gamma_0$), two meeting points with angle/$\pi$
  0.2858197287 and 0.6557252128, and "no closed fourth-order axis was found". Reproduced here.
- **X164** ([REVIEW](../X164/REVIEW.md#open-questions-and-next-steps), [controls](../X164/controls.md)): F, $D_0$,
  $D_1$, pp, V; the four $p_\psi(0)=0$ geometries are certified nonclosing with the same half-turn reduction.
- **X165 REVIEW_1 open question 3** ([helix](../X165/REVIEW_1.md#4-examples-and-return)): proposes looking for a
  returning helix frame on the P5 quadratic branches. The same review notes that P4 gives no such parameter freedom
  at P5.
- **M178** ([REVIEW](../M178/REVIEW.md)): the general closure criterion and the warnings (no automatic `closed` flag;
  handle the identity and half-turns separately). The half-turn reduction makes its tool unnecessary here.

## First test

Scripts and transcripts are in `brief/`; everything ran through `swarm/sw run M185`, one thread, 2 GB.

| Check | Grade | Result |
|---|---|---|
| [helix_end](brief/helix_end.txt) | exact over $\mathbb Q$ | At $A=1$, $F=8r-3$, so every finite-$x$ end has $r=3/8$. $\Gamma_0$ has none, since $459x^2-792x+8192$ has no real root. $\Gamma_1$ has one: $135x^2-1764x-1024=0$, $x\approx13.62$, $p_\psi=3.41$. The helix frame returns over a half cell only for $x=64/(256j^2-25)\le 64/231$. At this end $w/(2n)=0.3406$, so the lines are skew there. **The X165 route has no foothold at P5.** |
| [scan](brief/scan.txt), [scan2](brief/scan2.txt) | numerical, float64 (DOP853, rtol $10^{-12}$) | Traces $\Gamma_j$ as zero contours of $D_j(A,r,x_\pm(A,r))$ and follows z and $\theta$ along them. **$\Gamma_0$** meets the lines at nonzero slope at $(A,\theta/\pi,p_\psi)\approx(1.5695,0.714180271,0.212)$, $(2.8830,0.344274787,0.068)$, $(4.7763,0.404980158,-0.0017)$, $(1.0232,0.971064839,-7.40)$. The first two reproduce M23 to its 10 digits. **$\Gamma_1$** does so at $(1.05535,0.945835747,-4.64)$ and $(1.05100,0.0022845,-2.73)$. Toward the end $A\to1$, $x\to0$ there follows a sequence in $r\approx-4.7,-6.7,\dots,-32.7$ with nearly parallel lines, $\theta/\pi$ within $2.4\cdot10^{-5}$ of 0 or 1 (within $3\cdot10^{-7}$ from $r\approx-6.7$ on). On the branch $A\ge1.119$ there are 22 meeting points between $A=4.85$ and $24.8$, with $\theta/\pi$ alternating 0.398–0.433 and 0.566–0.602 and apparently tending to $1/2$, at $p_\psi\in(-0.037,-0.005)$ and $V\ne0$. Both sequences continue past the frame cap. |
| [signs](brief/signs.txt) | exact sign test (Arb), internally checked | For one meeting point per family, z has opposite signs at two exact algebraic points of $\Gamma_j$ (rational $A$, $r$ isolated to $10^{-40}$). Both points have $p_\psi\ne0$ and $\lvert\cos\theta\rvert<0.99$. Hence each family has genuine meeting lines that are neither parallel nor coincident at nonzero slope. That both points lie on one smooth arc is checked only numerically. |
| [conserved](brief/conserved.txt) | exact linear algebra at two rational points | No constant spatial vector has frame components $f(k)+k'g(k)$ with Laurent $f,g$ of degree $\le6$. With such a vector (as for Kirchhoff rods), pitch and angle would be algebraic residue integrals and closure would be decidable. The infinitely many pitch zeros found on single branches also rule out an algebraic pitch. |
| [cf](brief/cf.txt) | float | At the four $\Gamma_0$ points the 12-digit angles exclude closure with fewer than about $7\cdot10^4$ cells. More digits raise this bound but never exclude every $q$. |

Both scans stopped at their time limits (3000 s and 1700 s), so those runs are unfinished. The sheets on which
everything above was found are complete: $\Gamma_0$ sheet $+$ and $\Gamma_1$ sheet $+$. The $\Gamma_0$ and $\Gamma_1$
sheet $-$ were never finished. Frames whose half-cell rotation size exceeds 60 (scan2) or 400 (scan) were not
computed. On $\Gamma_0$ near $A\approx1.0001$ one sign change of z with $\theta\approx10^{-7}\pi$ remained
unresolved in float64. `brief/branches.py` supplies the polynomials and the frame for the other scripts. Its own run
was stopped after the validation lines in [branches.txt](brief/branches.txt).

Two further possible ways out do not work.

- **Embeddedness.** For $\theta=\pi p/q$ the $q$-cell curve generically has no double points. Near-parallel meeting
  points give large polygon-like curves, embedded by the X165 chord argument. For $p>1$ the curve is of torus type,
  and it self-intersects only if a double point of its meridian loop sits at a shift in $\frac1p\mathbb Z$ of the
  cell, which is again a measure-zero coincidence. So embeddedness cannot remove the candidates.
- **The X151 moment test** certifies nonzero pitch, so it is silent at meeting points. Identity cells would need
  coincident lines, excluded at the certified points. Half-turn cells would need $\theta=\pi/2$, which the
  $\Gamma_1$ sequence approaches without reaching at the computed points.

## Likely failure point

A lane on b99627ae can at best prove this: closure requires $\theta_i/\pi\in\mathbb Q$ at one of a discrete,
apparently infinite list of meeting points. Certification can exclude denominators up to some bound in a compact
window but never all of them, and the ends of the branches would need asymptotic control. A counterexample, if one
exists, would live exactly at those points with huge $q$. P6 already excludes all of them, and the main theorem
[9bf982ee](../../knowledge/graph/9bf982ee.md) uses P6. Success would only re-describe the same exceptional set, so
for the goal the lane cannot succeed in a useful sense. Proving a closure *exists* would need an exact rational
angle, which numerics cannot provide either.

## Recommendation

**Do not launch M185 as posed.** The reserved slot (cores 4–7) is free. Proposed instead:

1. **Record (no lane).** Add to b99627ae: "Both families contain meeting points of the extremal normals at
   $p_\psi(0)\ne0$ (exact sign test for one point each, `swarm/M185/brief/signs.txt`). Closure is equivalent to a
   rational angle on a discrete set, numerically infinite. The helix route has no foothold at P5 (exact,
   `helix_end.txt`). P6 decides." The status stays open but reduced to arithmetic. Grades: numerical/CLAIM, exact
   parts internally checked. A referee can rerun `signs.py` and `helix_end.py` in about a minute.
2. **For the R23 aim (no lane, or a paragraph in the X161 exposition).** Use the dimension count above (P4
   ≥2-dimensional, so closure by the intermediate value theorem; P5 with zero slope 0-dimensional, so certified
   nonclosure; P5 with nonzero slope 1-dimensional, so arithmetic; P6 empty) to explain why the proof finishes with
   local algebra at P6 rather than closure at P5.
3. **Optional, low priority, if the graph needs a refereed statement:** a short Opus lane (about 2 h, cores 4–7)
   to certify the meeting points of $\Gamma_0$ and $\Gamma_1$ in a compact window, enclose the angles to 30 digits,
   and prove by asymptotics that z oscillates at the $x\to0$ ends.
4. **A decidable neighbour, if closure work is wanted:** the P4 sharpness question in
   [X165 REVIEW_1 open question 3](../X165/REVIEW_1.md#open-questions-and-next-steps), whether a first pair can close
   at P4 with all pressure derivatives zero. P4 families keep the free parameter that the helix route needs. Its
   value is sharpness only.
