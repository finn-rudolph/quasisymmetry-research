# An independent certificate for O1.6 and a way around G2

Use the field numbers and default base points of M275 §13. Work over the reals with $B(0)\ne0$ in Euclidean coordinates centred on the point. Write $h_Y=DY+DY^T$. The space $T_d$ consists of vector polynomials of degree at most $d$ satisfying $\operatorname{div}Y=0$, $h_Y B=0$ through degree $d-1$. There is **no** bracket equation in this check. All sample ranks are rational ranks, unchanged over $\mathbb R$ or $\mathbb C$.

## Independent equations

Set $V=B\times e_3$, $W=B\times V$, after choosing $e_3$ so $V(0)\ne0$. At the point $V,W$ are orthogonal with $|W|^2=|B|^2|V|^2$. The constraints on strain are precisely
$$
h=f(WW^T-|B|^2 VV^T)+g(VW^T+WV^T)\pmod{\text{degree }\ge d},
$$
for arbitrary scalar jets through degree $d-1$. The inverse is regular since the Gram determinant is a unit. Apply
$$
(\operatorname{inc} h)_{ab}=\epsilon_{aiJ}\epsilon_{bkL}\partial_i\partial_k h_{JL}
$$
through degree $d-3$. This is an exact elimination of $Y$. Indeed zero double curl is equivalent, by dualizing both antisymmetric pairs, to the integrability equations for
$$\partial_j\partial_k Y_i=(\partial_j h_{ik}+\partial_k h_{ij}-\partial_i h_{jk})/2.$$
Integrate once using closedness in the derivative indices, again using symmetry in $j,k$. Radial integration gives polynomials of degree at most $d$. Now $h_Y-h$ is constant, removed by a linear field. The residual ambiguity is exactly the six Killing fields, by the same Hessian formula. This also supplies the simply connected smooth version used in O1.3, by exactness of closed one-forms.

[The script](strain.py) builds just the six symmetric double-curl components. It never differentiates a series needing terms beyond the retained degree. It expands the fields directly in Cartesian monomials with no lane imports or symbolic differentiation. In 4, 5, 7, 8 the cylindrical denominator is cleared, in 5 the positive root with value 2 is recovered by homogeneous recursion, in 6 one uses the imaginary and real parts of $\log(1+X+iY)$ and multiplies $B$ by the radius. Unit multiples leave $T_d$ unchanged. In 10 use the actual polynomial including $-y^2$. [Exact output](strain.txt) from `swarm/sw run M275 -u swarm/M275/review/strain.py` gives the following dimensions after adding six.

| $d$ | strain matrix | 1–5 each | 6 | 7 | 8 | 9 | 10 |
|---|---|---:|---:|---:|---:|---:|---:|
| 8 | $336\times240$ | 23 | 24 | 34 | 30 | 32 | 30 |
| 9 | $504\times330$ | 24 | 25 | 36 | 32 | 34 | 32 |

The second row agrees with every full $T_9$ count of the lane. The first is additional.

## A uniform lower bound that makes one rank useful

**Referee result for checking.** For $d\ge4$, $\dim T_d\ge d+15$. In addition to Killing fields at least $d+9$ independent elements vanish through degree $d-2$. Equality implies $\rho_d=6$ and persists on an open neighbourhood for $C^{d-1}$ backgrounds. On a connected analytic domain equality somewhere implies that all smooth Q solutions on any connected open subdomain are Killing.

**Proof.** Rotate and scale to $B=e_3+B_1+\cdots$, $B_1$ linear. In degree $n$ the homogeneous kernel of the frozen system consists of
$$Y=(-z f_x+\chi_y,-z f_y-\chi_x,f)$$
where $f=f(x,y)$ is homogeneous harmonic of degree $n$ and $\chi=\chi(x,y)$ is arbitrary homogeneous of degree $n+1$. Indeed the third component is independent of $z$, the mixed components integrate in $z$, and the divergence separately forces harmonicity and an area-preserving horizontal integration constant. For $n\ge1$ this gives $n+4$ dimensions. All $d+4$ top-degree fields work.

Now take $n=d-1$, giving $d+3$ more candidates. To lift $Y$ with a degree $d$ correction $Z$, one needs $h_Z e_3=r=-h_Y B_1$ and zero divergence. We have $r_3=0$. Choose $Z_3=g(x,y)$ and
$$ Z_\perp=\int_0^z r_\perp(x,y,t)\,dt-z\nabla_{xy}g . $$
This works when $\operatorname{div}_{xy} r_\perp=\Delta_{xy}g$. The coefficient of $z^2$ in $r_\perp$ is twice the planar Hessian of $f$ times the constant horizontal vector $\partial_z(B_1)_\perp$. Its divergence vanishes by harmonicity. Higher powers vanish. Setting the coefficient of $z$ in the divergence to zero costs at most $d-2$ conditions, the dimension of binary forms of degree $d-3$. The constant coefficient can always be matched since the planar Laplacian maps degree $d$ onto degree $d-2$ by the same harmonic dimension count. Thus at least five independent fields lift. These and the top fields are independent of Killing fields. This proves the bound and the low-jet assertion.

Equality witnesses a **maximal possible rank** by one nonzero minor of the full Cartesian matrix. It persists under small changes of the background jet. For an analytic field that minor is analytic, so nonzero on a dense open set. Then $h_Y=0$ there by the low-jet assertion and everywhere by continuity. The Hessian formula finishes the proof. Only the coefficient field needs analyticity in this step. No claim about semicontinuity of a difference of ranks is involved.

Consequently fields 1–5 have $\rho_8=6$ at the tested points and on a dense open set of each corresponding connected analytic domain with nonzero field (positive root in 5). This also gives a nonempty Zariski open sufficient condition on unrestricted real 7-jets, on solenoidal 7-jets, and on gradients of harmonic 8-jets, using the indicated witnesses on these linear spaces. It gives no density claim in the constrained space of QS fillings. In 6 there is one more independent low jet since $u=-J$ has $h_u(e_r,e_z)=A/r^2$. The upper bound from the full rank and this extra lower bound likewise give $\rho_8=7$ on a dense open set on that branch. These are first-jet assertions. Even in 6 there is no classification here of all germs with the extra strain direction.
