# A sixth-degree amplitude gives a $C^{12}$ sufficient order

**CLAIM, internally checked.** In [the two-degree theorem](short.md), with the same angular hypotheses, a circular core and zero Hessian, one may take **$r=12$**. Here are all changes. The $C^{16}$ argument uses coarser widths and does not depend on this improvement.

The key saving is that the widest mixed term in the second pressure row acquires the same small multiplier **twice**. It is already a lower row by (59). We give the exact division-free calculation. [Symbol checks](checks/symbols.txt) test the indicated principal factors and projections, without taking a sample of a field.

## 1. The two degrees are six and seven

Take $m=6$. Use the rectangular transverse plane, projection convention and notation of [amplitude.md](amplitude.md#three-types-and-one-functional). In this section all identities are modulo smooth rows on $\mathcal Y_5$, the transverse array through degree five. Write $U_m,V_m$ for the positive harmonic amplitudes of $u,v$ and $E_m,W_m$ for the two real coefficients.

At degree six, (55), (57), (59) give
$$
   U_m\equiv C\lambda V_m,\qquad
   \lambda^2 V_m\equiv0,\qquad k^2 E_m\equiv0.               \tag{D1}
$$
These are identities with smooth lower rows. In (53) at index $m-1$ the harmonic projection gives $\lambda U_m$ a lower row, (52) gives the first identity and hence the second, and the real $\xi^{m-3}\eta$ column gives the third since $a=k$ in (50). The constant denoted by $C$ is a smooth coefficient. The same rules hold in the negative sign with $\bar\lambda$. After using (D1) and (57), (55) has harmonic inputs of width zero and real inputs
$$
        u_m=0,\quad z_m=E_m\xi^m,\quad v_m=-k E_m\xi^m,\quad
        w_m=W_m\xi^m+m k E_m\xi^{m-1}\eta                   \tag{D2}
$$
in the real type. In a harmonic type, $u_m,z_m$ each carry its shear factor and $(v_m,w_m)$ is a pure harmonic pair.

We need just the top and the next lower degrees of each differential equation. To see a useful restriction on the principal coefficients, write on the fixed plane with normal $T_0$ at its center
$$
 X=\widetilde X+\theta_X D,\qquad
 \theta_X=\frac{X\cdot T_0}{B\cdot T_0},
$$
and similarly for $Y$. The tilde fields are tangent to the plane, and the two $\theta$'s vanish at its center. The projected pair is orthonormal through first order, since $X,Y$ are orthogonal to $B$. Its sum of tensor squares on the plane is the identity plus coefficients vanishing through degree one. Thus after removing longitudinal derivatives, $X^2+Y^2$ has the ordinary Laplacian as its principal part through first order on each of the four inputs, with possible extra second-order terms on $u$ only when acting on $v,w$. Indeed one $D$ on $u,z$ is order zero, one on $v,w$ introduces first derivatives of $u$ only, and two cost at most one order. The principal part of the divergence pair in (49) likewise changes off center by the tilde fields and, for the second row, possible first derivatives of $u$. This discussion concerns principal coefficients. All terms of one lower differential order act on degree $m$ with their values at the center.

For $j=m+1$ carry the three types separately through the four solves in (51). The table entries are width upper bounds. In a complex column write $\lambda_+$ for the shear of that sign ($\lambda$ or $\bar\lambda$) and $V_+$ for its degree-six input.

| degree seven | each harmonic width | real width | extra information on the widest terms |
|---|---:|---:|---|
| $u_j$ | 1 | 1 | harmonic width one carries $\lambda_+ V_+$ |
| $z_j$ | 1 | 2 | real width two carries $E_m$ |
| $v_j$ | 2 | 2 | harmonic width two carries $\lambda_+ V_+$, real width two carries $kE_m$ |
| $w_j$ | 2 | 3 | same harmonic leading pair, real width three carries $kE_m$ |

Here a statement about width $b$ means the coefficient modulo width $b-1$. The details are as follows.

* For $u_j$, the principal Laplacian has no linear variation. The first derivatives of the degree-six inputs in (79) have complex width zero or real width at most one. On the harmonic pair the braces from $v_m,w_m$ give the contraction $\lambda_+ V_+$, and $u_m,z_m$ already have that factor. The Laplacian inverse adds one only to complex width. No $W_m$ enters the width-one real term since its polynomial was a pure $\xi^m$ and the first derivatives in (79) have constant coefficients here.
* In the $z_j$ solve the known $u_j$ and the variation of the principal first divergence cost at most width one, in either type. This principal variation acts only on $u_m,z_m$. The lower row can use $w_m$, whose width-one coefficient is a multiple of $kE_m$. Thus integrating in $\eta$ adds at most one real width, with no $W_m$ in width two.
* For $v_j$, use the equation for $\Delta(c v+A_1 u+c k z)$ in (51). The known $z_j$ enters $v_j$ at top order as $-k z_j$ and so has the required real factor. The other real sources have width at most one. In particular there is no principal second derivative of $w$, and the degree-six real part of $v$ has width zero. In a complex type the order-two variation on $v_m$ is a scalar times $\Delta v_m$ by the projected-frame property, so it vanishes. All remaining width-one complex sources come from $u_j$ of width one, or a linear coefficient times derivatives of $u_m,z_m$. Each carries $\lambda_+ V_+$. The lower first-order terms on degree six have complex width zero. Inverting the Laplacian gives the stated bounds. The new free harmonic input of $u_j$ contributes at most width one in $v_j$.
* In the $w_j$ solve, $\partial_\xi v_j$ has real width two only with factor $kE_m$. A linear coefficient times a first derivative of a degree-six input can have real width two only from $w_m$ in (D2), again with this factor. Integrating in $\eta$ adds at most one real width. In the complex types all terms other than $\partial_\xi v_j$ have width at most one. Consequently in width two the pair is proportional to $(1,\pm i)$ by $\partial_\xi v_j+\partial_\eta w_j$.

In (52) at degree seven the output degree is five. The width-two complex pair above is acted on, in its widest part, just as a pure pair by the principal row. To keep width two, both derivatives must avoid the two opposite factors in $\zeta_+^{j-2}\zeta_-^2$. The coefficient is therefore $-4c(j-2)(j-3)\lambda_+$, as in (59). This kills the widest term modulo (D1). Likewise the only width-three real contribution is from $w_j$. Both derivatives must avoid its three $\eta$ factors, so the multiplier is $2c(j-3)(j-4)k$ as in (58). This term too vanishes by (D1). The degree-six sources, with at most linear multipliers, have widths at most one complex and two real. Thus (52) has widths at most $(1,2)$.

For (53) at index six only $u_j$ enters at order seven. Its degree-six third-order coefficient variation acts on $u_m$ alone, and all second-order terms at degree six have constant coefficients. Thus the widths are at most $(1,1)$. Finally the gradient formula (A5) uses the derivatives of $u_j,v_j$ at degree seven and at most one linear coefficient on degree-six derivatives, so its widths are at most $(2,2)$. In particular no degree-seven $w_j$ occurs there. Accordingly (A3) can be taken proportional to
$$
 \begin{array}{ll}
 \partial_\zeta^2\partial_\eta^2 & \text{in degree four for (52) at six and (53) at index six},\\
 \partial_\zeta^2\partial_\eta^3 & \text{in degree five for (52) at seven},\\
 \partial_\zeta^3\partial_\eta^3 & \text{in degree six for }\chi\text{ and (A5)}.
 \end{array}
$$
All are normalized on the pure positive power. This proves the same two-degree (A1) as in [short §1](short.md#1-one-derivative-in-reserve), now with $S$ on $\mathcal Y_5$. The eliminated terms in (D1) have only been moved into those lower rows. The multipliers $a_0,a_1$ in (A4) have the same limits, since they use the pure columns at the core.

## 2. Descent through degree five

Use (O5) for $5\le j\le7$, (O6) for $j=5,6$ including the gain at six. The proofs in [orbit.md](orbit.md) use the following slightly lowered starts.

* (51)–(59) hold also at $j=5$. In (52) the two harmonic cubics and $\xi^3,\xi^2\eta$ are independent, since the Laplacian on the latter pair gives $6\xi,2\eta$. In (53) at index four the two remaining harmonic powers are distinct quadratics. The solves for (55) and (57) require no higher starting degree. For (O7) at five, the differentiated trace uses (O1) at five, (55), (57) at six, and the divergence and pressure rows. The reduction of $D W_5$ by tracing $u_6$ uses just (79) with three extra slots. The argument that its top coefficients tend to zero after (O1) is unchanged.
* In (O5) at $j=5$ the normalized lower array ends at four. In the transport of $\eta$ through three meridional derivatives, the possible fifth derivative of $W$ is multiplied by $K-qB=O(d)$, giving $O(d M_5/M_4)=o(1)$ on a violating sequence. All other normalized terms use at most four derivatives of $W$. This is the only change to the limiting argument. The three-slot strain calculation and the final crossing of $u_5$ still apply.
* The gain $M_5\le C a^2 M_6$ suffices for shear comparability by (O3). Also $M_5\le Cs^2 M_7$, $M_6\le Cs M_7$, so the fit is $O(s^2)$ through **four** derivatives and $O(s)$ through five. Four derivatives are sufficient for all uses of $O(s^2)$ here. The first frame comparisons use at most two, the top period estimate uses the first flow variation and frame values, and $\lambda$ and its first derivative use at most three fitted derivatives for covariance. The defect estimate uses at most $M_3$ through two derivatives. The critical selection uses only (45), and only the first-derivative part of (74) is needed for the cubic calculation.

## 3. Count

Take $B,p\in C^{12}$, $K,A\in C^{10}$, $\Psi\in C^{11}$, as supplied by $r=12$. Agreement on the core through degree eight uses at most $C^{11}$ fields and $C^{10}$ action. With [the weighted count in short §4](short.md#4-count-for-the-two-degree-proof), (53) at order seven costs at most six plus four more plane slots, (52) five plus five. The one further derivative in (S3) gives at most eleven, hence at most ten on $K,A$. Before reduction these same rows use at most $5+4+1=10$ and $4+5+1=10$ derivatives of the variations. The trace transports at six and the first row at seven use through eight slots, with the order-eight reduction of $Y E_7$ requiring only the divergence and the trace of $u$ as in short §4. Periods and flow comparisons are through seven. All of these counts fit.

For $\mathcal L_K\omega=O(s)$ we need the more precise coefficient count for the two-degree equation. Only principal and one-lower coefficients enter $\omega$. In (53) these have at most $6-3=3$ and $6-2=4$ weighted derivatives, respectively, plus at most one on the principal coefficient. In (52) the corresponding bounds are $5-2=3$, $5-1=4$. For the remaining rows they are no larger. Eliminating fixed longitudinal slots preserves these upper bounds. In a term of order $b$ reduced to order $b'$ by the first-order transports, the new coefficients use at most $1+b-b'$ derivatives by the leading and lower costs one and two. The order-$b$ coefficient already has cost at most $6-b$ (or $5-b$), with products taking the maximum. Thus the bound four remains valid, and the gradient's moving-frame correction uses at most two. It follows that $\omega$ is natural of order at most four. Its rigid Lie derivative and comparison with $K$ cost at most five derivatives of $K-R_*$. This gives the required $O(s)$.

Now [short §§2–3](short.md#2-crossing-the-gradient-rows) apply without change. This proves local rotation at $r=12$. No assertion is made about a sharp lower threshold.

## Exact checks of the algebra

From the repository root,

```bash
PYTHONPATH=.venv/lib/python3.12/site-packages SW_MEM_GB=2 SW_TIMEOUT=120 swarm/sw run X168 swarm/X168/checks/symbols.py > swarm/X168/checks/symbols.txt 2>&1
```

[The script](checks/symbols.py) checks the cubic independence, the annihilators, the two widest column factors from (52), the lifted pair and stream, the projected-frame metric variation and the cubic correction of (S5). Its [output](checks/symbols.txt) is exact internal evidence for those identities only.
