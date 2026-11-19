# Panel answer (GPT-6.2 Astra)

## 1. Eliminate on the two charts where \(u_0''\ne0\)

Write \(r_j+i y_j\) for the \(j\)-th Taylor coefficient of M31’s line variable \(m\). Part (ii-a) asks whether \(r_2=y_2=0\) when \(s=0\). I would start here because the raw rational equations have pivots that work even at \(h=0\) and \(8h+g=0\).

Set \(b_j=s_j+(j+1)y_{j+1}/2\). In the six rows `D[j-1,0,1]`, \(1\le j\le6\), the coefficient of \(y_{j+1}\) at fixed \(b_j\) is a nonzero rational multiple of \(g^{e_j}\), with \(e=(1,2,2,2,3,3)\). These six eliminations use only \(g\ne0\). For part (i), the same identity holds with \(s\) symbolic if one also holds \(a_{j+1}+y_{j+1}\) fixed. I checked the coefficients in both stored rational exports. [Zero-strain equations](/home/d92/Code/mhd/swarm/M31/runs/iia_L10.json) · [Symbolic-strain equations](/home/d92/Code/mhd/swarm/M31/runs/i3_L10.json)

For (ii-a), two further sets of linear pivots cover every possible counterexample.

| Chart | Pivots in the raw equations |
|---|---|
| \(r_2\ne0\) | `T[j-3,0,3]` solves for \(a_j\), \(j=3,\ldots,6\). Each pivot is a nonzero constant times \(g^k r_2\). |
| \(r_2=0,\ y_2\ne0\) | Stage 5 gives \((16h+g)b_1=-g y_2\), hence \(b_1\ne0\). In `T[j,1,0]` the pivot for \(a_j\) is a nonzero constant times \(g^k b_1\), \(j=2,\ldots,5\). |

**First test (50 minutes)** — Apply the substitutions stage by stage modulo 65521. Check both charts at \((h,g)=(1,6)\), then give each 15 minutes at \(h=0\) with \(g\) symbolic. Record the largest polynomial and the highest F4 degree reached. **Likely failure** — Substituting the solved coefficients can make the remaining rows denser. **Deliverable** — Two stage-10 systems with explicit reconstruction formulas. A checked unit certificate on each chart over \(\mathbb Q\) would settle (ii-a).

## 2. Prescribe both odd velocities in the re-centring test

Let \(q=u_0''(0)\cdot e_z\) in the frame \(B(0)=e_z\). The third jet prescribes the two odd second-jet velocities individually:
\[
(\dot P,\dot u_{11})=\bigl(q+4hs,\,-q+(g-4h)s\bigr).
\]
Indeed, differentiating \(S_uB=0\) along the symmetry line gives \(\partial_{xz}u_x=-q-2hs\). Differentiating \(u_{11}=n\cdot S_u n\) along the axis adds \(2\tau s\), with \(\tau=g/2-h\). M32 gives the sum \(gs\). Thus at \(s=0\) the two rates still detect the field-parallel component of \(u_0''\). [M32 axis and re-centring identities](/home/d92/Code/mhd/swarm/M32/theorem.md:166)

Write the odd matrix as \(M=[C\mid c_P\mid c_u]\). An extension requires \(c_P\dot P+c_u\dot u_{11}\in\operatorname{im}C\). On a chart where \(C\) has rank \(k\), this gives augmented minors of size \(k+1\). It tests the prescribed motion even where \(\det M=0\). For \(s=0,\ q\ne0\), the test simplifies to \(c_P-c_u\in\operatorname{im}C\).

**First test (45 minutes)** — At \((h,g,s)=(1,6,1)\) modulo 32003, retain \(q=2[x^2]u_z\) in `gx7_export_sym.py`. Form the augmented minors in `gx10_lin.py` and compare their reduced sizes and unit-test time with the published degree-34 determinant. **Likely failure** — Some rank-deficient jets may admit both prescribed velocities. Those jets still have to pass the remaining stage-10 equations. **Deliverable** — A structural proof of (i) if the rank charts exclude every jet with \(gs\ne0\), and a separate test for the \(r_2\ne0\) chart of (ii-a).

## 3. Compute stage-10 obstructions in the finite stage-9 algebra

The observed degrees 536 and 338 make quotient-ring linear algebra practical on a fibre. On each counterexample chart, first eliminate the affine high-order coefficients, recording where their rank drops. In the resulting finite stage-9 algebra \(A\), let \(f_i\) be the stage-10 remainders. The fibre is excluded exactly when the images of multiplication by the \(f_i\) together span \(A\). This criterion also works for multiple roots.

**First test (45 minutes)** — Use M31’s stage-pure reduction modulo 65521 at \((3,5,7)\) for (i) and at \((1,6)\), \(r_2\ne0\), for (ii-a). With Singular’s `kbase` and `reduce`, add remainders one at a time and record the surviving quotient dimension. Repeat the shortest successful subset at the degree-drop point \((1,6,1)\) for (i). [M31 stage-pure reduction](/home/d92/Code/mhd/swarm/M31/slices.py) · [Singular manual](https://www.singular.uni-kl.de/index.php/singular.pdf)

**Likely failure** — The fibre basis can change or points can escape to infinity. **Deliverable** — Lift a short successful subset to an exact identity \(D(h,g,s)=\sum_i b_iF_i\) in the original chart equations, with denominators cleared. This certifies \(D\ne0\). Recompute on \(D=0\) and on every pivot or basis boundary, including intersections. Isolated survivors over \(\mathbb Q\) can be tested by real-root isolation.

## 4. Differentiate along the symmetry line before expanding stage 10

This is a longer shot for reducing expression size. Write \(\Phi_k=[\Delta(u\cdot\nabla|\nabla\chi|^2)]_k\). M18 identifies \(\Phi_6\) as the stage-10 extension obstruction. Half-turn parity forces every monomial of \(\Phi_6\) to contain \(x\) to power 1, 3 or 5. Hence \(\partial_x\Phi_6=0\) detects all twelve invariant coefficients. It is obtained by differentiating the re-centred \(\Phi_5\) along the symmetry line. The differentiation must precede imposing \(a=0\), since \(a'(0)=g/2-2h+2s\). [M18 extension criterion](/home/d92/Code/mhd/swarm/M18/theorem.md:10)

**First test (40 minutes)** — Carry one first-order Taylor coefficient through the stage-9 line calculation. Compare all twelve entries, including the factors 1, 3 and 5, with the Cartesian `phi_coeffs` on a stored invariant stage-9 jet. **Likely failure** — Stage-9 pivot formulas singular at \(a=0\) can erase first-order equations. **Deliverable** — A compact arithmetic circuit for the full invariant obstruction if the reduction can be differentiated using pivots valid at the crossing. [Cartesian coefficient implementation](/home/d92/Code/mhd/swarm/M36/v3_prop42_check.py:37)

## What I would set aside

Another unreformulated symbolic F4 run faces the same degree-21 matrices. Projecting \(\det M=0\) alone spends that effort locating jets that may already fail the prescribed-velocity test. A sign argument using only stage 9 faces 55 real points on a single fibre. Stage 11 has value for the analytic field theorem, but a stage-10 counterjet can fail to prolong, so stage 11 cannot certify the finite statement asked here.