# One scalar curl, and how to discard the fifth shape on a closed axis

**X312 • CLAIM, exact arithmetic internally checked.** This is a second derivation of the [conic tests](conics.md) using the equations of [19](../../lean-pressure/statements/PressureRows.md#reconstruction-and-equations) directly. It also suggests a smaller mathematical target for the **physical** consumer. See [the return argument](jacobi.md) for the rest of that proof. These tests have a common P5 cost, detailed in [the map](math_cost_map.md).

**Conclusion for 30.** Retain P5 and the reviewed reduction to conics in [conics.md](conics.md#reduction-and-precise-replacement). For the moving full-speed conic it suffices to add **absence of a pole at $K=0$ in the fourth binormal coefficient in the first metric frame**. On a physical disk this follows just from the polar part of the next equation. At that order keep only the response to a single possible pole, using orders 1, 2 and 4. No fifth-strength, shear, pressure or wave coefficients enter the response. In particular there is no need to evaluate the regular fifth-order forcing. A closed half-speed conic already fails at P5. The [local alternative](conics.md) still works for both speeds if spatial closure is to be avoided.

## 1. Scalar reconstruction

Use the notation of [the conic frame](conics.md#a-frame-for-evaluating-the-shapes). Write $b=kw/\omega$, $C=2A-K$, where $w=Dk$, $K=k^2$, $n=a\omega$, $a=1,2$. Lowercase $b$ in this note is a metric entry. Write $M$ for the Gram matrix and $J$ for rotation by $\pi/2$. Thus
$$
 M=\begin{pmatrix} C & b\\ b&K\end{pmatrix},\qquad
 b^2=2AK-K^2-1,\qquad DK=2\omega b,\qquad Db=2\omega(A-K).
$$
All entries are trigonometric polynomials. Put $\varepsilon=n-\omega$, $\alpha=I-A\varepsilon$ with $I=I_2$. With $r=(u,v)$, $R=u\partial_v-v\partial_u$, $\mathcal L=D+nR$, the derivative on the normal columns of the frame has matrix $L=-\omega J+\alpha JM$. In particular
$$
       DM=\omega(JM-MJ),\qquad ML-(L+nJ)^\top M=-nMJ+2I J.
       \tag{1}
$$
This uses only $MJM=J$ and $MJ+JM=2A J$. At full speed $\mathcal L$ therefore transports the first metric as a tensor. This is the reason no denominators are needed in the scalar equation in that case.

Write the new homogeneous displacement as $(z,t)=(x,y,t)$ of degree $m\ge2$ in these columns and the tangent. The linear shape is $(r,0)$. Retain the source polynomials and the longitudinal and magnetic velocities $F_i,W_i$ of 19 expressed in this frame. All dot products below use $\operatorname{diag}(M,1)$. Write $W^{\rm low}_m$ for the terms of $W_m$ involving lower shapes, just the two angular corrections $j_{2i}q^i R V_{m-2i}$ for $i=1,2$ and $m-2i>0$.

**First three unknowns.** The Euler pairing, longitudinal pairing and determinant give $t,x,\delta=\operatorname{div}z$ in this order. More explicitly
$$
\begin{aligned}
 mt&=q[S_*\beta_*]_{m-2}-\sum_{i=1}^{m-1}(m-i)\langle W_i,V_{m-i}\rangle,\\
 2x&=(2D+nR)t+(W_m^{\rm low})_T-[S_*G_*]_m
          +\sum_{i=1}^{m-1}\langle W_i,F_{m-i}\rangle,\\
 \delta&=[S_*]_{m-1}-\sum_{i+j+h=m+1}\det(\partial_u V_i,\partial_v V_j,F_h).
\end{aligned}
$$
In the last sum $1\le i,j<m$, $h\ge0$, $F_0=(0,0,1)$. Only the lower density terms occur. One can omit $G_6$ when evaluating these tests. This is a truncation of the equations, with no change to the physical mean equation.

**Fourth unknown.** Use the scalar
$$
 s=\operatorname{curl}_{u,v}(M z)=K y_u+b(2x_u-\delta)-C x_v,
 \qquad h_*=2x_u-\delta .
$$
Here the curl of a covector is its exterior derivative coefficient in $du\wedge dv$. Its $v$ derivative is known without any primitive for $y$,
$$
 s_v=K(\delta_u-x_{uu})+b(h_*)_v-C x_{vv}.                  \tag{2}
$$
The remaining curl equation, before division by $m+1$, is
$$
 (\mathcal L+2\varepsilon b/K)s+\mathcal F_m=0,\tag{3}
$$
where
$$
\begin{aligned}
 \mathcal F_m={}&R[S_*\beta_*]_{m-1}-(m+1)[S_* J_*]_{m-1}
       +\langle dW_m^{\rm low}\wedge d V_1\rangle
       +\sum_{i=2}^{m-1}\langle dW_i\wedge d V_{m+1-i}\rangle\\
 &+2I\delta-2t_v-2\varepsilon\{(A-1/K)h_*-2A(b/K)x_v\}.
\end{aligned}
$$
The brackets mean the coefficient of $du\wedge dv$ after the metric contraction. For a derivation, retain in the degree-$m$ pairing covector the pieces involving the new shape. They are
$$
 M(\mathcal L z+Lz)+e_1t+(d z)^\top M(L+nJ)r-u\,dt .
$$
Subtract $d(z^\top M(L+nJ)r-ut)$ and use (1). This leaves $M(\mathcal L z-nJz)+2I Jz+2e_1t$. The possible next tangential shape was an exact differential to begin with. Commuting the transported covector through the disk curl gives $\mathcal Ls-\varepsilon\operatorname{curl}((MJ-JM)z)$ for the first term. In that last curl, insert $y_v=\delta-x_u$ and $K y_u=s-bh_*+C x_v$ to obtain (3).

For $d=m-1$ let $s_i$ be the coefficient of $u^{d-i}v^i$. Equation (2) fixes $s_i$ for $i>0$. In (3) the coefficient at index one fixes $s_0$ with pivot $-dn$. Use $m y=u y_u+v y_v$ to reconstruct the earlier shapes. At the final order even that reconstruction is unnecessary. With $s_0=0$ provisionally, call the left side of (3) $c$. The rows are
$$
 Q_m=\{dn c_0+(D+2\varepsilon b/K)c_1\}/(m+1),\qquad
 C_{mi}=c_i/(m+1)\quad(i\ge2).
$$
This gives the three projections of [conics.md](conics.md) without a last binormal primitive. [curl.py](curl.py) starts from the source equations and implements just these formulas. [compare.py](compare.py) matches every entry of the shapes through four, all six P5 rows and the three projected tests with the original calculation in $k,w$ **before any profile substitutions**. The first implementation in conic.py uses X87 machinery. This one shares no reconstruction code with it. Both are internal checks.

## 2. A moving full-speed conic has regular earlier shapes

Work with $a=1$, so $\varepsilon=0$. Let $\mathscr P=\mathbb R[K,b]/(b^2-2AK+K^2+1)$, with the profile parameters treated as constants. It is closed under $D$. A Laurent expression in $K$ with coefficients of degree at most one in $b$ is unique on any moving arc since $2AK-K^2-1$ has two distinct simple roots. Regular means in $\mathscr P$. At $K=0$ there are two complex points $b=\pm i$. Testing both permits a purely polynomial calculation over the reals. The source terms at all orders needed here are regular because the permitted oscillators are powers of $(K-A)-ib$.

If the preceding shapes are regular, equations (1)–(3) give regular $t,x,\delta,s$. The only division by $K$ is in recovering $y_u$. Since $y_v$ is regular, a pole in a shape of degree $j$ can only have the form
$$
             \Delta V_j=(0,f u^j,0),\qquad f=(U_0+b V_0)/K .
$$
A polar term may appear even though the three scalar equations for the shape have regular coefficients. The following test concerns **one further order**.

For both full-speed families the nine lower pivots and $Q_3[1,1]$ in [conics.md](conics.md#elimination-with-exceptional-values-kept) give
$$
 x_2=\left((A-K)I^2/2-1/4\right)(u^2-v^2)+b I^2uv,\quad
 y_2=b I^2(u^2-v^2)/2+\left((K-A)I^2-1/2\right)uv,\quad t_2=0.
$$
This holds on and off the lower wave branch, including $I=0$.

**Pole test.** For $j=3,4$ the negative powers of $K$ in $Q_{j+1}$ are exactly
$$
 \frac{j n^2}{j+2}\left[
 \frac{4I^2(bU_0-V_0)}{K^2}
 +\frac{\{2jAI^2-(j+2)\}bU_0+\{j+2-2(j-2)AI^2\}V_0}{K}
 \right].                                                       \tag{4}
$$
Consequently $Q_{j+1}=0$ forces $U_0=V_0=0$. For $I=0$ use the simple pole, otherwise use the double pole. First use $j=3$ in P5, then $j=4$ on a physical disk. At the last step one only needs the vanishing of the negative Laurent terms of that equation, hence no large regular table. For this application $U_0=0$ at both steps even before (4).

Here are precise instructions to verify (4). In the formulas for $t,x,\delta$ and (2)–(3) with $m=j+1$ set $V_1=(r,0)$, use the displayed $V_2$ and set $V_j=\Delta V_j$, with all intervening shapes, transform corrections and scalar sources set to zero. Retain the frame coefficients, $I$ in (3) and $F_0$. These substitutions preserve the entire polar part. In the first two pairings the perturbed factor can occur only next to degree one. In the determinant the indices total $j+2$, so a degree $j$ factor can meet only degrees one and two or the constant tangent. In the curl sum the same total requires degree two. Two degree $j$ factors cannot occur since $2j>j+2$. A transform correction coupled to the variation has degree at least $j+2$. All omitted terms are regular and all operations on the output through $Q_{j+1}$ preserve regularity. Reduce using $b^2=2AK-K^2-1$ and $K K^{-1}=1$. [regular.py, pole_test](regular.py#L32) verifies both multivariate identities, including all higher negative powers vanishing. In particular this is a universal linear response, even if the free fifth-order data are never introduced.

## 3. What remain as arithmetic inputs

[regular.py](regular.py) and [the transcript](regular.txt) specify the ten and six solves in order. Relative to the older $k,w$ coefficient $[j,l]$, use $[K^{(j-l)/2} b^l]$, multiplying the earlier coefficient by $\omega^l$. Only units in $A,\omega$ and nonzero rational numbers are inverted.

* At full speed, discard the pole in $y_3$ after the first ten pivots, retaining its $b/K$ coefficient $F_*$ as a necessary equation. At $I=0$ this coefficient is $(A-1/A)\omega^2/3+1/2>0$. Evaluate the degree-four rows on that regular shape, use the same six pivots, retain $D_*=[K^0b^0]C_{42}$ and the $b/K$ coefficient $J_*$ of $y_4$. These three polynomials have 12, 40 and 28 terms before the two choices of wave. These $J_*,F_*,D_*$ are scalar constraints, unrelated to the earlier source notation. The [return proof](jacobi.md) stops here. The alternative local test sets this last pole to zero before evaluating $L$. The regular projection has 82 terms. There is no $H$ left because its obstruction is exactly the pole already tested.
* At half speed, the extra coefficients in (3) matter. The same 15 ordinary pivots with the final $U$ elimination give a regular third shape, then a single possible $b/K$ term in $y_4$. The top test $C_{52}[4]-(5A^2+1)C_{52}[8]$ has just six terms in the original physical constants after substitution. For the closed-axis proof instead use the reviewed P5 classification and the return test.

### Reproduction

From the repository root, one process at a time

~~~sh
for f in curl compare regular jacobi
do
    SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u "swarm/X312/$f.py" || exit 3
done
~~~

Outputs [curl](curl.txt) • [comparison](compare.txt) • [regularity](regular.txt) • [return](jacobi.txt). The proof of (4) uses only the first test of [regular.py](regular.py) and the formulas above. The return script calls the first four levels for the full speed. It does not evaluate the regular fifth-order source.

