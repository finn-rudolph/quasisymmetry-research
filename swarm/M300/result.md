# M300 result: symmetric periodic orbits of the vacuum level-≤4 flow

Lane M300, 20 Dec 2026, 11:11–15:25 EST (Fable 5.2 until 12:19, then Opus 5.5 after a usage-limit stop). Brief:
[BRIEF.md](BRIEF.md). Memory: [NOTES.md](NOTES.md). Code: [code/](code/).

**In short.** I found no new orbit. Both known members are rigid, exactly:
- **P\* and the vacuum conic are rigid among all solutions of levels ≤ 4.** This holds for symmetric and
  non-symmetric solutions, at all seven constants, over $\mathbb C$. Near each of them the solution set is the
  3-dimensional orbit of the flow, the frame rotation and the scaling.
  - P\*: **exact** mod 41, 53, 73, 89.
  - The conic: **exact** mod 1000537 and 1000721 (result 2), at all 16 sign choices above one root of M277's
    degree-20 polynomial at each prime. It is also numerical (mpmath), with a gap of ten orders.
- **P\* is a regular isolated point of $V_\sigma$**, also exact (mod 41, 47, 53, 73, 79).

So neither is part of a positive-dimensional family. Three other points:
- P\* is not a periodic orbit in the strict sense: its real orbit meets Fix once and then runs into the pole of $g$
  and $Q$.
- The conic's cell, recomputed from M126's flow, reproduces M277's screw to 12 digits.
- The multistart search has essentially no power against solutions like the conic or P\*. Its low-residual end
  points are artefacts of the merit function, or undecided interior near-solutions (result 5).

The orbits, as the brief asks (item 2):

| orbit | source | local dimension (16 unknowns) | in $V_\sigma$ | screw motion of the cell |
|---|---|---|---|---|
| vacuum conic | M277; not re-found by the search | 3 = flow, rotation, scaling: rigid (exact, result 2) | isolated (exact, from result 2) | angle $0.8239248170\,\pi$, translation $-0.0990159900$ per cell (result 3) |
| P\* | M132; not re-found | 3: rigid (exact, result 0) | regular, isolated (exact, result 1) | none: the real orbit does not return to a rotated Fix (result 4) |
| others | none found | | | |

## Route

An orbit of $X$ through a point of Fix has $\Xi_4$ constant if and only if the even Taylor coefficients $\xi_{2m}$ of
$\Xi_4(x(t))$ at $t=0$ vanish. The odd ones vanish on Fix, and $\xi_{2m}=(-1)^mN_{2m}/(2m)!$. So I computed
$V_\sigma=\mathrm{Fix}\cap\{\xi_2=\xi_4=\dots=0\}$ directly (engine A, no integration). The return to a rotated Fix
was read off afterwards (engine B). A symmetric periodic orbit with $\Xi_4$ constant is a pair of points of
$V_\sigma$ joined by the flow. I worked in the chart $k=1$, with unknowns
$w=(\gamma,\beta,\rho,h_F,h_{FF},\omega_F,\ell_{FF},\ell_{GG})$. I took this route instead of the brief's shooting
for two reasons:
- It needs no integration through hard regions.
- It turns "is the orbit part of a family" into the rank of a Jacobian at a point.

## Results

0. **P\* is rigid among all solutions of levels ≤ 4.** Evidence: exact mod $p$, internally checked. Files:
   `code/rigid_modp.py`, `rigid_modp.txt`.
   - **Unknowns.** All 16: the 9 state coordinates $(K,\bar K,g,\bar g,Q,\bar Q,Q',\bar Q',J)$, treated as
     independent (complexified), and the 7 constants $(h_F,h_{FF},\omega_F,\omega_G,\ell_{FF},\ell_{FG},\ell_{GG})$.
   - **Rows.** $c_k=[t^k]\,\Xi_4(x(t))=X^k\Xi_4/k!$ for $k=1..N$. They come from the flow of X64's export, over
     $\mathbb F_p$ ($p\equiv1$ mod 4) with first-order jets in the 16 unknowns.
   - **Checks at the reduction of P\*, at $p=41,53,73,89$:**
     - $c_k\equiv0$ for $k=1..24$ (positive control);
     - the flow $X(\mathrm{P}^*)$, the rotation generator and the scaling generator (weights of `weights.py`) lie
       in the kernel exactly;
     - the rank of the Jacobian of $(c_1..c_n)$ is 11, 12, 12 for $n=13,14,15$, and **13 for every
       $n=16..24$**;
     - random points have $c_k\ne0$.
   - **Control with a family.** At X64's Killing point (`r4_mod.KILLING_PAR`, `killing_point`) all $c_k$ vanish
     and the rank is 7 for $n=13..22$, at all four primes. The test sees positive-dimensional solution sets: the
     Killing family (relative equilibria) has dimension 8 here, so the rank there is at most 8.
   - **Side observation (exact mod $p$, rows ≤ 22, one point).** Rank 7, one less than the Killing family's
     codimension, means the tangent space of the solution set at that Killing point has dimension 9, one more than
     the family. This is consistent with Killing points being double points of $V$ (M126 Theorem 7; M128 REVIEW_JOBS,
     open question 2). Higher rows could still raise the rank to 8.
   - **Why this suffices.** Rank 13 mod $p$ implies rank at least 13 over $\mathbb Q(\sqrt D,\gamma)$. The three
     vectors are independent at P\*, because P\* is not Killing and $h_F\ne0$, so the rank is at most 13. By the
     implicit function theorem, near P\* the zero set of thirteen of the $c_k$ is a smooth 3-manifold. It contains
     the 3-dimensional orbit of P\* under flow, rotation and scaling, so the solution set
     $\{X^k\Xi_4=0\ \forall k\}$ equals that orbit near P\*.
   - **Consequence.** P\* has no deformation as a solution of levels ≤ 4: not stellarator-symmetric, not at other
     constants, not complex. The same holds for its Galois conjugate and sign images.
   - **Second engine.** `code/rigid_mp.py` (mpmath, 30 digits, 12 rows) at P\*: the three kernel vectors give
     $|Jv|/|{\rm row}|\le10^{-30}$, and the singular values fall as in the $\mathbb F_p$ ranks
     (`rigid_mp_test.txt`). The same test at the conic is in result 2.
   - **Unchanged by M132's census.** The census (M132 result 9) found no non-Killing $\mathbb F_p$-point other than
     the reductions of P\*. That is a statement about $V_\sigma$ at seven primes; result 0 is a statement about the
     whole solution set near P\*, over $\mathbb C$.

1. **P\* is a regular, isolated point of $V_\sigma$.** Evidence: exact mod $p$, internally checked. Files:
   `code/pstar_modp.py`, `pstar_modp10.txt`, `pstar_modp.txt`.
   - **Method.** Engine A's recurrence runs over $\mathbb F_p$ with first-order jets in $w$. It starts at the
     reduction of P\* (M132 `exact_point.json`; $\sqrt D$, $\gamma=\sqrt{\gamma^2}$ and $\beta=\gamma\beta/\gamma$
     taken in $\mathbb F_p$).
   - **Positive control.** $\xi_{2m}\equiv0$ for $m=1,\dots,11$ at every prime.
   - **Negative control.** At random $\mathbb F_p$ points, $\xi_{2m}\ne0$.
   - **Determinants.** The Jacobian of $(\xi_2,\dots,\xi_{16})$ has $\det\equiv32,39,25,69,13$ mod
     $41,47,53,73,79$. At 67 it is $\equiv0$, but the rank is 8 from $\xi_{18}$ on.
   - **Why this suffices.** The computation never divides by $p$, so $\det J(\mathrm{P}^*)\in\mathbb
     Q(\sqrt D,\gamma)$ is integral at the prime above $p$. It reduces to a nonzero residue, so it is nonzero. By the
     inverse function theorem, P\* is an isolated zero of eight of the conditions, over $\mathbb C$, hence isolated
     in $V_\sigma$ up to the scaling. The same holds for its Galois conjugate and sign images (conjugate
     determinants).
   - **Second engine.** mpmath agrees. The singular values of the row-scaled Jacobian, with relative columns, are
     3.7, 1.4e-6, 1.3e-9, 1.1e-13, 3.2e-18, 2.9e-21, 1.3e-26, 2.8e-33. They are the same at 90 and 130 digits and
     for 8, 10 or 14 rows (`rank_pstar.txt`, `rank_pstar_130.txt`).
   - **Scope.** This covers symmetric solutions only, in the 8 unknowns of the chart. Result 0 covers all the rest.
   - **What is new.** It was known that P\* is isolated among helical solutions (M132). Results 0 and 1 make it
     isolated among all symmetric solutions, and rigid among all solutions.
2. **The conic is rigid among all solutions of levels ≤ 4** (hence isolated in $V_\sigma$). Evidence: exact mod
   $p$, internally checked; numerical second engine. Files: `code/conic_modp.py`, `conic_modp.txt`; mpmath:
   `rigid_conic.txt`, `code/rigid_mp.py`, `rank_conic.txt`, `family_conic.txt`, `code/rank_mp.py`,
   `code/family_mp.py`.
   - **Exact point.** The input is M277's vacuum point (`swarm/M277/vacuum_point.txt`):
     - $A$ is a root of $q$, of degree 20 and irreducible over $\mathbb Q$;
     - $s=\omega/n$ is the common root of $h(A,s)$ and $g(A,s)$;
     - $n^2=N(A,s)=A(4s-5)/\bigl(2(A^2-1)(A^2+1)(s-1)^2(2s-3)\bigr)$, which is X31's $\mathrm{pp}=0$ (recomputed);
     - $J=(\omega-n)A$ and $e=\sqrt{A^2-1}$.

     These reproduce the 50-digit real point to $10^{-33}$ or better.
   - **The primes.** At $p=1000537\equiv1$ (mod 4), $q$ has the simple root $A=755436$. There, $h,g$ have the
     single common root $s=332286$, with nonzero leading coefficients, and $n$, $e$, $k=\sqrt{A+e}$ and $i$ all lie
     in $\mathbb F_p$. The same holds at $p=1000721$, with $A=909291$ and $s=416276$.
   - **Building the point mod $p$.** The symmetry point ($\kappa^2=A+e$) comes from the axis series, using M126's
     level-2 dictionary as selected by M277's referee ($a=+\sigma$, $\omega_0=-n$, $h_F=-n^2$). The level-2 identity
     $g'=h_FK-2\bar gQ$ holds mod $p$.
   - **Constants.** They are solved mod $p$ from M126's own polynomials: $C_3$ on 9 orders (rank 3), then
     $w_{11},e_{03},e_{12}$ on 27 rows (rank 4). $\omega_G\equiv\ell_{FG}\equiv0$ comes out of the solve; it is
     not imposed.
   - **Result, at all 16 sign choices of $(i,n,e,k)$, at both primes (32 points):**
     - $c_k\equiv0$ for $k\le24$ (the positive control, which checks the data, the dictionary and the constants);
     - flow, rotation and scaling lie exactly in the kernel;
     - the rank is 11, 12, 12 for $n=13,14,15$ rows and **13 for $n=16..24$**, exactly as at P\*;
     - a random point has $c_k\ne0$.
   - **Why this suffices** (one prime is enough; the second is a repeat). The choice $A\mapsto755436$ is a degree-1
     prime $\mathfrak p$ of $\mathbb Q(A)$, since
     $q$ is irreducible and the root is simple. Let $\mathfrak P$ be any prime above $\mathfrak p$ in the field of
     the conic's coordinates. Its residue field is $\mathbb F_p$: $s$ reduces to the unique common root, and the
     square roots exist mod $p$ for both signs, because $(A+e)(A-e)=1$. So the real conic reduces at $\mathfrak P$
     to one of the 16 points: its state there is given by the same algebraic formulas, with X64's $J=0$ on Fix as
     for P\*. Its constants reduce to the solved ones, because the linear systems have full rank mod $p$. Rank 13 there implies rank at least 13 at the real conic. Then, as for P\* (result 0), the solution set
     near the conic is its 3-dimensional orbit.
   - **Full test in mpmath (16 unknowns, as in result 0).** Rows $c_1..c_{20}$ at 30 digits. The point itself has about 19
     digits (constants from M277's referee at 25 digits), so the noise level is about $10^{-18}$:
     $\max|c_k|=4\cdot10^{-17}$, and the flow and scaling vectors give $|Jv|/|{\rm row}|\le2\cdot10^{-18}$ (rotation
     $2\cdot10^{-30}$). The 16 singular values (rows scaled, columns relative) are 3.1, 3.0, 1.1, 0.60, 0.11,
     0.075, 4.1e-3, 1.4e-3, 8.0e-4, 4.8e-4, 5.1e-5, 3.8e-7, **3.2e-8**, then **6.6e-19, 5.5e-20, 3.6e-30**. Exactly
     three are at the noise level (flow, rotation, scaling); the thirteenth is ten orders above it. So near the
     conic the solution set is its 3-dimensional orbit: no deformation, symmetric or not, at any constants.
   - **$V_\sigma$ test (8 unknowns $w$, rows $\xi_2..\xi_{24}$, 40 digits).** Rows scaled, relative columns: 3.3,
     1.1, 7.7e-2, 5.8e-3, 6.6e-4, 6.4e-5, 2.4e-7, 2.8e-8. The Jacobian is accurate to about 1e-17, far below the
     smallest of them. The two soft values are close to the 12th and 13th of the full test
     (3.8e-7, 3.2e-8).
   - **Along the softest direction.** The curve $\{\xi_2=\dots=\xi_{14}=0\}$ leaves $V_\sigma$ linearly: the unused
     equations have scaled residuals $d_8,\dots,d_{11}=$ 2e-11 to 8e-11 at distance $10^{-3}$. A family would give
     about $10^{-29}$.
   - **As a periodic orbit.** The shooting Jacobian (16 $\Xi_4$ samples and 4 arrival conditions, 9 unknowns
     including $T$, exact derivatives by dual numbers) has full rank. Its singular values are 0.91 … 1.4e-6,
     3.1e-7 (`shoot_conic.txt`).
   - **Relation to M277.** M277 proved rigidity among vacuum third-order solutions, exact mod $p$ at one point, in
     X162's rows (REVIEW 1d, accepted in outline). This result is a different formulation: M126's level-≤4 flow, all
     seven constants free, non-symmetric deformations included. It has its own engine. Only the exact point and the
     level-2 dictionary are taken from M277.
3. **The conic's cell from M126's flow.** Evidence: numerical, float64, DOP853 at $10^{-13}$. Files:
   `screw.txt`, `code/screw.py`.
   - **Method.** I integrated X64's export of $X$ with a Bishop frame over one cell. This is a third engine, beside
     M277's lane and its referee.
   - **Rotation.** $\psi=0.8239248170\,\pi$, with $\cos(\psi/2)=0.273065546334$ (M277: 0.273065546333).
   - **Translation along the axis.** $-0.099015990047$ (M277: 0.0990159900466; the sign is the handedness). Two
     cells give 0.198031980746.
   - **Return.** The return to the rotated Fix at $T$ (curvature minimal) has residuals $10^{-13}$
     (`orbits.txt`). In the chart $k=1$ that second symmetry point is
     $w=(-20.46,\,0.4269,\,-0.7562,\,-7.727,\,-39.78,\,4.107,\,-4.133,\,0.003293)$.
4. **P\* is not a member of $(R4_\sigma^{\rm per})$ in the strict sense.** Evidence: numerical, consistent with the
   ACCEPTED formula of fact 42a45e8c. File: `orbits.txt`.
   - **Only $K$ is constant modulo the rotation.** $|K|=1$ and $K'/K=0.0317188\,i$.
   - **$g$ and $Q$ are not.** $\operatorname{Re}(\bar Kg)=\operatorname{Re}(g/K)=-\sqrt{-C}\tan(\sqrt{-C}\,s)$
     with $C=-0.27997$ (fit; M132 gives −0.28007). It vanishes only at $s=0$ before the pole at $s=2.969$. Over the
     same stretch, $|Q|$ grows from 0.0115 to 2.97 at $s=2.8$.
   - **So** the real orbit meets no rotated Fix. The brief's "their data are constant modulo the rotation, so they
     are periodic too" is false.
   - **Through the pole** (a complex detour) the data are periodic modulo the rotation with period
     $\pi/\sqrt{-C}=5.94$. That is periodicity of a meromorphic solution, not of a real orbit.
5. **Search.** Evidence: numerical; a negative search result here carries no weight (see 6).

   | run | engine, solver | region | starts | end points with scaled residual below 1e-6 | file |
   |---|---|---|---|---|---|
   | scanA_B | A (Levenberg–Marquardt on $\xi_2..\xi_{20}$, exact Jacobians) | box B | 1440 | 132 | `scanA_B.txt` |
   | scanB_B | B (shooting, 16 + 4 rows) | box B with $T\in[0.5,5]$ | 624 | 4 | `scanB_B.txt` |
   | scanA_Bf (seed 31) | A, with floors $\lvert\gamma\rvert,\lvert\beta\rvert\ge0.01$, $h_F\le-0.01$ | box B | 384 | 20 (best two in $[10^{-10},10^{-9})$) | `scanA_Bf.txt`, `scanA_Bf.jsonl` |
   | scanA_Bf2 (seed 32) | A, with the same floors | box B | 864 | 50 (best three in $[10^{-10},10^{-9})$) | `scanA_Bf2.txt`, `scanA_Bf.jsonl` |
   | scanA_Af (seed 41) | A, with the same floors | box A | 720 | 16 (best two in $[10^{-9},10^{-8})$) | `scanA_Af.txt`, `scanA_Af.jsonl` |

   Box B is $\gamma,\beta,\rho\in[-0.3,0.3]$, $h_F\in[-1,0]$, $h_{FF}\in[-3,3]$, $\omega_F,\ell_{FF}\in[-6,6]$,
   $\ell_{GG}\in[-8,8]$. Box A is $\gamma,\beta,\rho\in[-1,1]$, $h_F\in[-3,0]$, the other constants in $[-8,8]$.
   The first two runs stopped at the session break. The first floored run stopped at a background time limit, and
   the other two at their own 30-minute cap (by design). The counts are what ran. With the floors, no end point gets
   below $10^{-10}$. The deep end points of the unfloored runs ($10^{-13}$ to $10^{-16}$) all sat on the two loci
   below. Every low-residual end point is explained or undecided:
   - **The $W=0$ locus.** The best end points of both engines sit at $\gamma=h_F=h_{FF}=0$ (to $10^{-11}$), with
     scaled residuals around $10^{-15}$. This is not a family: random points of $\{\gamma=h_F=h_{FF}=0\}$ have
     $|\xi_{2m}|$ up to $2\cdot10^4$ (`degenerate.txt`). It lies outside the question anyway ($W=4\gamma=0$, and
     $h_F=0$ is not elliptic).
   - **Valleys ending at $Q(0)=0$.** These are end points with $|\beta|=5\cdot10^{-4}$ to $3\cdot10^{-3}$.
     - With $\beta$ fixed, the minimal scaled residual is proportional to $\beta^4$, and the other seven unknowns
       converge to limits; three end points gave three different limits (`boundary.txt`).
     - Unscaled, $\xi_2$ stays at 0.1 to 0.4. The scaled residual is small only because the gradients grow even
       faster, like $10^{43}$ to $10^{96}$, while the radius of the series shrinks with $\beta$ (`boundary2.txt`).
     - So these valleys are artefacts of row equilibration at the singular boundary of the chart, not solutions.
       There is no zero with $10^{-4.5}\le|\beta|\le4\cdot10^{-3}$ along them.
   - **Interior near-solutions.** These have scaled residuals of $10^{-9}$ to $10^{-8}$, and $\xi_2/\Xi_4$ between
     $10^{-8}$ and 1 (`interior_scanA_B.txt`, `interior_scanA_Bf.txt`).
     - The best ones have a complex zero of $Q$ close to $t=0$ (radius of $1/Q$ 0.02–0.3). That is the same
       boundary in relative form: P\*'s radius is 0.06.
     - **Undecided.** None of my tools converges even from a perturbed conic (see 6). The one interior candidate
       run in mpmath Levenberg–Marquardt (`lmmp_cand6.txt`) stalled at 1.7e-9 with three singular values
       $10^{-9}$ to $10^{-12}$. That run was stopped by a time limit, so it is unfinished, not a decision.
6. **Power of the tools.** Evidence: numerical. Files: `gn_basin.txt`, `newton_basin.txt`, `shoot_basin*.txt`,
   `sheet_basin.txt`, `lmmp_conic.txt`, `sheetmp_conic.txt`, `decide_conic_control.txt`.
   - **Basin of the conic under Levenberg–Marquardt.** In float64 with exact Jacobians, starts within $10^{-3}$
     (relative) reach its valley (end points 3e-3 to 2e-2 away, residual $10^{-11}$), but not the point itself.
     From $10^{-2}$ or more: 0 of 12, 0 of 16.
   - **Other solvers fail too.**
     - Square Newton diverges from $10^{-4}$, in mpmath as well.
     - Levenberg–Marquardt in mpmath (36 digits) from $10^{-3}$ creeps to 1.7e-11 at 2.7e-3 from the conic, after
       30 iterations.
     - Sheet landing ($\xi_2..\xi_{12}=0$, damped Gauss–Newton) does not land from $10^{-2}$, in float64 or in
       mpmath.
     - Shooting (engine B) from 3 %: 0 of 16, with 8 blow-ups.
   - **Consequence.** In box B a basin of relative size $10^{-3}$ in eight dimensions has a volume fraction near
     $10^{-27}$. **A random multistart cannot be expected to find a conic-like solution, and its negative result is
     no evidence against one.**
   - **P\* is worse.** It is invisible to float64: its conditions lose 200× per order, because $Q$ has a zero at
     complex time $0.083\,i$.

## Certification: what is feasible (brief item 3)

- **The local dimension is exactly certifiable at any algebraic point, in minutes.** Results 0–2 do it with a
  finite computation. Rank 13 from finitely many rows bounds the dimension of the solution set from above, and the
  three symmetry vectors bound it from below. The reduction argument needs three things:
  - control of the Galois orbit, i.e. an irreducible defining polynomial, or every point above the chosen root;
  - a prime where the point has a degree-1 prime above it;
  - every sign choice above that root.

  The recipe is in `conic_modp.py`. If the constants are not known exactly, solve them linearly mod $p$ from
  M126's $C_3,w_{11},e_{03},e_{12}$ on the axis series. Then run the positive control $c_k\equiv0$, the kernel
  vectors and the rank.
- **That $\Xi_4$ is exactly constant is not certified by $c_k\equiv0$ for $k\le24$.** That is a check. For the
  conic it is M277's theorem (exact elimination plus interval arithmetic). For P\* it is M132's exact construction.
  As the brief says, intervals cannot show it.
- **For a new numerical candidate, the bottleneck is upstream of any certificate.**
  - First, converge to 40–60 digits. With the basins measured here (result 6) this needs a method that does not
    rely on basins.
  - Then identify the point algebraically, by LLL/PSLQ on its coordinates. P\*'s data have heights
    $10^{13}$–$10^{25}$ over a quadratic field (M132), and the conic's field has degree 20. So expect 100 digits or
    more.
  - Only then does the mod-$p$ pipeline apply.

  Without identification, the feasible certificate is the existence of a reversible periodic orbit of $X$ at given
  constants. That is a square problem: Krawczyk on the shooting map with validated integration, as M277 did for the
  conic with X31's closing map. It says nothing about $\Xi_4$.
- **The census is cheap but blind to sporadic orbits over large fields.** Engine A's $\mathbb F_p$ back-end is a
  census engine. M132 ran a census at seven primes. It would see a family that is geometrically irreducible over
  $\mathbb Q$, but not an isolated orbit over a field without degree-1 primes at the tested primes. The conic is
  such an orbit: it has no $\mathbb F_p$-point at M132's primes, and here the first usable prime $\equiv1$ (mod 4)
  above $10^6$ was the 23rd one tested.

## Engines (validated; reusable)

- **Engine A**, `code/eng.py`. It computes Taylor series of the flow at a point of Fix in $\tau=it$, where every
  series is real (the reversor; the code asserts it), using Horner tapes of X64's export. It has three back-ends:
  numpy batches (complex input gives complex-step derivatives), mpmath, and $\mathbb F_p$ with first-order jets
  (`pstar_modp.py`). Checks (`validate.txt`):
  - against DOP853 on the brief's complex field: $2\cdot10^{-16}$ in the state, $10^{-14}$ in $\Xi_4$;
  - the conic: $|\xi_{2m}|\le4\cdot10^{-17}$ for $m\le12$;
  - P\*: $|\xi_{2m}|\le10^{-104}$ at 130 digits, and exactly 0 mod $p$.
- **Engine B**, `code/shoot.py`. Shooting from Fix in batches: DOP853 stages with a fixed step number and
  first-order dual numbers in $(w,T)$. On the conic, $\Xi_4$ is constant to $2\cdot10^{-11}$, the arrival residuals
  are $2\cdot10^{-16}$, and the dual numbers agree with central differences to $10^{-9}$.
- **Exact rank tools.**
  - `code/rigid_modp.py`: the 16-unknown test over $\mathbb F_p$ (X64's export, first-order jets).
  - `code/conic_modp.py`: an exact point from polynomial data at primes $\equiv1$ (mod 4). It solves the constants
    linearly from M126's $C_3,w_{11},e_{03},e_{12}$ and runs the 16-unknown test at every sign choice.
  - `code/pstar_modp.py`: engine A's $\mathbb F_p$ back-end on $V_\sigma$.
  - **Pitfall.** At a symmetry point, $Q_2$ and $\bar Q_2$ give one equation, not two (the reversor). Also, X64's
    $Q_2$ contains its state variable $J$, which the axis does not give. So the constants cannot be read off X64's
    export at a point; use M126's polynomials on the axis series.
- **Scalings**, `code/weights.py`. The homogeneity conditions of the field and $\Xi_4$ have a null space of
  dimension exactly 2: the rotation and one scaling, with weights $K$ 1, $g$ 2, $Q$ 1, $Q'$ 2, $J$ 4, $h_F$ 2,
  $h_{FF}$ 2, $\omega_F$ 0, $\ell_{FF}$ 0, $\ell_{GG}$ −2, $\Xi_4$ 2. So the chart $k=1$ removes every monomial
  symmetry.

## What this says about the structure (heuristic unless stated)

- **Both known non-Killing symmetric solutions are rigid** (exact): P\* and the conic, among all solutions, not only
  the symmetric ones (results 0, 2). This is the structural question behind Q8. On a rigid orbit, closure (zero
  pitch and a rational angle) is two conditions on no parameters, and the conic fails it (M277). So nothing here
  makes closed elliptic vacuum axes at third order expected; Q8 is not moved towards "yes". This does not exclude
  unknown families elsewhere: ladder rung 2 leaves open families whose image has dimension ≤ 2, and M132's census
  leaves open components without $\mathbb F_p$-points at its primes.
- **The two rigid orbits have the same rank profile**: 11, 12, 12 for 13–15 rows, then 13 from 16 rows on. This is
  exact at every prime tested (four for P\*, two for the conic). Heuristic reading: the profile belongs
  to the system, not to the point. A non-Killing solution is then expected to be rigid, unless a symmetry or an
  ansatz produces a family, as it does for the Killing family.
- **The conditions at a point are geometrically soft.** At the conic, six singular values are at least 6e-5 and two
  are 2e-7 and 3e-8. At P\* they fall to 3e-33. Heuristic reading: high Taylor coefficients are governed by the
  nearest complex singularities of the orbit (Darboux). So every further condition adds information suppressed by a
  power of the ratio of the two nearest singular distances. Solutions lying near the boundary where $Q$ has a
  complex zero close to $t=0$ (P\* does) are nearly invisible to local conditions.
- **The soft directions of the conic are two.** They appear in the Taylor formulation, in the shooting one, in the
  full 16-unknown test (3.8e-7, 3.2e-8) and in the brief writer's test. The exact rank (result 2) shows that they
  are not null. Why there are two is not explained. They might be a deformation inside a larger level-≤3 family
  along which only the level-4 rows fail, weakly. I did not test this.

## What failed, and its exact scope

- **Float64 multistart on $V_\sigma$**, with every solver I tried (Newton, Gauss–Newton with capped soft
  directions, Levenberg–Marquardt, sheet following) and with shooting. It finds valleys, not points. Shown to fail:
  convergence to the conic from relative perturbations $\ge10^{-2}$ (and to the point itself from $10^{-3}$), in box
  B. What might still work is a method that does not depend on basins: sheet continuation in extended precision
  with a robust landing, polynomial homotopy on the square system $\xi_2..\xi_{16}$, or the algebraic census.
- **Row equilibration by gradient norms as a merit function.** Near the singular boundary $Q\to0$ (and the $W=0$,
  $h_F=h_{FF}=0$ locus) it produces end points with scaled residuals $10^{-13}$ to $10^{-16}$ that are not
  solutions ($\xi_2=O(0.1)$). **Pitfall for any numerical search in this chart:** report unscaled residuals, and
  keep away from $Q(0)=0$ in a relative sense ($|\beta/\rho|$), not only in absolute terms.
- **Engine B as a search.** More than half of random starts blow up (poles of $g$ and $Q$, as at P\*), and it costs
  about 50 times engine A.

## Unfinished runs; cluster

- `lmmp_cand6.txt` (Levenberg–Marquardt in mpmath on one interior candidate): stopped by the background time limit
  after about 24 iterations with no progress. It is not a decision.
- The first floored scan `scanA_Bf.txt` stopped at a time limit after 384 starts. The other two floored scans
  stopped at their own 30-minute cap. The counts in result 5 are what ran.
- All other runs finished. No background process is left running.
- **Denied by the session's permission system, not retried (LANE.md):**
  - the sync at 13:46. Nothing after the 13:15 commit is committed: result 2's exact part, `conic_modp.py`,
    `conic_modp.txt`, `rigid_conic.txt`, the final scan logs, this file and NOTES.md. They are complete in
    `swarm/M300/` and need one `swarm/sw sync M300`;
  - the run of `code/killing_rank.py` at 13:48 (the Killing point's rank with 32 rows; see next steps). The script
    is written but was not run.
- No cluster requests.

## Corrections to the brief

1. P\*: only $K$ is constant modulo the rotation (result 4).
2. "With $k$ free the shooting Jacobian has one null direction": in the chart $k=1$ it has full rank, with two soft
   directions. This is consistent with the brief writer's own test.

## Next steps (time, resources)

1. **Any further exact point** (M23's or X151's sporadic orbits if they have vacuum analogues, or a future
   candidate) can go through `conic_modp.py`'s recipe in minutes, once its exact data are known.
2. **Decide the interior near-solutions** (one lane-day). Use a homotopy or sheet continuation at 40+ digits with a
   landing that follows the strong sheet by arclength. Alternatively, use LLL on 60-digit points, which would need
   convergence first.
3. **A global method with coverage**: polynomial homotopy continuation on $\xi_2..\xi_{16}$ after clearing
   denominators, with the Killing family deflated. Heuristic cost: total degree in the thousands, beyond the
   workstation; a cluster job with Bertini or HomotopyContinuation.jl, which would have to be installed.
4. The second target, $(R4^{\rm per})$ without the symmetry, was not attempted. Engine B generalises: drop
   $\omega_G=\ell_{FG}=0$, start from a general point, and use the rotation-invariant return conditions.
5. **The $Q(0)=0$ boundary**: an orbit regular through $Q=0$ needs a chart there (M132 open question 4). The valleys
   found here are not evidence for such orbits ($\xi_2=O(0.1)$ along them).
6. **The Killing point's extra tangent direction** (minutes): run `code/killing_rank.py 32 41 53 1000537`. If the
   rank stays 7 up to 32 rows, the extra direction persists to high order. A second-order test, or the kernel
   vector itself, would then say whether it is a non-reduced structure or a branch of non-Killing solutions leaving
   the Killing family. Such a branch would be a family of non-Killing solutions attached to the Killing family.
