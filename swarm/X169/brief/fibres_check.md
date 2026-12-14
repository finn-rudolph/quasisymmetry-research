# Brief writer's reading check of M183's referee extension

Target: [M183 review/fibres.md](../../M183/review/fibres.md), the infinite-spectrum case for two angular QS levels in
M183's single-chart harmonic-morphism vacuum class (graph [ce40b8f3](../../../knowledge/graph/ce40b8f3.md), CLAIM).
This is an **internal** check by the brief writer. It is not independent evidence and changes no grade.

The earlier reductions B, B′ and B″ are ACCEPTED ([2229f7c4](../../../knowledge/graph/2229f7c4.md), M183 REVIEW items
1–4). They leave two transverse tori with $M_1M_2\ne0$, the same potential period $T$ and identical **infinite**
nonzero spectra of $H=|B|^{-2}$ in potential time. I checked the remaining steps in order.

1. **Midpoints.** $L=\langle H\rangle$ (time mean along the flow) is quadratic along each fibre segment, with leading
   coefficient $A>0$ constant on the segment (item 1, drift equation). $L\equiv L_j$ on $S_j$, since each torus carries
   translates of one profile. Equal values at the two crossings of each torus put both pairs symmetric about the
   **single** vertex of $L$. Correct.
2. **Ratio identity.** At each time the instantaneous $H$ is $a s^2+bs+c$ in the centred variable. Differences across
   $\pm d$ and $\pm D$ are $2bd$ and $2bD$, so their ratio is $R=D/d$ whatever $a,c$ are. Taking the modulus of the
   $m$-th Fourier coefficient removes the sign convention for $\pm$. This gives (2). Correct.
3. **Weak limit.** $\Delta_j'\ne0$ on $J$ because $u_\sigma$ has opposite signs at the two crossings and $k_{j,\sigma}$
   has one sign. Hence $\Delta_j$ is a $C^1$ diffeomorphism of $J$, and Riemann–Lebesgue after substitution gives
   $\int v\sin^2(\pi m\Delta_j/T)\to\frac12\int v$, also with weight $vR^2$. Since $b_m$ depends only on $f_1,f_2$,
   $\int vR^2/\int v$ is the same for every test function, interval and crossing. So $R\equiv R_*$ on all regular
   crossings. Identical spectra (B′) make $b_m$ finite and positive. Correct.
4. **Tangency.** $(n\cdot\nabla L)^2=4A^2d^2=4A(L_2-L_1)/(R_*^2-1)$, bounded below by a positive constant on the
   compact solid. At a boundary point of $\{du|_{C_1}\ne0\}$ the fibre direction is tangent to $S_1$. There
   $n\cdot\nabla L=0$, because $L$ is constant on $S_1$. Crossings over common regular values are dense in the open set:
   Sard, plus the preimage of a full-measure set under a submersion is dense. Continuity then gives the contradiction.
   Correct.

The three points the referee flagged (common period, quantifier over all regular inner crossings, limiting vertical
derivative) are 3, 3 and 4 above. I found no gap. Scope: the result holds only inside M183's class (single-valued simple
root chart $N(\zeta)\cdot x=g(\zeta)$, $B=\nabla\operatorname{Im}F(\zeta)$, both solids in the chart). It says nothing
about general vacua, force-free fields or pressure. A lane that uses it as a step should quote it as CLAIM until a
referee upgrades it.
