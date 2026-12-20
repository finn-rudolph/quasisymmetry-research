# M281 referee report

Reviewed at 0958daf, M281's last commit. M281 is a repository lane outside the round's aim. It takes up the user's
question "Are there smooth equilibria that are QS on a shell and practically useful?". Paths are relative to
`swarm/M281` unless stated.

**How this review was done.**
- Read BRIEF.md, BRIEF_NOTES.md, INBOX.md, NOTES.md, result.md, linear.md and every script. Every file the lane cites
  is in git.
- **By hand.** I re-derived Lemma 1, Proposition 2 and its equivalent forms, the slab, and the higher-order outline. I
  also did the constant-rational-band computation of Verdict 2.
- **Screw pinch.**
  - Reran `cylinder_check.py`: 66 s, residuals $\le5.5\cdot10^{-40}$. The lane kept no log; mine is
    `review/cyl_rerun.txt`.
  - Independent derivation `review/cyl_check2.py` (8 s, `review/cyl_check2.txt`): covariant strain, chain rule in
    $a(r)$, Gröbner reduction.
- **Torus jets, second engine.** `review/jet_indep.py` is independent of `jetk.py` from the equations on:
  - covariant $L_Wg$ in $(t,\theta,\phi)$ with contravariant unknowns (the lane uses cylindrical components);
  - a different poloidal angle: the geometric angle about $(R_C,0)$, with $R_C=1.05$, also 1.00, 1.02 and 1.10;
  - exact truncated power series in $t$, by series reversion of $\psi$ along rays (the lane fits Chebyshev
    polynomials);
  - another row basis: $\sigma(B,B)$, $\sigma(B,\partial_\theta)$ to order $j$; $\sigma(B,\partial_t)$ and
    $\sqrt g\operatorname{div}W$ to order $j-1$;
  - an $L^2$ normalisation on a fixed residual grid, so that $\sigma_{\min}$ is nonincreasing in $M$.

  Validation:
  - the two rigid motions at $n=1$, substituted directly: residual $4\cdot10^{-11}$ at $M=48$
    (`review/jet_indep_rigid.py`);
  - the transform of the torus: 0.757991 and 0.930017, as in the lane (`review/jet_indep_iota.py`).

  Runs: `review/jet_indep_batch{,2,3,4,5}.txt`, about an hour in all on cores 14–15. The singular values of the two
  engines differ by a normalisation. Only "converged or not" and "zero or not" compare.
- **Third engine for $\mathcal J^1$.** This is M45's regular 5-dimensional ODE for the same system. I call M45's
  `state_matrix` through `review/m45_mono.py`, mapping M281's Solov'ev $(E,F_0)$ to M45's $c=4/E^2$ with the field
  direction rescaled. Floquet multipliers in float64 (DOP853, rtol $10^{-12}$), 30 s per torus. Calibration at
  $k=1$: two singular values of $M_1-1$ at $5\cdot10^{-11}$ and $9\cdot10^{-12}$, the next at 0.73. Logs:
  - `review/m45_mono.txt`;
  - root bisection (`review/m45_root.py`): `review/m45_root.txt`, `review/m45_root2.txt`;
  - the Krein collision: `review/m45_bisect.txt`.
- **Lane scripts.**
  - `jetk.py 2 48 2 0.03 1.3 1.8`: 0.1832 (lane 0.18), 20 s.
  - `linqa.py 2 12 12`: 0.07161 (lane 0.0716), 3 s. Both in `review/lane_rerun.txt`.
  - `jet_ff.py` at $M=64,80$ (`review/jet_ff_rerun_highM.txt`, 9 min).
- **Literature.**
  - Plunk and Helander, JPP 84 (2018) 905840205 (arXiv 1801.02990), §3.2.2 and App. F.
  - Plunk, JPP 86 (2020) 905860409 (arXiv 2005.02981).
  - Burby, Kallinikos and MacKay (`refs/quasisymmetry_mathematics.tex`).
- **Graph and lanes.**
  - M20 Lemma 6; M28 G7.
  - M45: 4db99d57, 1b4e9340, 076c6e13, aae3be07, a9f7a164.
  - X142: 513b380a.
  - M180 smooth §3; X314 REVIEW.

## Verdicts

**1. Lemma 1, the transport principle (linear.md §1). ACCEPTED.**
- *Statement.* A volume-preserving embedding $\Phi$ with $(\Phi^*g)(B,\cdot)=g(B,\cdot)$ maps an MHS equilibrium to
  an MHS equilibrium with the same Boozer data $(G,I,\iota,K,p,|B|)$, so QS goes to QS. Two QS equilibria with the
  same data differ by $\Phi=x'\circ x^{-1}$.
- *Check.* I checked the pullback line by line: the sign $i_BdB^\flat=dp$, $|B'|\circ\Phi=|B|$, and the converse.
- *Two remarks.*
  - The picture "flat metrics modulo isometries" also needs trivial holonomy and an embedding.
  - "$K$ is a function of $(\psi,M\vartheta-N\varphi)$ by radial force balance on irrational tori" holds where
    irrational tori are dense. See Verdict 2.
- *Relation.* This is BKM's theorem on $L_ug$ for a QS generator (`refs/quasisymmetry_mathematics.tex`, thm:Lug,
  l. 455–470) and M20's normal form, in transport language.

**2. Proposition 2, the linearisation (linear.md §2). ACCEPTED; one remark corrected.**
- *Statement.* Take a $C^1$ family of QS equilibria whose $2\pi$-periodic generators $\tilde u_\varepsilon$ preserve
  $B$, $B^\flat$ and the volume, with $\tilde u_0=K_0$ Killing. Then
  $W=\frac1{2\pi}\int_0^{2\pi}s\,\mathrm{Fl}_s^*\dot u\,ds$ has $L_{K_0}W=\dot u$, its modes $n\ne0$ solve
  $$(R_n):\qquad\operatorname{div}W_n=0,\qquad\sigma(W_n)B_0=0,$$
  and $\dot B_n=[B_0,W_n]$. The converse holds to first order.
- *Check.* I re-derived each step:
  - $\langle\dot u\rangle=0$ from $\mathrm{Fl}_{2\pi}=\mathrm{id}$;
  - $L_{K_0}W=\dot u-\langle\dot u\rangle$ by integration by parts;
  - the three first-order invariances, and the mode split.
- *Equivalent forms, checked.*
  - $\sigma(W)B=2\nabla_BW+B\times\operatorname{curl}W$.
  - $\operatorname{curl}(W\times B)=W\times J-\nabla(W\cdot B)$. This follows from
    $L_WB^\flat=\sigma(W)B+g([W,B],\cdot)$ and $[W,B]=-\operatorname{curl}(W\times B)$ for divergence-free fields.
- *Cross-check against the literature.* For the toroidal vacuum direction $b=e_\phi$, $(R_n)$ gives:
  - $W_R=-inW_\phi$ and $W_\phi=f(Z)R^{1-n^2}$;
  - $W_Z=(iR/n)\partial_ZW_\phi$;
  - and, from the divergence, $f''R^2=n^2(1-n^2)f$.

  This is Plunk–Helander's chain in §3.2.2 and App. F: first $\propto R^{1-N^2}$, then
  $\bar P''/\bar P=N^2(1-N^2)R^{-2}$. So $(R_n)$ reproduces their proof that first-order QA on an open vacuum region
  near $B=G\nabla\phi$ is impossible for $|n|\ge2$. At $n=\pm1$ only translations and tilts remain.
- *Remark corrected (result.md l. 18; linear.md §2).* The lane says the generator hypothesis is "automatic for
  $dp\ne0$ and a $C^1$ profile $C(p)$". That holds only where irrational tori are dense in the shell.
  - In Boozer coordinates, $L_{\tilde u}B^\flat=(\tilde u\cdot\nabla K)\,d\psi$.
  - Radial force balance fixes $K$ only modulo $\ker(B\cdot\nabla)$. On a band with $\iota\equiv P/Q$,
    $K=K_0(\psi,\chi)+k(\psi,Q\theta-P\varphi)$ is allowed, and then $L_{\tilde u}B^\flat\ne0$. This is the $dp\ne0$
    analogue of the defect $h=\langle\lambda\rangle-\lambda$ in M180 smooth §3.
  - So on bands of constant rational transform, (U1) does not supply the hypothesis. It must be assumed: this is
    BKM's strong QS.
- *Regularity.* The jet criterion needs $W\in C^2$. That requires the family to be $C^1$ in $\varepsilon$ with values
  in $C^3$ fields; linear.md does not say so.
- *Relation.* Known in substance: M20 Lemma 6 ($V(B)$), and M45 Lemma 1 in
  [4db99d57](../../knowledge/graph/4db99d57.md). New here is the coordinate-free averaging for a moving periodic
  generator.

**3. Higher orders (linear.md §2, result.md l. 24–27). Accepted in outline, conditional.**
- *Check.* The induction works. At the first non-equivariant order the pulled-back metric is
  $\Psi^*g+\varepsilon^k\sigma(W_k)$ with $\Psi^*g$ invariant, so $W_{k,n\ne0}$ solves $(R_n)$ about $B_0$. Its rigid
  part is removed by composing with $\exp(-\varepsilon^k\hat X)$.
- *Inputs not supplied.*
  - rigidity for every $n\ne0$;
  - a smooth family of exact conjugacies of free circle actions (Palais);
  - the treatment of the moving domain.
- *Scope.* The conclusion concerns Taylor jets in $\varepsilon$. It says nothing about $C^\infty$ branches flat at
  $\varepsilon=0$, or about QS equilibria near a tokamak that lie on no branch.

**4. Sheared slab (linear.md §3). ACCEPTED.**
- I re-derived the tangential system and its determinant $(2lS+mC)(lS+2mC)-lmSC=2k_\parallel^2$.
- Off resonance $W=0$ pointwise. Shear is needed only to exclude $k_\parallel\equiv0$ on an interval.

**5. Screw-pinch condition $(\ast)$ (linear.md §3). ACCEPTED**, by my independent derivation and the 40-digit check.
- *My derivation* (`review/cyl_check2.py`):
  - the tangential rows contain no $r$-derivatives;
  - $v$, $w$ and $\alpha$ are as stated;
  - after $u'=\alpha u$ the radial row is free of $a'$;
  - modulo $\sin^2+\cos^2=1$, exactly:
    $$\text{radial row}=\frac{i\sin^4a}{r\,(m\sin a+kr\cos a)^3}\,\big[(m+\rho)^4-(m+2\rho)^2-(kr)^2\big]\,u .$$
  The prefactor vanishes nowhere off resonance. So "nonzero solution $\iff(\ast)$" holds as stated.
- *A remark the lane does not make.*
  - The background is invariant under the screw motion generated by $k\partial_\theta-m\partial_z$, which fixes
    $m\theta+kz$. So a single-mode solution is invariant too, and the exceptional solutions are *helically
    symmetric* first-order deformations.
  - They show that $(R_n)$ alone is not rigid, but they are not models of (U2).
  - A (U2)-type deformation of the cylinder needs two incommensurate modes, hence two conditions $(\ast)$ at once.

**6. Full 2D shell test (`linqa*.py`, linear.md §4). CLAIM, superseded.**
- One entry reproduces (0.07161).
- The table has no output file in git, and $n\ge4$ is not converged, as the lane says. The jets supersede it.

**7. Per-torus criterion (linear.md §5). ACCEPTED** (elementary).
- The count of $3(j+1)$ unknowns against $4j+2$ equations is right.
- So is the remark that $\partial_\nu W_e$ enters no row.
- This is M45's one-torus test at first and second order: (S1) and Lemma 4 in
  [4db99d57](../../knowledge/graph/4db99d57.md).
- *Remark.* "Overdetermined" (result.md l. 64) holds in the count, not in the elliptic sense; see Open question 4.

**8. $\mathcal J^2$ injective for $n\ge2$ on the tested tori. CLAIM (numerical), reproduced by a second engine.**

| background | $\psi_0$ | $n$ | my engine: $\sigma_{\min}(\mathcal J^2)$ ($M$) | lane |
|---|---|---|---|---|
| Solov'ev (1.3, 1.8) | 0.03 | 1 | $3.7\cdot10^{-11}$, $5.2\cdot10^{-11}$, then $4.7\cdot10^{-3}$ (48) | rigid motions |
| same | 0.03 | 2 | $2.528\cdot10^{-3}$ (32, 48, 64, 80) | 0.18 |
| same | 0.03 | 3, 4, 6 | $1.368\cdot10^{-3}$, $7.49\cdot10^{-4}$, $2.62\cdot10^{-4}$ (48–80) | 0.13, 0.15, 0.16 |
| same | 0.03 | 10 | $5.97\cdot10^{-5}$ (64) | 0.34 (48), 0.44 (80) |
| same | 0.005–0.07 | 2 | monotone from $8.6\cdot10^{-5}$ (0.005, $R_C=1.02$) to $8.4\cdot10^{-3}$ (0.07); no dip | $3\cdot10^{-3}$–0.28 |
| same, the four $\mathcal J^1$-exceptional tori (Verdict 9) | 0.01594, 0.02731, 0.05074, 0.05691 | 2 | $6.74\cdot10^{-4}$, $2.118\cdot10^{-3}$, $5.953\cdot10^{-3}$, $6.919\cdot10^{-3}$ (48 = 64) | not run |
| same, resonant torus $\iota=2/3$ | 0.0579992 | 2 | $7.08\cdot10^{-3}$ | injective |
| Solov'ev (1.0, 1.0) | 0.03 | 2 | $1.558\cdot10^{-2}$ (48, 80) | 0.10 |
| Solov'ev (1.8, 2.6) | 0.03; 0.06 | 2; 3 | $1.35\cdot10^{-4}$ (48), $1.31\cdot10^{-4}$ (80); $2.36\cdot10^{-4}$ | 0.010; 0.14 |
| force-free, $\beta=1$ | $s_0=0.02$ | 2 | $1.510\cdot10^{-3}$ (48), $1.494\cdot10^{-3}$ (64, 80, 96) | 0.077 (48); 0.089, 0.099 (64, 80, my rerun) |

- *Robustness.*
  - Moving the poloidal centre ($R_C=1.00$, 1.05, 1.10) changes the value ($3.2$, $2.5$,
    $0.99\cdot10^{-3}$), as a change of norm should, but never injectivity.
  - A residual grid 1.5× finer ($N_\theta=768$) gives identical digits.
  - In my normalisation the values fall roughly like $1/n$.
- *"Stable or growing with $M$" (result.md l. 44).* The growth comes from the lane's $\sqrt{N_q}$ row norm. For
  example $n=10$ goes from 0.34 to 0.44 at $M=48\to80$, and $\sqrt{322/194}=1.29$. The values are converged, not
  growing.
- *The new row of the table.* At the four tori where $\mathcal J^1$ has an exact non-Killing kernel (Verdict 9b),
  $\mathcal J^2$ is injective. Its value lies on the smooth trend of the neighbouring tori. This is a direct test of
  M45's Conjecture R2 in M281's own background.
- *Scope.*
  - float64, sampled tori and modes, no tail bound;
  - all backgrounds Solov'ev or one force-free, all near a tokamak with $\iota$ 0.33–1.9;
  - $n\le10$ in my engine ($n\le16$ in the lane's, with $\mathcal J^2$ only at $M=48$ for $n=16$).
- *Relation.* New evidence for Conjecture R2 ([a9f7a164](../../knowledge/graph/a9f7a164.md)) on generic tori, at
  lower transform than M45's, and for one force-free background. M45's evidence was its 26 exceptional tori of
  $\psi_S$ with $c=1/2,1,2,4$ and $F=1$.

**9. $\mathcal J^1$ (result.md l. 51, 55–60; linear.md §5). Split verdict.**
- (a) **"Nearly singular for small $\iota/n$": reproduced, and the mechanism identified.**
  - *Collocation.* My engine gives $8.75\cdot10^{-9}$ at $(1.3,1.8,0.03)$, $n=2$. It is identical at $M=48,64,80$
    and at $N_\theta=768$, about 200 times the floor set by the rigid motions. Across the shell
    ($\psi_0=0.01$–$0.07$, $M=48$) it lies between $9\cdot10^{-10}$ and $1.7\cdot10^{-8}$.
  - *Floquet form.* M45's monodromy $M_2$ at the same tori has one strongly hyperbolic pair, with
    $|\mu|=3.7\cdot10^8$ at $\psi_0=0.03$ (up to $3\cdot10^9$ at 0.07), and three unimodular multipliers. At 0.03 the
    unimodular ones sit at $-0.41,-0.27,-0.10$ turns, and $\sigma_{\min}(M_2-1)=1.3\cdot10^{-2}$. So $\mathcal J^1$
    has no kernel there.
  - *Reading.* The tiny collocation value is within a factor of 10 of $1/|\mu|$. The inverse of $\mathcal J^1$ is
    large because of the hyperbolic pair, not because a periodic solution nearly exists. It is still a genuine $L^2$
    quasi-solution of the first normal order, so the lane's practical reading stands.
  - *Next step 2 of the lane.* The lane's "localized quasi-mode" is this hyperbolic pair: M45 found modulus 46 at
    $k=2$, $c=2$, $s=1/4$, with $\iota\approx4.3$.
- (b) **"$\mathcal J^1$ is injective too": rejected as a general statement, and false in the lane's own background.**
  - *Exceptional tori.* M281's Solov'ev $(1.3,1.8)$ is up-down symmetric. In M45's Floquet form, a unimodular
    multiplier of $M_2$ passes through $+1$ at four tori in $[0.015,0.058]$:
    $$\psi_0^*\approx0.0159407,\quad0.0273086,\quad0.0507444,\quad0.0569052 .$$
  - *Evidence.*
    - The sign of $\prod_j\sin(\theta_j/2)$ over the unimodular multipliers changes, with three unimodular
      multipliers throughout each bracket.
    - At the bisected torus $\theta\to0$.
    - $\sigma_{\min}(M_2-1)$ falls to $2\cdot10^{-8}$–$2\cdot10^{-7}$, against $8\cdot10^{-4}$–$10^{-2}$ at the
      bracketing grid tori. That is the float64 limit here: the small hyperbolic multiplier is not resolved,
      $|\det M_2|$ comes out at 80 to 5000 instead of 1, and the unimodular moduli are good to about $10^{-5}$.
  - *So, by M45 Lemma 2,* $\mathcal J^1$ has a non-Killing kernel at each of these tori. One of them is 0.003 from the
    lane's main test torus.
  - *Why the lane missed them.* Collocation cannot see them: its value there ($1.7\cdot10^{-9}$, $4.8\cdot10^{-9}$,
    $7.8\cdot10^{-9}$, $2.2\cdot10^{-9}$) equals the $1/|\mu|$ plateau.
  - *Correct statement.* $\mathcal J^1$ is injective on generic tori and has kernels on a discrete set of tori, as M45
    found in its normalisation ([076c6e13](../../knowledge/graph/076c6e13.md),
    [aae3be07](../../knowledge/graph/aae3be07.md)).
  - *An aside.* At $\psi_0\approx0.058729$ two unimodular multipliers collide at 0.080 turns and leave the circle
    as a pair (1.21 and 0.83 at 0.06). That is a Krein collision, not a kernel.
- (c) **Force-free: "$\mathcal J^1$ and $\mathcal J^2$ both injective with gap 0.06". Rejected for $\mathcal J^1$.**
  - The lane's value was not converged:
    - its own script gives 0.060, $9.7\cdot10^{-3}$, $9.3\cdot10^{-4}$ at $M=48,64,80$
      (`review/jet_ff_rerun_highM.txt`);
    - my engine gives $1.9\cdot10^{-4}$, $2.3\cdot10^{-5}$, $1.8\cdot10^{-6}$, $1.7\cdot10^{-7}$ at $M=48$–96.
  - The values are still falling, which is consistent with the same $1/|\mu|$ mechanism at $\iota=0.93$.
  - I did not run the Floquet form there: M45's code assumes constant $F$.
  - "The obstruction does not need pressure" survives through $\mathcal J^2$; "already at first normal order" does
    not.
- (d) **"Order 1 where $\iota/n$ is large" (result.md l. 60). Supported where checked.**
  - At $(1.0,1.0,0.03)$, $\iota=1.77$, $n=2$: collocation $2.548\cdot10^{-3}$, converged ($M=48$–80). In Floquet form
    the multipliers are 164 and 37.5 (two hyperbolic pairs) and one unimodular at 0.26 turns; $|\det M_2|=1.0000$
    and $\sigma_{\min}(M_2-1)=5.5\cdot10^{-2}$.
  - At $(1.8,2.6)$, $\iota=0.38$: $|\mu|\approx10^{21}$. Float64 shooting fails ($|\det M|\sim10^{47}$), and
    collocation falls without converging ($8.9\cdot10^{-6}$, $6.8\cdot10^{-7}$, $2.4\cdot10^{-8}$ at $M=48,64,80$).
    So in float64, $\mathcal J^1$ there is undecidable by either method. The same holds for $n\ge3$ at $\iota=0.76$
    ($|\mu|\approx5\cdot10^{11}$ at $n=3$), and for the lane's $n=10,16$ $\mathcal J^1$ values.

**10. Outboard quasi-mode (`jet1_vector.txt`). CLAIM, not checked.** It is incidental. Verdict 9a gives the
mechanism.

**11. "The obstruction needs neither shear nor an irrational transform" (result.md l. 59). Half supported.**
- The resonant torus is tested, and I reproduced it.
- Every tested torus has $\iota'\ne0$. The per-torus test does not use the size of the shear, but injectivity at
  $\iota'=0$ is untested.

**12. Heuristic statements (result.md l. 64–74). Graded heuristic.**
- Three statements are heuristic:
  - profile tuning cannot remove a function-valued condition;
  - the defect is at least $c\,\varepsilon\|W\|$;
  - the gap closes toward the axis.
- The second needs a norm in which the shell operator has closed range, and that is not shown (Open question 4).

## Errors and overstatements

1. **Force-free $\mathcal J^1$.**
   - *Text:* "$\mathcal J^1$ … injective with gap 0.06" (result.md l. 51; linear.md §5, "Force-free background").
   - *Correct:* $\mathcal J^1$ was not converged at $M\le48$. At $M=80$ the lane's own script gives
     $9\cdot10^{-4}$, still falling. Only $\mathcal J^2$ (0.077–0.099, converged) supports the force-free claim.
2. **"$\mathcal J^1$ is injective".**
   - *Text:* result.md l. 55; linear.md §5.
   - *Correct:* $\mathcal J^1$ is injective on generic tori. On up-down symmetric backgrounds it has non-Killing
     kernels on a discrete set of tori: four for $n=2$ in $[0.015,0.058]$ of the lane's $(1.3,1.8)$ (Verdict 9b),
     and M45's 26.
   - The headline "normal order 2" is right in the robust sense: $\mathcal J^2$ was injective everywhere tested,
     including at these tori.
3. **"Automatic for $dp\ne0$ and a $C^1$ profile".**
   - *Text:* result.md l. 18; linear.md §2.
   - *Correct:* automatic where irrational tori are dense. On a band of constant rational transform, (U1) does not
     imply $L_{\tilde u}B^\flat=0$ (Verdict 2).
4. **"Uses neither shear nor irrationality".**
   - *Text:* result.md l. 59; linear.md §5, "Reading".
   - *Correct:* tested at one resonant torus; never at a shearless torus.
5. **"Stable or growing with $M$".**
   - *Text:* result.md l. 44; linear.md §5.
   - *Correct:* converged. The growth is the $\sqrt{N_q}$ row normalisation.
6. **"Consistent with Plunk (2020)".**
   - *Text:* "consistent with Plunk (2020), who gets first-order QA on one surface only" (result.md l. 74).
   - *Correct:* Plunk and Helander (2018, §3.2.2, App. F) prove the volume no-go at first order for the vacuum
     background $b=e_\phi$, and their system is $(R_n)$ for that $b$ (Verdict 2). Plunk (2020) does not address
     volumes.
7. **Missing prior work** in the brief notes, result.md and linear.md:
   - M20 Lemma 6 ($V(B)$);
   - M28 G7 and M45: the one-torus test, its regular form, the exceptional tori, Conjecture R2;
   - the graph facts 4db99d57, 1b4e9340, 076c6e13, aae3be07, a9f7a164.
8. **Evidence files.**
   - `jet1_plateau.txt` has a MemoryError traceback between its $n=1$ and $n=2$ lines.
   - The table of linear.md §4 and the resonant-torus run have no output file in git.
   - `cylinder_check.py` has no committed log.

## Relation to the graph

- **Lemma 1, Proposition 2. Known in substance** (M20 Lemma 6; [4db99d57](../../knowledge/graph/4db99d57.md)).
  Proposed as a note on 4db99d57, or as a new proved fact if the merge prefers:

  > *Linearisation of QS families about a symmetric shell (M281).* Let $(B_\varepsilon,p_\varepsilon)$ be a $C^1$
  > family (values in $C^3$) of MHS equilibria on a shell. Let them be QS with $2\pi$-periodic generators
  > $\tilde u_\varepsilon$, $C^1$ in $\varepsilon$, that preserve $B$, $B^\flat$ and the volume, with
  > $\tilde u_0=K_0$ a Euclidean rotation. Then $W=\frac1{2\pi}\int_0^{2\pi}s\,(\mathrm{Fl}^{K_0}_s)^*\dot u\,ds$ has
  > modes $W_n$ ($n\ne0$) in $V(B_0)=\{\operatorname{div}W=0,\ \sigma(W)B_0=0\}$, and $\dot B_n=[B_0,W_n]$.
  > Conversely, each $W_n\in V(B_0)$ is a first-order QS deformation. With $dp\ne0$ the hypothesis on
  > $\tilde u_\varepsilon$ holds where irrational tori are dense in the shell; on bands of constant rational
  > transform it is an extra hypothesis. For $B_0=G\nabla\phi$ the system is Plunk–Helander's (2018), and has no
  > solution on an open set for $|n|\ge2$.
  >
  > **proved, ACCEPTED** (M281 REVIEW, Verdict 2). Files: `swarm/M281/linear.md` §§1–2.

- **Screw pinch. New.** Proposed fact, *proved, ACCEPTED*:

  > For $b=\sin a(r)e_\theta+\cos a(r)e_z$ and a mode $(m,k)$ with $k\ne0$, $V(B)$ has a nonzero element of that
  > mode on a resonance-free interval iff $(m+\rho)^4=(m+2\rho)^2+(kr)^2$ there, with $\rho=kr\cot a$. The radial
  > residual is $i\sin^4a\,(\ast)\,u/(r(m\sin a+kr\cos a)^3)$. Exceptional profiles exist for every such mode, and
  > their solutions are helically symmetric deformations.

  Files: `swarm/M281/linear.md` §3, `swarm/M281/cylinder_check.py`, `swarm/M281/review/cyl_check2.py`.

- **$\mathcal J^2$ numerics. New evidence.** Add to [a9f7a164](../../knowledge/graph/a9f7a164.md) (Conjecture R2),
  which stays open:

  > M281 and a second engine (M281 REVIEW, Verdict 8). The second-order one-torus system has no kernel for
  > $2\le n\le10$ (lane: $n\le16$), with converged gaps, on these tori:
  > - generic tori of Solov'ev $\psi=R^2Z^2/E^2+(R^2-1)^2/4$, $F=F_0$, with $(E,F_0)=(1.3,1.8)$, $(1.0,1.0)$ and
  >   $(1.8,2.6)$. This covers $\iota$ 0.33–1.9, a resonant torus $\iota=2/3$, and $\psi_0$ from 0.005 to 0.07;
  > - the four $n=2$ exceptional tori of $(1.3,1.8)$;
  > - one force-free Bessel background ($\iota=0.93$).
  >
  > At $n=1$ the kernel is exactly the two rigid motions. Numerical (float64), CLAIM.

  Also a note on [1b4e9340](../../knowledge/graph/1b4e9340.md): the same conclusion, "no mode-$k$ element of $V(B)$
  on any shell", holds on these backgrounds through $\mathcal J^2$ (CLAIM).
- **Exceptional tori. New evidence** for [aae3be07](../../knowledge/graph/aae3be07.md):

  > In M281's normalisation, Solov'ev $(E,F_0)=(1.3,1.8)$ (M45's $c=400/169$, field direction rescaled) has $k=2$
  > exceptional tori at $\psi_0\approx0.0159407$, $0.0273086$, $0.0507444$ and $0.0569052$ ($\iota\approx0.80$,
  > 0.77, 0.69, 0.67). Evidence: M45's Floquet form in float64, a sign change of the real structure, and
  > $\sigma_{\min}(M_2-1)$ down to $2\cdot10^{-8}$. CLAIM.

  Files: `swarm/M281/review/m45_root.py`, `m45_root.txt`, `m45_root2.txt`.
- **$\mathcal J^1$.** The force-free "gap" of $\mathcal J^1$ is not to be recorded.
- **X142** ([513b380a](../../knowledge/graph/513b380a.md)). A cross-reference only. In the same toroidal vacuum
  background, $(R_n)$ has no solution on an open set for $|n|\ge2$ (Plunk–Helander). So any first-order QS there is
  confined to selected surfaces, as in X142. I have not checked whether X142's notion (angular QS on zero-transform
  tori) linearises to $(R_n)$.
- **OPEN_QUESTIONS 2.a.** Proposed addition: "Near axisymmetry, non-symmetric QA shells are excluded at first order,
  mode by mode, on the tested Solov'ev and force-free backgrounds (CLAIM; 1b4e9340, a9f7a164, M281)."

## Open questions

1. **Certificate per mode.**
   - For an analytic up-down symmetric background, $\rho_k(s)$ (M45 Lemma 3) is real-analytic on the regular range
     of tori. So $\rho_k(s_0)\ne0$ at one torus gives: $\mathcal J^1$ is injective off a discrete set of tori, and
     $V(B)$ has no mode-$k$ element on any shell of that background.
   - Can $\rho_k(s_0)\ne0$ be certified by validated integration of M45's 5-dimensional ODE? The difficulty is the
     hyperbolic multiplier, which grows exponentially in $k/\iota$.
   - At high $\iota$, M45's range, this is cheap. At $\iota<1$ it needs multiple shooting or high precision.
2. **Uniformity in $n$.** M45 expects the exceptional $\mathcal J^1$ tori to become dense over $k$ (its heuristic
   row 10); M281's background has four for $k=2$ alone. Is the $\mathcal J^2$ gap bounded below uniformly in $n$ on a
   fixed torus, in a norm adapted to $n$?
3. **Constant rational bands.**
   - About an axisymmetric band $\iota\equiv P/Q$, first-order (U1)-QS deformations satisfy
     $\operatorname{div}W_n=0$ and $\sigma(W_n)(B_0,\cdot)=c_n\,dp_0$ with $B_0\cdot\nabla c_n=0$. This is my
     derivation, CLAIM; the converse holds by the pullback argument.
   - For $P\nmid n$ there is no such $c_n$, and $(R_n)$ is unchanged.
   - For $P\mid n$, $c_n$ is one function of $\psi$ on the single resonant harmonic $|m|=|n|Q/P$.

   Is the relaxed $\mathcal J^2$ still injective on such a band?
4. **Nonlinear rigidity near tokamaks.**
   - The principal symbol of $(R_n)$ at $\xi$ is $W\mapsto\big((W\cdot b)\xi+(\xi\cdot b)W,\ \xi\cdot W\big)$. Its
     kernel is $W\parallel\xi\times b$ whenever $\xi\perp b$.
   - So $(R_n)$ is not overdetermined-elliptic on a shell, and per-torus jet estimates lose normal derivatives.
   - Is every QA equilibrium $C^k$-close to a tokamak shell axisymmetric there? Does the $\mathcal J^2$ gap give a
     tame estimate?
5. **Shearless tori and tuned profiles.**
   - Is $\mathcal J^2$ injective at a torus with $\iota'=0$?
   - Can a smooth non-analytic profile make $\rho_k$ vanish on an interval (the toroidal analogue of $(\ast)$)?
     Does $\mathcal J^2$ still exclude it there?
6. **Near-axis limit.** At what rate in the minor radius does the $\mathcal J^2$ gap close? In my normalisation it is
   $2.1\cdot10^{-4}$ at $\psi_0=0.01$ and $8.6\cdot10^{-5}$ at 0.005. Does the rate match the Garren–Boozer orders?

## What it answers

**The reduction is right, and most of it was already in the repository.** M281 proves that first-order QS
deformations of an axisymmetric shell are, mode by mode, the solutions of $(R_n)$. It then tests $(R_n)$ torus by
torus through the jets $\mathcal J^j$.
- $(R_n)$ is the project's $V(B)$ (M20 Lemma 6).
- $\mathcal J^1$ and $\mathcal J^2$ are M45's one-torus system (S1) and its "second-order neighbourhood (10 equations
  for 9 functions)":
  - [4db99d57](../../knowledge/graph/4db99d57.md) has Lemmas 1–4, proved;
  - [1b4e9340](../../knowledge/graph/1b4e9340.md): "no mode-k V(B) element on any shell; no axis needed";
  - [a9f7a164](../../knowledge/graph/a9f7a164.md): Conjecture R2.
- Neither the brief nor the lane cites M20 or M45. M281's numerics are new *evidence* for those facts, in another
  parameter range, rather than a new kind of result.

**What it adds.**
1. A coordinate-free derivation of the linearisation for families with moving periodic generators (Proposition 2).
2. The exact screw-pinch condition $(\ast)$.
3. $\mathcal J^2$ injectivity at transform 0.33–1.9, on generic tori, and (from this review) at four exceptional
   tori.
4. One force-free background.

I reproduced 3 and 4 with an independent engine. Two of the lane's $\mathcal J^1$ statements fail (Errors 1–2).
Neither affects the $\mathcal J^2$ conclusion.

**How far "near axisymmetry, to first order" carries.**
- *Proved.*
  - $C^1$ QS families through an axisymmetric shell, with strong generators, correspond to solutions of $(R_n)$.
  - If $\mathcal J^2$ is injective on a dense set of tori, $(R_n)$ is rigid on the shell.
- *Numerical, a CLAIM now resting on two engines.* $\mathcal J^2$ is injective for every $n\ge2$ tested, on every
  torus tested. So, mode by mode, no first-order non-axisymmetric QA deformation exists on any shell near those
  tori.
- *Conditional, in outline.* If $(R_n)$ is rigid for **all** $n\ne0$, every $C^\infty$ branch has axisymmetric Taylor
  jets, and every branch analytic in $\varepsilon$ is axisymmetric.
- *Not reached.*
  - all $n$: large $n$ is untested, and the number of exceptional $\mathcal J^1$ tori grows with $n$ (M45);
  - QS equilibria $C^k$-close to a tokamak that lie on no smooth branch. This is the nonlinear question, and $(R_n)$
    is not overdetermined-elliptic (Open question 4);
  - branches flat in $\varepsilon$;
  - bands of constant rational transform. There (U1) does not give the strong generator, and the modes $P\mid n$
    change (Verdict 2, Open question 3);
  - shearless tori;
  - tuned non-analytic profiles. The cylinder shows that tuning can create kernels;
  - tori near the axis, where the gap shrinks.
- *Practical reading.*
  - Take a design built as a small perturbation series off a tokamak. On every shell of the tested kind it carries
    a QA defect of first order in the amplitude.
  - First-order QA survives only on single surfaces (Plunk 2020), or, to first normal order, at the exceptional
    tori.
  - Real QA designs are at $O(1)$ distance from axisymmetry, and the result says nothing about them.

**At finite amplitude everything is open.**
- No construction and no theorem. The existence of a useful QS shell (U1)–(U3) stands exactly as in the brief.
- The only finite-amplitude content is Lemma 1. It reformulates QS with given Boozer data as B-isometric,
  volume-preserving deformations of Euclidean space.

**X314's necessary conditions.** The lane received them at 12:17 and listed them as Next step 4 without using them.
They change no M281 result: every shell M281 tested is sheared.
- *Pressure bands.* The radial return formula $T'-\Theta p'=-2\mathcal K$ forces $\mathcal K$ to be affine in
  $\Theta$ on each closed-line QS torus.
  - It is a consequence of exact QS with MHS, so a first-order deformation about a tokamak band satisfies its
    linearisation automatically. At first order it adds nothing beyond the relaxed system of Open question 3.
  - Its use is at finite amplitude: a computable test on one closed-line pressure torus.
  - It needs only the contravariant form and a period-$2\pi$ generator, so it applies exactly where Proposition 2's
    $B^\flat$-invariant generator may fail.
- *Force-free bands.* Q's smooth flatness is a finite-amplitude rigidity at a torus of revolution. Any isometry that
  preserves the torus, its strength and its class preserves the field to infinite order there. This narrows the
  rational-band loophole without closing it in the smooth category.
- Both are the right first checks for any closed-line candidate, for example from M302.

**Premise.** The brief's reading of "practically useful" as (U1)–(U3) is sound. The small-amplitude route was a
reasonable choice, and the lane says plainly what it did not do. The brief notes missed M20, M28 and M45, which had
settled three things:
- the regular form of $\mathcal J^1$;
- its exceptional tori, a codimension-one event under up-down symmetry;
- $\mathcal J^2$ rigidity, posed as Conjecture R2.

A lane started from M45 would have aimed at a certificate rather than at rediscovery.

## Tools and techniques

- **Circle averaging of the generator** (Proposition 2). It turns any $C^1$ QS family with moving periodic
  generators into a deformation at fixed data, with no normal form. It is also the tool for linearising about a
  non-symmetric QS shell, if one is ever found.
- **Exact series-reversion jets** (`review/jet_indep.py`).
  - It computes Taylor coefficients in the flux label by power-series reversion along rays, with covariant $L_Wg$
    and an $L^2$ normalisation in which the singular values are monotone in $M$.
  - It takes seconds to a minute per torus and works for any analytic Grad–Shafranov background.
  - Convergence studies are cleaner with it than with Chebyshev fits and a $\sqrt{N_q}$-scaled residual.
- **For $\mathcal J^1$, use the Floquet form, not collocation.** At $\iota/n\lesssim1$ the hyperbolic multiplier
  ($10^8$–$10^{21}$ here) sets a collocation plateau near $1/|\mu|$, which hides exact kernels. The real structure
  then locates them by a sign change: `review/m45_root.py` bisects on $\prod_j\sin(\theta_j/2)$ over the unimodular
  multipliers.

## Important

1. **The graph merge should not record M281's per-torus rigidity as a new kind of result.** It is M45's one-torus
   test (4db99d57, 1b4e9340, a9f7a164), found again.
   - M281's value is new evidence: generic-torus $\mathcal J^2$, lower transform, force-free, and from this review
     $\mathcal J^2$ at four new exceptional tori. Add to that the derivation of Proposition 2 and the screw pinch.
   - Brief writers should be told that $V(B)$ and the one-torus test already have a graph group ("One-torus test").
2. **Two $\mathcal J^1$ statements are wrong** (Errors 1–2).
   - The force-free first-order gap was an unconverged number.
   - The lane's own Solov'ev background has four $n=2$ tori where $\mathcal J^1$ has an exact kernel. Collocation
     cannot see them.
   - The robust statement is $\mathcal J^2$. I reproduced it with an independent engine in every case of the table,
     including those four tori.
3. **Proposition 2's remark fails on constant rational bands.** That is the class M281 names as the remaining
   near-symmetric loophole, so the linearisation there must be redone (Open question 3).
4. **For the user's question.**
   - Near a tokamak there is no useful QS shell to first order, on the tested backgrounds (CLAIM, two engines).
   - The reduction is proved, and in substance it is old.
   - The rigidity is numerical and holds mode by mode.
   - "To first order" does not reach finite amplitude, isolated nearby equilibria, flat branches, or constant
     rational bands.
   - At finite amplitude nothing new is known.

## Next steps

1. **Certify modes $k=2..6$ on one Solov'ev background (recommended; 4–8 h, one core).**
   - Use M45's 5-dimensional ODE with validated integration (interval or Taylor-model shooting, multiple shooting
     against the hyperbolic growth) of $\rho_k$ at one generic torus.
   - With Open question 1, this gives: no mode-$k$ first-order QA deformation on any shell of that background, for
     those $k$. That makes 1b4e9340 a theorem for those $k$.
   - It is cheaper than the lane's proposed collocation-plus-tail certificate of $\mathcal J^2$.
   - Start at high transform, M45's $c=2$, $s=1/4$, where $|\mu|=46$ at $k=2$.
2. **Constant rational band (recommended; 4 h).**
   - Write the relaxed system of Open question 3.
   - Solve Grad–Shafranov for a band with $\iota\equiv1$ or $1/2$.
   - Run the relaxed $\mathcal J^2$ with `review/jet_indep.py`: drop the resonant harmonic of $\sigma(b,\nu)$ and
     add $j$ scalars.
   - Evaluate X314's per-torus test on the same background as a calibration.

   This closes or opens the one near-symmetric loophole M281 names.
3. **Large $n$ (days).** A WKB analysis of $\mathcal J^2$ on one torus, aiming at a uniform gap. The hyperbolic
   Floquet pair is the place to start: M45 has modulus 46 at $k=2$ and 41040 at $k=9$ for $c=2$, $s=1/4$; here it is
   $3.7\cdot10^8$ at $n=2$.
4. **Nonlinear local rigidity (weeks).** Only after 1–3. The loss of derivatives of Open question 4 is the obstacle.
5. **Do not** extend the full-shell collocation (`linqa*.py`), and do not refine $\mathcal J^1$ singular values in
   collocation norms.
