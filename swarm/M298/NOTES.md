STATUS 11:40 | now: wrap-up (all deliverables written) | since last: arc_numeric.py: Lemma 1 numerically confirmed (c_obs uniform in N, xi, nA; Moebius control collapses x100); Lemma 3 ratio -> G at O(1/N) | next: final sync and return

# M298 notes

Start 10:54, deadline 14:54 (4 h). Cores 6-7, 3 GB.

## Picture (11:15, by hand; to be checked)

1. **Where the six rows fail at zero pairing.** E1b R.3 puts $r_h=A\,Xh$ into $\mathcal E$ because
   $h$ is small under Src (shear). At zero pairing $h$ is not small, $Pw$ contains $I'Dr$, i.e. in
   scaled variables $(P-p_u)W=I'R+m_WU+\mathcal E$ with $R=r/\lambda^3$. Since $r=Aw-A^2Xs$,
   $R=i\kappa W-A^2X(s/\lambda^3)$, $\kappa=nA$: not small when $\kappa=O(1)$, and $R$ is an
   independent state of the meridian system. Row 1 on the kernel becomes $JI'(h+F_*r+\mathcal GW)$.
   Same finding as M287 inbox_test §1 (independently).
2. **Route that works (eight states, six rows, no pointwise second factor):**
   - HM1 (one arc): on an arc $\Gamma$ of the join with $|J|,|L_f|\ge c$, the six rows slave
     $U=(Y,s,h)$ to $(W,R)$; phase-removed $\dot W=R+eW+\dots$, $\dot R=O(\cdot)$, $\dot h=\mathcal E$,
     and $h=\Phi_WW+\Phi_RR$ pointwise. Three constants, observability on $\Gamma$ iff
     $\{1,\phi_1,\phi_2\}$ independent, i.e. Schwarzian of $F_j$ in the clock $\not\equiv0$ on
     $\Gamma$. The common phase $e^{in\vartheta}$ cancels: **uniform in $nA$**, no shear, no
     periodicity. At an isodynamic join the $(w,r)$ columns of every row lie in the
     $T$-differential ideal of $H$ (closed recursion because $PU$ has no $w,r$), so $\xi^j$ scales
     out: no moderate-mode problem.
   - HM2: $h$, $R$ transported ⇒ small on the whole meridian.
   - HM3: six rows on $(Y,s,W)$ with $h,R$ as sources, pointwise; leading det
     $=\pm\det\mathcal F\cdot J^2I'\mathcal G$ (E1b Steps 4, 11); node lemma (finite order of
     $\beta$, $L_f$, $G_j$ at every point). Zeros of $J$ never crossed by propagation.
3. Degenerate case for HM1 in 34 only: $A'(t_0)=0$ and $b\rho^2$ constant on the join meridian
   ($L_f\equiv0$ on the join). Not in B4.4b/c ($\widehat S=-2t(1+\eta)$).

## Dead ends

- Two-point elimination (M280 B4.4 §6): drops $r$; needs three points (M287 found the same).

## Done

- **rows_r.py** (exact, sympy, 38 s, internally checked; output rows_r.txt): rows.py with
  $r_h$ kept. C1 no $1/A$ in the constraint and in $Pw$. C2 $Pw$'s $r_h$ column is exactly $I'D$, so
  scaled $(P-p_u)W=I'R+m_WU$: **R.3 holds with $R$ in $\mathcal E$ only if $r_h$ is small.**
  C3 $PU$ has no $w,r_h$; $PR=-Am\,h$. C4 constraint's $w$ column is $H$ and its $r_h$ column is 0,
  at all orders in $D$. C5 row 1 has the $r_h$ coefficient $HI'$, and on the kernel it is
  $JI'(h+F_*R+\mathcal GW)$. C6 the $A=0$ limit exists.
  C2–C4 plus $C_{i+1}=TC_i+C_iM$ give the H-ideal lemma: the $(w,r)$ columns are
  $c_w^{(i)}=(T+p_u)^iH$ and $c_r^{(i+1)}=Tc_r^{(i)}+I'Dc_w^{(i)}$.

- **check2.py** (exact arithmetic at 6 random rational points, 3 with $A=0$; output check2.txt):
  D1 $m_W$ has no $h$ entry and is $O(A)$ on $U$. D2/D3 the leading $6\times6$ on $(Y,s,w)$ is
  $\pm\det\mathcal F\cdot J^2I'\mathcal G$ and on $(Y,s,h)$ it is $\pm\det\mathcal F\cdot J^2I'$;
  $\det\mathcal F=\pm B_0q(L_f)q(L_fN_2)$.
- **arc.md**: failure point and witness (§2); Lemma O (observability on an arc), Lemma M (not
  Möbius in the clock), Lemma 1 = HM1, Lemma 2 = HM2, Lemma 3 = HM3; assembly; scope (two gaps,
  34 only); remark: B4.4c at $j\ge2$ = Lemmas 1–2 + E1b verbatim. CLAIM, by hand.
- **result.md**: answers 1–3, cost (no Lean gain against M287's 200–300 / 1,300–2,100 lines),
  recommendation to keep 34's route for B4.4b and M287's for B4.4c.
- 34's witness (02/41 poloidal band): $b\rho^2\approx2\sqrt t(4\cos^2a+\sin^2a)^{1/2}$ near the
  circle (by hand), not constant, so gap (a) does not occur there.

## Tool denials

- 11:24 `swarm/sw run M298 -c "..."` (numerical check of $b\rho^2$ on 34's witness) was denied
  (don't-ask mode). Not retried in another form; replaced by the leading-order formula by hand.

- **arc_numeric.py** (float64; output arc_numeric.txt): free-coefficient model meridians.
  $c_{\rm obs}$ stable in $N\ge10^3$, uniform in $\xi$ after scaling, the same at
  $nA\oint I'/2\pi$ integer and half-integer. The Möbius control gives 0.0023 against 0.29. The
  determinant ratio tends to $\mathcal G$ at $O(1/N)$. Added to result.md items 8b and 8c.
