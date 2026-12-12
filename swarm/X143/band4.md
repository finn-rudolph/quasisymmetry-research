# Uniform obstruction for the requested sector pair, including large controls

**Main CLAIM for review.** Fix $R,M>0$. Allow all input sectors $|k|\le4$ in the recursion of [calculation.md](calculation.md), with
\[
 \sum_{N\ge2}R^N\sum_{k,\pm}|c_{N,k,\pm}|\le M .
\]
There is an $s_*(M,R)>0$ such that if **one** pressure torus $p=-2s^2$, $0<s<s_*$, on the regular nested branch from the axis is QS, then every nonzero input sector vanishes. This includes the pair $k=\pm2,\pm4$ with arbitrary sector-zero controls at every degree. The bound concerns only the prescribed harmonics. There is no cutoff on products, transverse degree or the time frequencies of the resulting field.

Here the branch means the boundary of the inner pressure region containing the axis with regular intermediate leaves, as in the brief. For example take a negative definite quadratic maximum of pressure and the first surrounding level. The proof does not need a uniform lower Hessian bound. The same conclusion holds for a surrounding regular contour contained in the common small label tube below. A component unrelated to the inner pressure region is outside the statement. The threshold is existential, and may shrink with $M$ or as $R$ decreases.

The argument uses the [uniform analytic estimates](analytic.md) and §§1–5 of [the small-data proof](one_radius.md), with changes described below. The new issue is a possible loss of rank at a finite axisymmetric control. We keep a further compatibility row to handle it. The whole argument allows the inputs to depend on the single test pressure.

## 1. Consequences of a QS trace for the quadratic data

All $O$ bounds below are uniform for fixed $M,R$. By §1 of the analytic estimate there is a common embedded label tube with uniform bounds on all jets needed here. The quadratic pressure is
\[
 p_2=-2|y|^2-\tfrac43(c_{2,-4,+} z^2+\overline{c_{2,-4,+}}\bar z^2),
 \qquad z=y_1+i y_2.
\]
Some ray therefore hits the first level at label radius at most $C s$ because $p_2$ is at most $-2$ in some unit direction. Indeed along that ray $p$ decreases to this value in the near-axis chart, so the segment before the hit belongs to the inner pressure region. On a transverse QS torus, magnetic-time profiles have the same Fourier amplitudes on all lines. This follows by transporting lines along a commuting transverse generator, or from the first phase equation. The parallel case fails by the period and circulation argument of S5 §1 (already $f_2\ne0$ on the indicated line). In the common tube $|f_2|=|y|+O(|y|^2)$, which bounds the entire connected QS contour by $C' s$ as it cannot cross a larger fixed radius in this tube. One can equivalently continue along the torus in physical coordinates, using that on the fixed outer boundary of the tube $|f_2|$ has a positive lower bound. All its radii agree to $O(s^2)$, and they are bounded below by a multiple of $s$ since $p=O(|y|^2)$. The contour surrounds the axis, so comparison of the pressure in all directions gives
\[
 c_{2,-4,+}=O(s).
\]
In particular the quadratic form is now uniformly close to the radial one, and the contour is a polar graph with radius $s+O(s^2)$.

In fact, writing $r$ for the matching background radius $p_0(r)=-2s^2$ as in the linear proof,
\[
 c_{2,-4,+}=O(r^2),\qquad
 c_{2,k,\pm}=O(r)\quad (k\ne0). \tag{16}
\]
To see this, divide the nonradial quadratic pressure on the unit circle by $4s$ and call the result $h_2$. Let $h_3=p_3/4$ there. The graph in original units is $s+s^2(h_2+h_3)+O(s^3)$. The normalized density is
$1+s(2h_2+3h_3)+O(s^2)$, by differentiating the pressure at fixed data (in particular $h_2$ carries $1/s$). These expansions hold with angular derivatives by implicit inversion. The time-mean $A$ is $O(s^2)$. In $S/s^2$, the resonant quadratic input contributes $O(s)$ through the fixed-label strength, and each other quadratic nonzero-sector input contributes $k c_{2,k,\sigma}$ at $(n,m)=(2\sigma,4\sigma+k)$. For each mode $L$ of $h_j$ the displacement and density add $(j-L)(h_j)_L$ at $(L+1,2)$ and $-(j+L)(h_j)_L$ at $(L-1,-2)$, as in [the jet proof](germs.md). All errors are $O(s)$. Since $h_3$ has odd label indices, $(n,m)=(1,-2)$ gives $-4(h_2)_2=O(s)$. This yields the first bound in (16). For the positive-sign direct input at $m=2$, the $(0,-2)$ row gives $-4(h_3)_1=O(s)$ and then $(2,2)$ bounds the input. Reflection and the direct rows at $|m|\ne 0,2$ finish (16), using $s=r+O(r^3)$.

## 2. Linear estimates with arbitrary bounded sector-zero background

Use the notation of [one_radius.md](one_radius.md). Until the nonlinear step all variables except background coefficients denote first variations. Constants may depend on $M,R$. Equations (2)–(7), (9), (10), (11) there use only bounded backgrounds, with (11) initially away from $\lambda\pm1$. In particular $|a_0|+|a_1|\le C(E+V_p)$ and $|h_\lambda|\le Cr(E+V_p)$. Odd sectors need no change. Write
\[
 \gamma=c_{2,0,-}
\]
for the background coefficient multiplying $\bar\zeta^2$. It can be complex. In integral sectors $k=-2\lambda$ the exceptional index $N=\lambda+1$ now has
\[
 P^{(1)}(h_N=1)=(4N-16\gamma)\rho^{N+1}e^{i\lambda\beta}. \tag{17}
\]

Here are details of the changes to the computation of (8). Write $Z=x_1+i x_2$. Add $\gamma(1,-i/2,-i)\bar Z^2$ and its conjugate to $U_2$. The derivative $T_b$ of the displayed term has vector $(-7i/2,-1,-4)\gamma$. Pairing with $(1,i,i)Z^N$ and $TV=(i,-1,-2)Z^N$, the new determinant and wedge sources $J_1,W_1$ are increased respectively by $-8N\gamma Z^{N-1}\bar Z$ and $-48N\gamma Z^{N-1}\bar Z$. The conjugate background term gives zero by the wedge of parallel gradients. The force source is unchanged. The $c_1$ correction in §3 of the linear proof is $-40iN\gamma Z^{N-1}\bar Z$ and the projected $B_{*,1}$ increases by $12\gamma Z^N\bar Z$. This proves (17).

For $\lambda=1$ there is no $h_\lambda$ or $h_{\lambda-1}$. Equations (7),(11),(17) give $a_1=3a_0+O(E+rV_p)$, since the only possible remaining first-order pressure is cubic. The lower row of (9) gives $a_1+a_0=O(E+rV_p)$. Thus both are bounded by this error and the upper row bounds $h_2$ as well. This recovers all of (1) for $|k|<4$ without smallness of the background.

For $\lambda=2$ set $u=h_3$ and $e=E+rV_p$. The two rows of (9) and the pressure formula yield
\[
 \begin{aligned}
 (S_k)_3&=-4u+a_1-2a_0+O(r(V_p+E)),\\
 (S_k)_1&=-a_1-2a_0+O(r(V_p+E)),\\
 a_0&=-h_2/(3r)+(3-4\gamma)u+O(e),\\
 a_1&=-2h_2/(3r)+(12-16\gamma)u+O(e).
 \end{aligned}
\]
In particular
\[
 a_0=-u+O(e),\quad a_1=2u+O(e),\quad h_2/r=(12-12\gamma)u+O(e),
 \qquad (2-8\gamma)u=O(e). \tag{18}
\]
At $\gamma=1/4$ the last coefficient vanishes. This is why keeping only the two second harmonics after the ordinary rows is insufficient here.

## 3. A further row at time $-4$

We will show that the label-zero row is
\[
 (S_k)_0=(-10+52\gamma)\,r u+O(r e). \tag{19}
\]
Together with $13/2$ times the last coefficient of (18), the coefficient in (19) sums to **3**, including at $\gamma=1/4$. Hence
\[
 r|u|\le C(E+r^2 V_p). \tag{20}
\]

We give the derivation including the error order. The fixed-label first variation at label zero has
\[
 \mathcal F_0=-\tfrac23 h_2 + (3+18\gamma)r u+O(r e). \tag{21}
\]
For the leading term, $P^{(0)}=-4h_2 Z^2/3$, and the first component of the pressure correction $\partial_2^2\mathcal L P^{(0)}/2$ has label-zero boundary coefficient $h_2/3$. The leading strength there is minus twice that. For the order-$r$ term the only needed input is $u$. Indeed expand the reconstruction via (2)–(4) one order further as for (7). At a fixed Fourier row the first-order corrections to $V$ and $2b\cdot TV$ involve only finitely many $h_n$ by the same angular-index argument. Their errors are $O(r^2 V_p)$ in that row, since the interior bound in $H^p$ suffices even after a tangential derivative at the boundary. Every relevant $h_n$ except $u$ is $O(e)$ by (11) and the fixed first jet.

For $u=1$ use the sources of (17) with $N=3$. In $B_{*,1}$ the coefficient of $Z^2\bar Z^2$ is
\[
 -\{(3-24\gamma)-(9-120\gamma)\}/8=3/4-12\gamma .
\]
The pressure term from $(12-16\gamma)Z^3\bar Z$ adds $-3(12-16\gamma)/16$. The sum is $-3/2-9\gamma$. Neither the force potential nor $P^{(1)}$ has a label-zero term here, and $T_b U_1\cdot TV^{(0)}$ has none either. Multiplication by $-2$ proves (21).

The background coefficient of $e^{-2i\beta}$ in $F$ is $r^2(1-2\gamma)+O(r^3)$. Hence the displacement and the variation of $v$ in this row, using the precise $q$ and $\delta v$ estimates below (9), give
\[
 (S_k)_0=2\mathcal F_0+r(4a_0+2a_1)(1-2\gamma)+O(r^2(V_p+E)).
\]
The combination $4a_0+2a_1$ is $O(e)$ by (18). Inserting (21) and $h_2/r$ from (18) proves (19). For an exact arithmetic check of these eliminations at three inputs, including the critical control, see [corner.py](corner.py) and [corner.txt](corner.txt). The proof for arbitrary $\gamma$ uses the formulas above.

For use with the tail, in sector $k=-4$ we also have
\[
 W_*\le C(E/\sqrt r+|u|),\qquad
 |h_{-2}|\le C e,\qquad |h_2|/r\le C(e+|u|). \tag{22}
\]
Only the first estimate needs explanation. Formula (13) of the linear proof still holds since $|h_2|\le Cr(E+V_p)$ was established before the exceptional row was solved. Remove the $u$ coefficient from the harmonic input of the shift. Project the output away from labels $1,3$ to discard the two terms in (9). On the remaining input the missing rows of the shift plus identity cost at most $Cr|h_2|$ from $2\to3$ and zero at $1$. The removed $u$ contributes at most $Cr|u|$ to the projected shift output. The displacement error in (9) is $O(r(V_p+E))$. Applying the shift bound and adding back the fixed input $u$ gives $\sqrt r W_*\le C(E+r W_*+\sqrt r |u|)$, hence (22). Conjugacy gives the reflected estimates.

## 4. Why the nonlinear products cannot fill the missing row

Sum $W_*,E$ over sectors, writing $W,E$ for the totals and $W_o,E_o$ for $0<|k|<4$. Write $E_4$ for the sum in $\pm4$. Take $x,x_0,Y$ as in [analytic.md](analytic.md), with subscripts $o$ for the inputs in those other nonzero sectors. Equations (16) give
\[
 x_0=O(r^4),\qquad x=O(r^3),\qquad Y=O(r^{3/2}).
\]
Here $x_0$ is just the pair at $N=2,m=0$. The remaining degree-two terms $x_{2,\mathrm{rest}}$ (nonzero sectors, $m\ne0$) are bounded by $C(E+rW)$ by (1),(22). The extraction and interpolation in §6 of the linear proof give $x_{\ge3}^2\le C_M r^3 W$ and the corresponding estimate for the other sectors alone. In that argument the fixed high analytic bound uses $M$ in place of small data. Also $|u|\le C W$ directly by (5) or the extraction and bounded jets.

Consequently
\[
 \begin{aligned}
 x_0^2/r^3 &\le C r^2(E+rW+|u|),\\
 x_{2,\mathrm{rest}}^2/r^2 &\le C r(E+rW),\\
 rY^2 &\le C r(E+W).
 \end{aligned}
\]
The first line uses $x_0/r\le C(E+rW+|u|)$ from (22). The third uses $x_0^2/r^2\le x_0^2/r^3$ for $r<1$. At a physical QS leaf (A) gives $E\le CrY^2$, so $E\le CrW$ and $W_o\le C\sqrt r\,W$ by the linear estimates outside sector four.

Finally the second derivative of the trace at the background adds input sectors. This follows termwise in the recursion and the implicit contour solve. Time averaging preserves the sector, the normalized angular mean removes every nonzero sector of a time mean, and analytic products preserve the grading. Thus no quadratic term with one input from $\pm4$ and the other from the allowed **nonzero** sectors can land in $\pm4$. The quadratic coefficient in these output sectors is bounded by $CrY_o^2$ by the same parameter disk as in (A) restricted to the other inputs. The Taylor remainder starting at cubic order costs $CrY^3$ by Cauchy's inequality on the full disk. It follows that
\[
 E_4\le C(rY_o^2+rY^3)
 \le C\{r(E_o+rW_o)+rW_o+r^{3/2}rY^2\}
 \le C r^{3/2} W .
\]
Here $Y_o=x_o/r^{3/2}$ since the other sectors have no $m=0$ input. This extra gain is needed because (20) has $r$ on the left. Equations (20),(22) now give $|u|\le C\sqrt r\, W$ and $W_*\le C\sqrt r\, W$ in sector $-4$, likewise in its conjugate. Together with the other sectors this forces $W=0$ for sufficiently small $r$. The input extraction in §6 of [one_radius.md](one_radius.md) then leaves only sector zero. This proves the claim.

The proof uses the bandwidth bound to limit the exceptional indices to $N=2,3$, and again for quadratic sector separation. For larger bandwidth the small-data result of [one_radius.md](one_radius.md) still applies with its stated gauge convention. The unrestricted accumulating-leaf result of [germs.md](germs.md) needs neither smallness nor a sector bound.
