# Solving the transverse equations on the disk

This completes [transverse.md §2](transverse.md), using [spin-inverse.md](spin-inverse.md). The loss in the linear solve is a fixed number of ordinary derivatives and a power of the strip loss at each order. We smooth the increments in the disk as well as time. No changes of angular coordinates are used in this iteration.

Use $Y=(U,Z,d,A)$ and residual $\mathcal F$ of (3),(4) with all terms moved to the left. In this file $e_j=|\mathcal F(Y)|_{j,w}$, $B_j=1+|Y|_{j,w}$, and $k=60$. Coefficient and parameter bounds are uniform for $Y$ close to $Y^0$ in $C^k$ on the strip. The formulas (1) are regular with no inverse small parameters. For example $h=1+\kappa H$ with
\[
 H=2(\sigma U_1+Z_t)+\kappa(\sigma U_1+Z_t)^2+D_0\cdot D_0.
\]
Use the analytic function $\log(1+\kappa H)/\kappa$ near the reference. Hence for $j\ge k$,
\[
 e_j\le C_j B_{j+1} .                                         \tag{20}
\]
This follows by the chain rule and interpolation between low and high derivative norms on each shifted domain, as in the proof of (17). Mean integration and taking the trace are bounded in the indicated sup norms.

For a correction $\Delta$ obtained from (8) with right side minus the residual, the error $\mathcal F(Y)+\mathcal F'(Y)\Delta$ in $C^k$ is bounded on a common strip by
\[
 C e_{k+1}|(v,\eta)|_{k+1}
\]
provided $B_{k+2}$ is bounded by a fixed constant. Indeed the difference of (7) from the approximate derivative uses only products involving $Qb,Q\mu$ and their first derivatives as described in transverse.md. The Taylor remainder at a small increment $V_1$ is bounded by $C|V_1|_{k+1}^2$ under the same hypotheses. The more precise assumption of closeness through order 180 will hold below.

## Iteration

Take $w_i=W(1+2^{-i})$ with $2W\le w_0$ in the range of the inverse, and $\delta_i=w_i-w_{i+1}$. Start from the seed $Y^0$ at $i=0$. Solve for $\Delta_i$ by (8) on the current strip. On width $w_{i+1}$ set
\[
 Y_{i+1}=Y_i+S_{N_i}\Delta_i,\qquad
 N_0=\nu^{-1/1200},\qquad N_{i+1}=N_i^{3/2},\qquad
 \nu=\sigma+\kappa .
\]
Here $S_N$ satisfies, at the same width,
\[
 |S_N u|_j\le C_j N^{j-l}|u|_l,\qquad
 |(1-S_N)u|_l\le C_j N^{l-j}|u|_j,\quad 0\le l\le j.
\]
For the disk variables use exactly the elementary extension and convolution proved in [iteration.md §3, (28)](iteration.md). For $d$ use periodic convolution in the circle alone, and for $A$ use identity. The estimates use rotation and time equivariance of the smoothing. The analytic angular strips are kept while smoothing the radial variables.

We verify inductively on the current strip
\[
 e_k\le N_i^{-1000},\qquad B_{20000}\le N_i^{200},             \tag{21}
\]
and smallness of $|Y_i-Y^0|_{180,w_i}$. Initially $e_j=O_j(\nu)$ at every fixed order and (21) holds for small $\nu$. For any fixed finite set of constants and powers of $\delta_i^{-1}$ their indicated products are at most $N_i$ after decreasing $\nu$ uniformly for all $i$, because $\log N_i$ grows geometrically. We use this for the finite orders involved in the induction.

By (20), $e_{19999}\le N_i^{201}$. Interpolation with $e_k$ gives $e_{220}\le N_i^{-980}$. Similarly $B_{220}\le N_i^5$ by interpolation with the low norms. Thus (17) gives on width $w_{i+1}$
\[
 |\Delta_i|_{180}+|(v_i,\eta_i)|_{180}\le N_i^{-970},
 \qquad |S_{N_i}\Delta_i|_{180}\le N_i^{-965}.                  \tag{22}
\]
For the tail use (17) at $j=19959$ to give $|\Delta_i|_{19959}\le N_i^{205}$, so $|(1-S_{N_i})\Delta_i|_{k+1}\le N_i^{-3000}$. The derivative error above, the derivative applied to the smoothing tail and the Taylor remainder at the smoothed increment sum to at most $N_i^{-1800}$. This gives the first part of (21) at the next stage. Summability in (22) preserves the small neighborhood.

At any fixed $j\ge k+41$, smooth the estimate (17) at order $j-41$ and use (20). This gives
\[
 B_j^{\rm next}\le C_j \delta_i^{-q_j} N_i^{41} B_j .
\]
At $j=20000$ the right side is at most $N_i^{300}=N_{i+1}^{200}$. This completes the induction. The same recurrence for each further fixed $j$ gives $B_j\le C_{j,\nu}N_i^{200}$ since the prefactor excluding $N_i^{41}$ is eventually less than $N_i$. Interpolate the increments between (22) and arbitrarily high fixed orders, using the bound at the next stage $C_{j,\nu}N_i^{300}$ as well. This proves convergence with all derivatives on the fixed strip of width $W$, with holomorphic angular dependence on the interior. The solution is real and solves (3),(4) by the residual bound.

Finally the first *unsmoothed* correction has size $O_j(\nu)$ at every fixed derivative order on width $w_1$, by (17) on the seed. Its smoothing tail is $o(\nu)$ in $C^{180}$ by using one higher order. All later increments in (22) sum to $O(N_1^{-965})=o(\nu)$. In particular the true difference from the seed is $O(\nu)$ through order 180. This is the estimate used for the exceptional Fourier row in transverse.md.
