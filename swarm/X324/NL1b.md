# NL1b · Three projections of 19 from the fourth shape

**For P19π, T1, T2 and T3.** Use the [statement and consumers](NL1a.md) with
the [three fixed right sides](ConicFifthValues.lean). This proves the
[10d83f5 statement with P5](../M329/x325/lean-pressure/QS/Statements/ConicFifthSlots.lean)
by route (b). The generic identification in §§1–6 already holds before P5.
Section 7 gives the specialized calculation using P5.
The crucial simplification is to linearize the three pivots directly in the
orthonormal frame. Then the only degree-five unknown eliminated by a derivative
of a pivot equation is the free coefficient itself.

* [FifthLinear.lean](FifthLinear.lean) and [FifthFree.lean](FifthFree.lean) give
  actual Lean proofs on the frozen objects, including the general-degree case.
  [FifthSpace.lean](FifthSpace.lean) proves the polynomial calculus and uniqueness.
  [FifthColumns.lean](FifthColumns.lean) gives each scalar equation, including the
  conic clock. [FifthResponse.lean](FifthResponse.lean) constructs the three
  expansions directly from the four lower residual arrays.
* [FifthTransfer.lean](FifthTransfer.lean) proves `LowerCheck → ConicFifthSlots`,
  P6 ⇒ P5 ∧ Π and the exclusion of a conic arc from 19π, 23F/H, P5 and Π.
  It uses [the actual D3/D4](../M329/x325/lean-pressure/QS/Defs/PressureFifthSlots.lean)
  and X325's supplied statements. [FifthTables.lean](FifthTables.lean)
  supplies `Lower.force_rep`. Thus `of_tables` reduces 19π to **seven
  lower tables** and the three projected equalities.
* [FifthCombined](FifthCombined.lean) and [FifthAssembly](FifthAssembly.lean)
  also discharge the arithmetic. `of_products` now requires unscaled signed
  products for the selected lower entries. [FifthPhases](FifthPhases.lean)
  covers the actual transported inputs, including both quartics.
* **Shortest remaining interface.** [FifthBase](FifthBase.lean) gives
  `of_base : BaseCheck → ConicFifthSlots`. The 17 fields are the 12
  displacement parts of shape four and the five scalar parts in §8.
  The velocity, derivative, support and projection steps are kernel checked.
* [weights.txt](weights.txt) is the entire adjoint on Lean's four residuals.
  [factors_L.txt](factors_L.txt) and [factors_B.txt](factors_B.txt) identify every
  factor of the two M279 evaluator files, including all names of shared literals.
* The recommended proof computes the **unpivoted** contraction once per speed,
  using the same lower shapes as T2/T3. It keeps both poles. The M279 regular
  L contraction by itself would require a separate fourth-pole argument even
  to state its relation to the required value. In particular P5 supplies no
  hypothesis that H vanishes. See §§6–7 for the exact cut.
* Evidence here is **exact, internally checked** for the finite computations and
  scratch Lean lemmas. The written proof is a **CLAIM** for review. The calculation
  linking arbitrary lower data to the three listed right sides is checked by
  programs. The complete Lean theorem `ConicFifthSlots` is still P19π's task.

## 1. Coordinates and normalization

Fix the nonempty preconnected open subarc and data of [NL1a §2](NL1a.md#2-d4-and-19π).
Use $K=k^2$, $b=kDk/ω=-η$, $ξ=K-A$, $I=I_2$, $n=aω$, $ε=n-ω$,
$α=I-Aε$, $σ=b/K$, $τ=α-ω/K$ and $D=d/dl$. Then
$$
 b^2=2AK-K^2-1, \quad Dk=ω b/k, \quad DK=2ω b, \quad Db=2ω(A-K).
$$
Hence $p_D=-ε b/K$, $Y_c=-ε(A-1/K)$. There is no division by $b$.
For the alternate disk variable $w=Dk$, $k w=ω b$. In 23's chart
$z=-Dk/ω=-b/k$ and $k z=η$. Do all reductions before reading a slot.

The frame maps below apply separately to a shape, either disk derivative,
the whole Frenet velocity $F=X_l$, the rotated velocity $W$, and their increments.
Write $(N,L,t)$ for any vector in Lean. In the first two coordinates put
$$
 P=\begin{pmatrix}1/k&0\\ b/k&k\end{pmatrix},\qquad
 M=P^t P=\begin{pmatrix}2A-K&b\\ b&K\end{pmatrix}.
$$

| Coordinates of the same vector | First two coordinates | Pairing matrix |
|---|---|---|
| Lean, orthonormal | $N,L$ | identity |
| X313 REVIEW, $N_f/k,kL_f$ | $kN,L/k$ | $\mathrm{diag}(1/K,K)$ |
| X313 and X312, first disk columns | $x=kN,\ y=(L-bN)/k$ | $M$ |
| Dual to the first disk columns | $P^t(N,L)^t=((N+bL)/k,kL)^t$ | pair against $x,y$ by the ordinary dot product |

Append the same tangent coordinate to each. In particular
$N=x/k$, $L=b x/k+k y$. The first two columns of the leading displacement give
$V_1=(u/k,k(σu+v),0)$ in Lean and $(u,v,0)$ in the first-column frame.
Both changes of basis have determinant one. Dot products, the three-vector
determinant, disk covectors $P_u,P_v$, all four residuals and every row are
therefore unchanged, with the indicated metrics. The matrices are independent
of $u,v$, so $\partial_u,\partial_v,R=u\partial_v-v\partial_u$ and homogeneous
projection commute with the changes. The coefficient derivative $D$ also
differentiates the matrix. Use the complete $X_l$ before changing coordinates.

For example, writing $z=(x,y)^t$, $\mathcal J(x,y)^t=(-y,x)^t$, the positive-degree
parts of $F$ in first-column coordinates have normal pair
$$
 Dz+(-ω\mathcal J+α\mathcal J M)z+M^{-1}e_1t
$$
and tangent $Dt-x$. This follows by left multiplying
$D(Pz)+τ\mathcal J Pz+k e_1 t$ by $P^{-1}$ and using
$D(b/k)=-ωk+ω/k^3$. For the diagonal REVIEW frame the normal pair is
$(D(kN)-(Dk/k)(kN)+Kt-τK(L/k),\ D(L/k)+(Dk/k)(L/k)+τ(kN)/K)$.
In each frame $W=F+\mathrm{speed}\,R V$. The constant velocity is $e_T$.

Scalar source names are unchanged. Use $S=$ `density`, $β=$ `radial`,
$G_*= $ `longitudinal`, $J_*=$ `angular`, $q=u^2+v^2$. The
[PressureSources](../../lean-pressure/QS/Defs/PressureSources.lean) means and
angular inverse act in the same disk variables. Along the subarc the lower
transported pair is $(U+iV)(ξ-ib)$ at $(2,2)$ or $(3,1)$, respectively. All
quartics have the form $(a_m^*+i b_m^*)(ξ-ib)^{am/2}$ at $(4,m)$ for $m=2,4$,
from `spin_of_pair`, `Spin.double`, `double_nonzero`, `Spin.phases` and
`Orbit.nonzero` in [23](../../lean-pressure/QS/Proofs/QuarticRigidityPhases.lean).
The exponents come from $mn/(2ω)$, including negative $ω$. The proof uses
$B_{03}=0$ from compatibility. It works without the other selection restrictions
on these formal constants. Strength names b,c,e,g in the programs denote
degrees 2,3,4,5 and the following two digits are the $u,v$ exponents.
[Wave.quartics](FifthPhases.lean) gives real polynomial pairs for the two
quartic modes at either speed. Its `Wave.lower` reads D2 into the same
format. `Wave.shear` proves that compatibility gives either $U=V=0$ or
$j_2=j_4=0$, so $j_2V=0$ is legitimate even at a turning point.

## 2. Three pivots and the pre-free curl

Write $[P]_m$ for the homogeneous disk part of degree $m$. Let
$X=\mathrm{shape}\ d\ 4$. Our inputs, **all on this same X**, are
$$
 E=[\mathrm{euler}\ d\ X]_5,\quad G=[\mathrm{longResidual}\ d\ X]_5,\quad
 J=[\mathrm{jacResidual}\ d\ X]_4,\quad C=\mathrm{terminal}\ d\ X\ 5.
$$
Here $C$ includes the factor $1/6$. X313's four inputs $(T,X,d,f)$ are
$(-E,G,-J,6C)$. The reuse of $X,d$ in this last tuple follows X313 only.
For a homogeneous $Z$ of degree $m$, $Z_i$ means the $u^{m-i}v^i$ coefficient,
zero outside $0\le i\le m$.

**Lemma 1 (beforeFree).** The difference $\mathrm{beforeFree}\ d\ 5\ X-X$
is homogeneous of degree five with components $(N,L,t)$ given by
$$
\begin{aligned}
 t&=-E/5, & N&=(G+2Dt+nRt)/(2k),\\
 L_0&=0, &
 L_i&=-kJ_{i-1}/i-K(6-i)N_{i-1}/i+bN_i\quad(1\le i\le5).
\end{aligned}
$$
This is [`before_linear` and `pre_linear`](FifthLinear.lean) at $m=5$.
For the proof use actual cumulative polynomials. The first update subtracts
$E/5$. Both velocities start at $e_T$. Hence the only change in the degree-five
longitudinal product after this update is the sum of their tangent increments,
$2Dt+nRt$. The speed error has order two. Next the normal increment changes
the degree-four Jacobian by
$k\partial_u N-kσ\partial_v N$. Indeed the first disk derivatives of the
increments have order four, so take the other factors at degree zero.
The two constant disk columns are $(1/k,kσ,0)$ and $(0,k,0)$, and the third
column is $e_T$. A tangent increment gives zero in this determinant. Finally
the definition gives
$$
 L=-k\,\mathrm{integralV}(J+k\partial_uN-kσ\partial_vN).
$$
For $i>0$ the primitive divides by $i$, and $Kσ=b$. This proves the formulas.
In particular $L_0=0$ refers to the **orthonormal** update. In the
first-column frame $y_0=-bN_0/k$ need not vanish.

The formal comparison uses `Close`, `HighOrder`, `LowDeg`, and the existing
`DiskRows.dot_long`. Products above the target degree go into `HighOrder`.
The explicit tangent and normal estimates are `tangent_long` and `normal_jac`.
For $P$ of degree at most $m-1$ and $P'-P$ of order $m$, `D_step` obtains
$DP'-DP=D(P'-P)$ from `D_add_of_disjoint`. This avoids using an unrestricted
additivity law for `deriv` on arbitrary functions. The order and degree
premises follow from `DiskRows.shape_bounds` and `shape_NT`.

**Lemma 2 (velocity and terminal).** Put
$$
 G_N=(D+nR)N+k t-τL,\qquad G_L=(D+nR)L+τN.
$$
These are the degree-five increments of the first two components of $W$
(`vel_shift`). Define $A_u,A_v,B_u,B_v$ as the $u,v$ coefficients of
$W_1^N,W_1^L$ respectively. From the leading shape,
$$
\begin{aligned}
 A_u&=D(1/k)-τkσ=-α b/k, & A_v&=-τ k-n/k=-αk-ε/k,\\
 B_u&=D(kσ)+τ/k+nk=α/k+εk, & B_v&=Dk-nkσ=-ε b/k.
\end{aligned}
$$
Also $W_1^T=-u$. Let $c=6\,\mathrm{terminal}\ d\ (\mathrm{beforeFree}\ d\ 5\ X)\ 5$
be the **undivided pre-free** curl. Then
$$
 c=6C+k\partial_uG_L-kσ\partial_vG_L-k^{-1}\partial_vG_N
 +A_u\partial_v N-A_v\partial_u N+B_u\partial_v L-B_v\partial_u L-\partial_v t.
$$
Use `DiskRows.curl_eq`, an exact cancellation of mixed disk derivatives.
For $\operatorname{skew}(P,Q)=P_u Q_v-P_v Q_u$, the change in each component
at degree four is exactly
$\operatorname{skew}(\delta W_5,V_1)+\operatorname{skew}(W_1,\delta V_5)$.
Two new factors have order at least eight, and any old factor of degree
above one contributes order at least five. Sources are identical on both
sides. This gives `skew_change`, `curl_change`, `pre_curl` and `pre_column`.
The last states
$\mathrm{column}(\mathrm{pre})_i=\mathrm{column}(X)_i+[\mathrm{corr}]_i/(m+1)$
for every $i<m$. It correctly differentiates before extracting the disk degree.

To translate the auxiliary scalar of [X313's derivation](../X313/evaluation.md),
$x=kN$, $y=(L-bN)/k$, $x_u+y_v=-J$, and
$$
 s=kL_u-kσL_v-N_v/k=K y_u+b(2x_u+J)-(2A-K)x_v.
$$
Its arbitrary zeroth coefficient changes by $5k$ times the orthonormal free
coefficient. The orthonormal derivation can avoid introducing $s$ altogether.

## 3. Free solve and the actual rows

**Lemma 3 (free, advance, shape).** Set $Y=\mathrm{beforeFree}\ d\ 5\ X$.
Using `DiskRows.trial`, replace $Y.L$ by $Y.L+h u^5$. For the undivided columns
the changes are
$$
 \Delta c_0=5\{kDh+(2nkσ-Dk)h\},\qquad
 \Delta c_1=-20nk h,\qquad \Delta c_i=0\quad(i\ge2).
$$
This is [19's column_trial](../../lean-pressure/QS/Proofs/DiskRowsPivot.lean)
and its prerequisites. In particular
$h=\mathrm{free}\ d\ 5\ Y=c_1/(20nk)$. The trial is exactly
$\mathrm{advance}\ d\ 5\ X=\mathrm{shape}\ d\ 5$ by `shape_eq`. Differentiate
$c_1=20nk h$ on the open set using `chosen_pivot`, `smooth_free` and regularity.
The formula for $Q$ after this substitution is
$$
 \boxed{6Q\ d\ 5=4nc_0+D c_1-2p_D c_1,\qquad
        6C\ d\ 5\ i=c_i\quad(2\le i<5).}
$$
Indeed $4n\Delta c_0=D c_1-2p_Dc_1$. For an arbitrary smooth trial the
functional $4nc_0+(D-2p_D)c_1$ annihilates the corresponding change.
[FifthFree.lean](FifthFree.lean) proves this solved form for general $m$ with
$4,6$ replaced by $m-1,m+1$. The hypothesis of `post_Q` is only
`RegularOn`. No row equation and no compatibility premise have been used.
For slots on the conic use $-2p_D=2εb/K$.

## 4. Honest polynomial pairs all the way to D3

A representation of grade $γ$ at disk degree $m$ means that at each index $i$
the coefficient equals
$$
   k^s (P(K)+bQ(K)),\qquad s=γ-4m+2i,\qquad P,Q\in\mathbb R[K].
$$
Equivalently substitute $u=k^4\hat u,v=k^2\hat v$ and extract $k^γ$.
Use this substitution for grading only. $D$ acts with **original** disk
coordinates fixed. In [FifthSpace.lean](FifthSpace.lean) this is `Rep d S ω s f F`
for $F=(P,Q)$. Zero accepts every grade. One can decrease a grade by two by
multiplying the pair by $K$. Grades below are inclusive and include the parity
assertion. Conversions never require interpreting a negative integer as an
index in a natural-number table.

Products add grades by $b^2=2AK-K^2-1$. At equal grade add pairs.
The operations $\partial_u,\partial_v,\mathrm{integralV},R,D$ allow grade
changes $-4,-2,+2,-2,-2$, respectively. For instance at the output grade of
$R$ the normalized combination is
$K^2(i+1)F_{i+1}-(m+1-i)F_{i-1}$, with absent entries zero.
For an axial coefficient with shift $s$, set $r=2AK-K^2-1$ and
$\theta_s P=ω(sP+2KP')$. Its derivative has shift $s-2$ and pair
$$
 (r\theta_s Q+2ωK(A-K)Q,\ \theta_s P).
$$
Use `Rep.deriv` on an open set. Differentiating a representation on the
arc works by equality in a neighborhood. Neither the modes nor the free
solve need special extensions outside it.

**Lemma 4 (grades).** The following bounds suffice.

| Object | Disk degrees | Grades |
|---|---|---|
| $V_j=[X]_j$ | 1 through 4 | $(3,3,4)$ |
| $F_j=[X_l(d,X)]_j$, $W_j=[W(d,X)]_j$ | positive | $(1,1,2)$ |
| $E,G,J,C$ | 5,5,4,4 | $4,2,0,-2$ |
| $t,N,L$ | 5 | $4,1,1$ |
| $G_N,G_L$ | 5 | $-1,-1$ |
| $c$ | 4 | $-4$ |
| $Q\ d\ 5$ | scalar | $-20$ |

The first line is a **finite lower-table obligation**. At degree one it follows
from the leading matrix. For degrees 2–4 use the actual table entries, checking
each monomial $k^p b^e u^{j-i}v^i$ by $p+4j-2i\ge γ$ with even difference.
[valuation.py](valuation.py) and [its log](valuation.txt) check every entry for
both speeds with generic constants. For the other lines the argument is structural.

* $τ$ and $σ$ have grade $-2$, $k$ has grade $1$, the speed has grade zero.
  Use $X_l,W$ and the derivative rules above. $F_0=W_0=e_T$ has grade zero
  in the tangent. Every raw source monomial of disk degree $m$ has grade
  at least $2m$ because the coefficients are polynomials in $K,b$.
* In $E$ the velocity pairs with the disk Euler derivative of $V$.
  The smallest grade is $1+3=4$ and no degree-five $V$ occurs. In $G$ it is
  $1+1=2$ or $2+0=2$ at $W_5^T$. In $J$ each determinant has two disk
  derivatives costing six. Two normals and the constant tangent give
  $3+3+0-6=0$. Each other combination has at least this grade. Similarly
  each curl product has grade at least $1+3-6=-2$. The scalar sources in
  §6 satisfy stronger bounds.
* Lemma 1 gives $t$ of grade four and $N$ of grade $\min(2,4-2)-1=1$.
  In $L$ the term $k\partial_uN$ has grade $-2$, as does
  $kσ\partial_vN$. Multiply the primitive by $k$ to reach grade one.
  Lemma 2 gives the two velocities of grade $-1$ and their curl of grade
  $-4$. In particular $c_i$ has shift $-20+2i$. Both $Dc_1$ and
  $p_Dc_1$ have shift $-20$. Lemma 3 proves the last line.

Thus $K^{10}Q_5$ is a polynomial pair. If $(P_i,Q_i)$ is the normalized
pair for $c_i$, the D3 pair for $C_{5i}$ is
$(K^iP_i/6,-K^iQ_i/6)$. Negate the odd part also for the actual $Q_5$.
This is `Rep.lower` repeated $i$ times and `Rep.expand`. It establishes
all three **existence** conclusions. No tail cancellation or prior row
vanishing is required. `moves`, `unique` and `zero_pair` verify the only
identification facts used by the consumers.

## 5. The adjoint as literal coefficient identities

Read a slot of a homogeneous component as $[i,p,e]$ for $v^i k^p b^e$
**in this paragraph**, with the complementary $u$ power understood.
The normalized pair lookup uses $j=(p-s)/2$ for the shift $s$ in §4.
A parity mismatch gives zero. `Pair.read` returns zero for $j<0$.
For any integer $p$, including odd and negative values, the local rules are
$$
\begin{aligned}
 (bZ)_{p,0}&=-Z_{p,1}+2A Z_{p-2,1}-Z_{p-4,1}, &
 (bZ)_{p,1}&=Z_{p,0},\\
 (DZ)_{p,0}&=ω\left(-(p+2)Z_{p+2,1}+2(p+1)A Z_{p,1}-pZ_{p-2,1}\right),&
 (DZ)_{p,1}&=ω(p+2)Z_{p+2,0}.
\end{aligned}
$$
A factor $k^r$ reads at $p-r$. These identities follow from `read_rel`,
`read_dc_p`, `read_dc_q`, including at the first two indices. Disk rotation
takes $(i+1)Z_{i+1}-(m+1-i)Z_{i-1}$ in original coefficients. A $u$ derivative
from degree five takes $(5-i)Z_i$ and a $v$ derivative $(i+1)Z_{i+1}$.

Now return to **$K$ indices** $[i,j,e]$ so $p=2j$ for the four scalar inputs.
The seeds are the following linear forms, already divided by the required factors.
Here $Q[j,e]$ means the actual $Q_5$, while $c$ is undivided and pre-free.
$$
\begin{aligned}
 H &= Q[-2,0],\\
 L &= Q[0,0]+\tfrac16\left(-2ω c[2,0,0]+\tfrac43 Aω c[2,1,0]
          -4Aω c[3,0,1]+\tfrac83(3A^2+1)ω c[2,2,0]\right),\\
 B &= \tfrac16\left(c[2,2,0]-(5A^2+1)c[2,4,0]\right).
\end{aligned}
$$
Propagate a weight on an output coefficient to each term of its defining
right side, in order $Q,c,G_N,G_L,L,N,t$. At an edge $z k^r b^e Dg$ with
constant $z$, undo the multiplication **first**, then the derivative. This
is a transpose of coefficient extraction. In particular it never differentiates
the weight. Combine repeated indices after every step. This prescription and
Lemmas 1–3 define the entire list uniquely. In [adjoint.py](adjoint.py),
`edges` gives the component equations and `pull` performs this elimination.
Its internal letters `u,v` mean $G_N,G_L$.

| Test | E | G | J | C | Slots | Polynomial terms in weights | Common denominator |
|---|---:|---:|---:|---:|---:|---:|---:|
| H | 18 | 12 | 8 | 4 | 42 | 60 | 15 |
| L | 31 | 22 | 19 | 7 | 79 | 141 | 45 |
| B | 33 | 22 | 17 | 2 | 74 | 128 | 30 |

[All entries](weights.txt) multiply **the actual $E,G,J,C$ slots**. For example
the $C$ part of H is
$4ωC[0,-2,0]+4ωC[1,-3,1]-6AωC[1,-2,1]+2ωC[1,-1,1]$.
To act on X313 inputs, change the signs on E and J and divide the C weights
by six. [The comparison](adjoint.txt) agrees on every key and every coefficient
with X313, including missing keys. The pullback to $L_0$ is identically zero
before setting it to zero. There is no $G[i,0,0]$ weight.

The [Lean generator](emit_stencil.py) writes the **entire** transposition
as ring equalities of ordinary polynomial coefficients. See
[H](FifthStencilH.lean), [L](FifthStencilL.lean) and [B](FifthStencilB.lean).
The right sides use `read` with the nonnegative grade-relative $K$ index
$j-s/2$ in place of the absolute $j$ of [weights.txt](weights.txt). The
proof reduces one layer at a time by the signed lookup formulas of §4.
No actual lower table values are present. The kernel checks the result for
arbitrary real $A,ω,I$ and arbitrary pair arrays. The [transfer](FifthTransfer.lean)
identifies each initial expression with its D3 test, including the division
by six and the change of sign for the odd part.

## 6. The actual lower products and the finite equality

Write $V_j=[X]_j$ and $F_j,W_j$ as in §4. In these formulas take the ordinary
orthonormal dot product. Set $V_j=0$ outside degrees 1 through 4. In particular
$W_5=j_2 q R V_3+j_4 q^2 R V_1$ is known. Let
$[W,V]_{uv}=\langle W_u,V_v\rangle-\langle W_v,V_u\rangle$.

**Lemma 5 (residual formulas).** In the notation of §2,
$$
\begin{aligned}
 -E&=q[Sβ]_3-\sum_{i=1}^4(5-i)\langle W_i,V_{5-i}\rangle,\\
 G&=W_5^T-[SG_*]_5+\sum_{i=1}^4\langle W_i,F_{5-i}\rangle,\\
 -J&=[S]_4-\sum_{\substack{1\le i,j\le4\\i+j\le6}}
       \det(\partial_u V_i,\partial_v V_j,F_{6-i-j}),\\
 6C&=R[Sβ]_4-6[SJ_*]_4+\sum_{i=2}^5[W_i,V_{6-i}]_{uv}.
\end{aligned}
$$
In $uP_u+vP_v$ the angular terms cancel and Euler's homogeneous identity
gives the multiplicity $5-i$. In the second line $F_5=0$ and $F_0=e_T$.
The determinant loses two disk degrees, hence the indicated sum six. For the
last line use `curl_eq`. The two angular products contribute
$-(2+u\partial_u+v\partial_v)[SJ_*]_4=-6[SJ_*]_4$. The radial contribution
is $R[Sβ]_4$. These derivations work before substituting the wave.

**Finite calculation.** [raw_contract.py](raw_contract.py) starts from
`leading` and applies `advance` only at 2,3,4. It obtains the products in the
four lines above by [`factors(...,metric=False,pruned=False)`](factors.py).
For each factor split by disk index $i$, **signed k exponent** $p$, and
$b$ bit $e$. Keep its full coefficient in the profile ring. In each product
add the three indices separately. The total $p$ is even. For $e=2,3$ reduce
one $b^2$, keeping the three terms with shifts $0,1,2$ in $K$ and multipliers
$-1,2A,-1$. Now restrict to keys of the transformed weights from §5.
An excluded product cannot contribute. In particular a candidate product must
be tested **after** the three possible shifts have been taken into account.
No support is decided by random sampling or by a pivot branch.

For each selected key, sum products including their signs, then take the
weighted sum. Compare with the **literal** polynomial lists from
[ConicFifthValues.lean](ConicFifthValues.lean), divided by their scales.
The calculation works in the ring over $\mathbb Q$ with indeterminates
listed in [the source](brief/lean_rows.py) and relations
$b^2-2Ak^2+k^4+1,\ k\,ki-1,\ A\,Ai-1,\ ω\,omi-1$. The indicated leading
monomials are pairwise coprime. Reduce in this order, with $b^2$ first.
All relations evaluate to zero on the arc. Arclength differentiation preserves
their ideal. After splitting the lower entries, the remaining unit pairs
are $A,Ai$ and $ω,omi$ only.

| Exact raw calculation | Both full tests together | Half test |
|---|---:|---:|
| Product keys before weight selection | 422 | 426 |
| Terms after the $b^2$ rule, before selection | 20,835 | 26,906 |
| Distinct weight keys | 106 | 74 |
| Keys hit by products | 101 | 45 |
| Selected summands | 6,519 | 3,113 |
| Named factors | 1,324 | 699 |
| Profile terms across these names | 28,346 | 15,963 |
| Profile term products before collection | 260,502 | 178,374 |
| Terms in selected slots after reduction | 15,025 | 5,489 |
| Terms in the final tests | H 388, L 496 | B 90 |

[Exact output](raw_contract.txt). This proves the claimed finite identities
by coefficient comparison. It also checks the valuation of all actual products
directly. The polarity convention in the program is `T,X,d,f` for the four
left sides, and weights act by $(-w_E,w_G,-w_J,w_C/6)$. Thus the result is
exactly the three actual numbers in [NL1a](NL1a.md). The coefficient check
with the denominator argument in §4 finishes the written proof of 19π.

### Upper input erasure

Keep all upper inputs for the existence assertion. For **projected values**
they can be removed after proving the following smaller identity.
The $[SG_*]_5$ term is constant in $K,b$ and encounters no weight.
The degree-six combined term and pp4 are too high. $I_6$ enters in
$-6I_6q^2$ only. The $j_4$ part of $W_5$ has zero tangent and its curl
pairing is
$$
 j_4\{2Aq^2+4q(Ku^2-2buv+(2A-K)v^2)\}.
$$
The remaining quartic contribution is $R$ of the transported degree-four
polynomial. Indeed $S_0=1$, and the construction of the lower shapes sees
radial degree at most three. In particular cross-products of upper inputs
are absent. Substitution of the oscillator pairs from §1 and application of
the **four, seven, two** respective weights on $6C$ give zero for each
of these increments. Equivalently [the raw calculation](raw_contract.txt)
checks equality with and without all these independent indeterminates,
including fifth strength. Seven weighted f slots change at type 1, two at
type 2. Thus slotwise erasure would give incorrect intermediate equalities.
The type 2 pure scalar sources contribute $-4ω^2 V/5$ in total, already
before the pivots. Dropping $q[Sβ]_3$ would lose this term.

## 7. Exact map for the M279 evaluator files

These are the smaller **specialized** contractions. The maps
[L](factors_L.txt) and [B](factors_B.txt) use one line per generated definition
with no omissions. In each file the first table records `slot` index, component
$h$, disk $v$ index, signed $K$ exponent, $b$ bit, positive scale $D_s$,
number of summands, number of surviving monomials. The second table gives
`fac` index, scale $d_r$, occurrences, and every name of the same coefficient.
An entry $Z[i,j,e]$ reads $[u^{m-i}v^i K^j b^e]Z$ in the following dictionary.

| Name | Homogeneous polynomial of degree $m$ |
|---|---|
| `Vr.x`, `Vr.y`, `Vr.t` | $(kN,(L-bN)/k,t)$ of $V_r$ |
| `Fr.x`, `Fr.y`, `Fr.t` | same map applied to $F_r$, including $F_0=e_T$ |
| `Wr.x`, `Wr.y`, `Wr.t` | **dual** $((N+bL)/k,kL,t)$ of $W_r$ |
| `du.` or `dv.` prefix | take that disk derivative of the named component, so $m=r-1$ |
| `qSB3`, `SG5` | $q[Sβ]_3$, $[SG_*]_5$, degree five |
| `S4`, `RSB4`, `SJ4` | $[S]_4$, $R[Sβ]_4$, $[SJ_*]_4$, degree four |

Use the actual digit for r. For instance in L,
$\mathrm{fac2}=96\,[u^4 K^0 b] V_4.y$ at the stated point,
while $\mathrm{fac1}$ is both $[v K^0 b] F_1.y$ and $[u K^0] W_1.y$.
The `W` labels use dual components because all appearances pair with
a first-column vector by a dot product. $F$ occurs also in determinants
and is a vector. This distinction is essential.

**Substitutions.** The charts of both tables are exactly M279's
`pt1 A ω I V`. Use the 16 pivots of [chain_check.txt](chain_check.txt),
with the following full-speed changes of representative.

1. For regular L perform the first ten pivots with the full lower shape.
   In $y_3$ delete $F b u^3/K$, i.e. subtract $F b u^3/k$ in Lean's L
   component. Its coefficient satisfies $6F=\mathrm{rawF}$. The equality
   with the actual third shape here uses $F=0$ as derived in NL1a.
2. Re-solve degree four on that third shape. Perform the last six pivots
   on the re-solved rows. [factors.py](factors.py) verifies the difference
   of each late value from the actual solve is a multiple of $F$. From
   the resulting $y_4$ delete $J_*^{\rm pole} b u^4/K$, where
   $12J_*^{\rm pole}=\mathrm{rawJ}$. Only the *regular* table makes this
   second deletion. The other $J_*$ in §6 denotes angular data.
3. For B substitute the original 16 pivots. No pole deletion. For both
   tables omit the upper inputs as in §6. Omit $[SG_*]_5$ by its zero
   weight. At half speed also $[S]_4,R[Sβ]_4,[SJ_*]_4$ miss the needed
   slots or have zero contribution. Keep $q[Sβ]_3$.

All comparisons below are on these representatives. A factor denotes
$d_r$ times its named coefficient. For key $s$, a summand $c\prod_r z_r$
has product list starting with $cD_s/\prod_r d_r$ followed by its factor
indices, including repetitions. The constant $c$ includes all disk signs
and reduction factors. Then $\mathrm{slot}_s=D_s Z_s$ and
$\mathrm{wt}_s=D w_s/D_s$ for the transformed weights. Thus
$\sum_s\mathrm{wt}_s\,\mathrm{slot}_s=D\sum_s w_s Z_s$.

| File | $D$ | Keys with products | Nonzero keys | Factors | Named entries | Factor uses |
|---|---:|---:|---:|---:|---:|---:|
| [FullEval](../M330/m279/lean-pressure/QS/Data/ProjectedFullEval.lean) | 172800 | 47 | 41 | 264 | 409 | 3829 |
| [HalfEval](../M330/m279/lean-pressure/QS/Data/ProjectedHalfEval.lean) | 1440 | 58 | 44 | 348 | 541 | 7379 |

The 44 in the plan is the number of **nonzero** B keys. Fourteen more have
products which cancel. [The replay](factors.txt) verifies the entire ordered
product lists, each integer factor, scale, slot, weight and the two targets
against the generated Lean literals. It also compares all universal keys
against direct residuals with exactly these input and pole deletions. The
needed products count 1306 of 1633 and 2287 of 3392 before $b^2$ reduction.

To use these tables to prove the **published identity**, account separately
for $H$ and for the fourth pole in $L$. The literal relations of
[FullPole](../M330/m279/lean-pressure/QS/Proofs/ProjectedFullPole.lean) express
$\mathrm{Hreg}=-2ω^2 I^2\mathrm{rawJ}$ and
$480\mathrm{L83}+\mathrm{qJ}\,\mathrm{rawJ}=\mathrm{Lreg}$.
The values needed at this point are $9H_*$ and $360L_*$ modulo $F$.
The equality for the **actual functional's** response to the deleted pole
also has to be proved if taking this route. One cannot infer it just by
substituting in the literal polynomials. Using §6 directly discharges both
questions before any pole deletion. When applying the exclusion chain after
$H=0$, [NL1a §4](NL1a.md#4-consumers) gives exactly the desired order.

### Restoring the pole without assuming H vanishes

There is a short way to finish this specialized version. Write $ρ$ for the
coefficient $J_*^{\rm pole}$ and add $(0,ρ b u^4/k,0)$ to the regular
orthonormal fourth shape. This restores $ρ b u^4/K$ in $y_4$, exactly.
$ρ$ is constant along the arc. By the degree sums in §6, the change to every
input is linear in $ρ$. Two fourth-degree increments cannot appear, and the
other degrees total at most two. The response per unit $ρ$ can therefore
be computed on **shape 2 only**. In the following differences evaluate
the four residuals in §2 on
$$
 \mathrm{shape}\ d\ 2+(0,b u^4/k,0) \quad\text{and}\quad
 \mathrm{shape}\ d\ 2 .
$$
No third or fourth shape is needed for this step. [pole.py](pole.py) gives
[every changed weighted slot](pole.txt). Direct contraction at type 1,
before any pivots, yields
$$
\begin{aligned}
 \Delta H/ρ &= -8ω^2 I^2/3,\\
 \Delta L/ρ &= -16 Aω^3 I - 8Aω^2\mathrm{pp}
       -(160/3)Aω^2 B_{20}+(112/3)Aω^2 B_{02}+(352/15)Aω^2+(20/3)ω^4 .
\end{aligned}
$$
The slashes denote coefficients of a formal $ρ$, so these equations include
$ρ=0$. After the first ten pivots the response of L is
$$
 8A^2ω^2 I^2-16Aω^3 I-(36/5)Aω^2+(20/3)ω^4=-\mathrm{qJ}/14400 .
$$
The check uses 11 H and 23 L inputs and also compares **all** changed slots
with the difference of the two full fourth shapes. No H key survives on
the regular representative. With $\mathrm{rawJ}=12ρ$, this proves the required
$9H=\mathrm{Hreg}$ and $360L=\mathrm{L83}$ on the third-pole regular
representative for every $V$. The representative equals the original on
$F=0$. The separate statement-side identifications
$9H_*\equiv\mathrm{Hreg}$, $360L_*\equiv\mathrm{L83}$ modulo $F$ are
[checked here](chain_check.txt) on the unmodified solves.
This gives a second implementation of route (b) using P5 and both M279
evaluators. The cost of the $ρ$ correction is independent of the number of
terms in the fourth shape.

## 8. Suggested Lean assembly

The following order keeps the statement and the calculation separate.
Use [the plan](../../rounds/R25/X313_ending/plan.md#5-new-calculations-in-qsdata)
for registration of new checks. The names below for additional lemmas are
suggestions. The existing scratch statements are literal Lean.

1. **Arc library, shared with T1–T3.** Move or reuse `Spin`, `Orbit`,
   `Orbit.independent`, `Expansion`. Establish `moves`, `unique` and
   `zero_pair` as in [FifthSpace](FifthSpace.lean). See §1 for the scalar
   input lemmas. A type 4/3 consumer uses the same $K,b$ clock by the proof
   of `orbit`, with the ratio premise generalized there, and its own lower
   wave. The present theorem has only types 1 and 2.
2. **Polynomial calculus.** Given `Rep d S ω s f F`, prove that a $k^z$
   factor changes $s$ to $s+z$, a $b$ factor acts by `timesB`, $D$ acts by
   `dc` with shift $s-2$, and a shift can be lowered by two by `liftK`.
   Given a pair of shift $-20$ produce `Expansion`. These are proved in
   [FifthSpace](FifthSpace.lean). They use ring and field identities,
   chain and product rules and pointwise equality on an open set. The
   signed lookup lemmas are plain polynomial coefficient identities.
3. **Common lower tables.** The working interface to request from T2/T3 is
   `∀ r=1..4, ∀ i≤r, Rep ... (γ-4*r+2*i) (coeff X.component (r-i) i) (table ...)`
   for the three components, plus the same for the sources through their
   needed degrees. Here $X=\mathrm{shape}\ d\ 4$. Higher increments do not
   change these coefficients. The $F,W$ entries can either be exported
   too or obtained by §1, §4 and disk rotation. For 23 tables with signed
   variable $z$, rewrite $k^p z^e=(-1)^e k^{p-e} b^e$ before normalizing.
   A certificate for the table shift is the nonnegative, even difference
   test in §4 on every monomial after the $b^2$ reduction. Use the actual
   **cumulative lower shapes** as the bridge. Vanishing row tests alone
   cannot replace these equalities.
4. **Structural linearization.** [FifthLinear](FifthLinear.lean) gives
   `pre_linear` and `pre_column` in §§2–3. [FifthFree](FifthFree.lean)
   gives `post_Q` and `post_C`. These prove the polynomial identities with
   no table reduction. [FifthColumns](FifthColumns.lean) reads all the
   single-index equations, using `cf_degreePart`, `cf_scalar_mul`,
   `cf_axial_mul`, `cf_du`, `cf_dv`, `cf_D`, `cf_integralV_succ` and
   `cf_integralV_zero`. Its `Clock` lemmas specialize the four linear
   velocity coefficients from the conic.
5. **Representations of the four inputs.** [`Lower.force_rep`](FifthTables.lean)
   returns $E,G,J,C$ arrays of pairs at the shifts in §4. It uses
   `RankDisk.cf_mul` and the actual frozen source and residual formulas.
   The proof leaves **unevaluated sums and products of pairs**. No generic fifth row has to be reduced to prove
   it has an expansion. The exact type is `Represents d S ω (shape d 4) f`
   of [FifthResponse](FifthResponse.lean). From it and `Clock`, the file
   proves each single-index pair formula at its shift and constructs
   `qExp`, `c2Exp` and `c3Exp`, the three witnesses.
6. **Adjoint.** `Stencil.transpose_H`, `transpose_L`, `transpose_B` and
   `Represents.full`, `half` prove that the D3 tests on these witnesses
   equal the dot products of [weights.txt](weights.txt) with the input
   lookups. Each layer uses the signed coefficient identities and `ring`.
   The proof treats the input arrays as independent variables.
7. **Factor provenance.** `slot_eq` should identify the selected lookups
   in `force_rep` with sums of products of lower lookups. Start from full
   supports and filter only by §6. Prove the filter test by a kernel check
   on supports. Then prove every factor equality by lookup in the table
   of step 3. Include signs, $b^2$ shifts, determinant permutations, and
   factors of 6 in the product lists. A proof of the numerical product
   list alone would leave this connection open.
8. **Integer checks.** For the generic route, after the upper erasure of
   §6 use the 22-variable [point](ConicFifthValues.lean) with unit guards
   $A\cdot A^{-1}=ω\cdot ω^{-1}=1$. Check the scaled slot sums, then
   the 3 weighted sums against the literal lists with scales $270,540,60$.
   Use [Projected.checkProducts_sound](../M330/m279/lean-pressure/QS/Lib/ProjectedCheck.lean)
   and the same no-carry and unit reduction as M279. Repeated factor
   polynomials can be aliases only after identifying **each** occurrence.
   Reduce separately by slot, splitting large sums before the final
   contraction. Supply booleans by kernel reduction. Never evaluate
   `Cert.mono` by expanding its range on a large code.
9. **Alternatively, use P5.** Obtain the 16 pivot equalities of
   [NL1a §4](NL1a.md#arithmetic-handoff-without-changing-19s-shapes) from
   T2/T3. Use the third-pole argument without $I^{-1}$. On those values
   identify the factor tables of §7, reuse M279's slot and contraction
   proofs, and add the unit pole response of §7. Check the packed raw
   statement polynomials at these same pivot solutions against
   $\mathrm{Hreg},\mathrm{L83},\mathrm{Breg}$, with the displayed scales
   and multiples of $F$. This does not depend on either exclusion theorem.
10. **Assemble.** Supply `LowerCheck` or `TableCheck` in [FifthTransfer](FifthTransfer.lean).
    Its inputs are representations of lower residuals and the three lower
    weighted sums, with no reference to a fifth shape. The theorem
    `of_lower` gives the published conclusion. Pass P5 through unchanged
    for the generic version. The chain inputs, both $V$ branches, and the distinct roles
    of Π and existence in 29′ are in [NL1a](NL1a.md). Neither 23F nor 23H
    needs to assume any of the internal table or pole identities.

### The concrete table interface

`Layer d S ω γ P` in [FifthTables](FifthTables.lean) is a table
`tab : ℕ → ℕ → Pair` and a proof that cell $(r,i)$ represents
$[u^r v^i]P$ with shift $γ-4r-2i$. `Lower` requests just these layers.

| Field | Polynomial | Grade |
|---|---|---:|
| N, L, T | the three components of $X=\mathrm{shape}\ d\ 4$ | 3, 3, 4 |
| den | $S$ | 0 |
| SB | $Sβ$ | 0 |
| SJ | $SJ_*$ | 0 |
| SG | $SG_*-1$ | 2 |

For the shape, all entries of degree above four are zero by `shape_NT`
and `shape_bounds`. For sources use the finite supports in PressureSources.
The SG constant vanishes, and every positive disk degree costs at least
two powers of $k$ under the substitution. One can give entire tables as
in the scratch proof, or use `of_lower` with a truncated proof at the four
specific degrees in §6. The latter needs no high source coefficients.
The velocity construction keeps a separate layer of grade two for each
tangent minus 1. In the longitudinal equation it multiplies the two
centered tangents and adds back each one and the constant. In Pu and Pv
it uses the full tangent of grade zero. Consequently the entire covectors
have grades zero and two, and their curl has grade $-2$. This gives a
second direct check on the estimate of §4.

With the seven layers and their three weighted identities, `of_tables`
already has X325's conclusion. Both the [Python calculation](raw_contract.py)
and the sparse Lean implementation below use the shorter homogeneous
products in §6. The latter constructs `LowerCheck` with a second
implementation of `force_rep` specialized to those homogeneous products.
This keeps evaluation of the physical input coefficients separate from
selection and arithmetic.

### Arithmetic in the kernel

The generic inputs of §6 use the unpivoted chart of [NL1a](NL1a.md).
[FifthArithmetic](FifthArithmetic.lean) appends 13 internal coordinates
for all six fifth strengths, $I_6,j_4$, pp4 and the four real quartic
constants. The evaluations at indices 0 through 21 are definitionally
the statement point. The kernel checks that all output codes are below
$256^{22}$. The theorem `low_eval` thus removes the additional coordinates
**after** contraction. For the weights, whose codes are below $256^5$,
`weight_mono` reads only five digits. Both steps avoid expanding a huge
monomial product on the real side.

[emit_arithmetic.py](emit_arithmetic.py) and [emit_products.py](emit_products.py)
read only the generic lower expressions and the literal three right sides.
The [type 1](raw_slots_1.txt) and [type 2](raw_slots_2.txt) tables give
the full unsigned scale $D_s$ and both $K$ indices for every weighted slot.
The second section of each file lists all occurrences of every factor
by name, using **signed k exponents**. Here `V,F,W` mean the orthonormal
components $N,L,t$, in contrast with §7's transformed names. Derivative
prefixes and scalar sources use exactly §7's convention. There are 983
and 474 distinct factor polynomials in the selected slots.

1. A `Factor` is $(d,P)$ and means $P(y)/d$ in the extended chart.
   One [Piece](FifthProducts.lean) is a product of one to three such
   factors, times an integer $c$ and an optional $A$ from the $b^2$ rule.
   Its fourth field is a proposed integer $w$. Set $e=6$ for terminal,
   $e=1$ otherwise. The kernel checks that the denominator product is
   nonzero and $we\prod d=cD_s$. Here $c$ includes the signs from §6
   converted back to the four actual residuals. In particular the
   unscaled signed sum gives $6C$ at a terminal slot.
2. `slot_ok` uses M279's `checkProducts_sound` on all the integer products
   with those multipliers. If the unscaled sum equals $e$ times the
   corresponding lookup, then the integer polynomial `slot` equals
   $D_s$ times that lookup. There are 106 and 74 identities, including
   the empty slots. All 9,632 signed summands and all 438,876 ordinary
   term products are present up to identical aliases. The
   [two banks](replay_products.txt) check each slot and bundle the results.
3. Let $w_s$ be the rational weight of §5. The final integer contractions
   use weights $D w_s/D_s$. The checks with $D=540,3240,1440$ compare
   against **2, 6, 24** times the integer coefficient lists of H, L, B
   respectively. The three `dot_eq` proofs identify the integer sums
   with $D$ times the transposed stencils, using the actual slot indices.
   The three `conclude` proofs divide out the appropriate factors. See
   [H](sumh_lean.txt), [L](suml_lean.txt), [B](sumb_lean.txt) and
   [the generated hashes](emit_arithmetic.txt).

[of_selected](combined_lean.txt) takes the lower tables and the 180
unweighted slot equations, and [of_products](assembly_lean.txt) takes the
tables and their 180 signed product formulas. The second version needs
no assumptions about cleared denominators, packed monomial arithmetic or
the three contractions. Both use the literal 10d83f5 statement.
See also the [hashes and block sizes](emit_products.txt).

### From homogeneous expressions to all the selected slots

Work in ordinary real polynomials in a fresh indeterminate $z$. At fixed
total disk degree $m$, substitute $u=1,v=z$ **after** extracting the
homogeneous part. This gives

$$
 [P]_{m,l}(z) = \sum_{i=0}^m [u^{m-i}v^i]P(l)\,z^i .
$$

An `Atom` is $(i,p,e,f)$ and contributes $z^i k^p b^e f(y)$, where $p$
is a signed integer and $f$ is a `Factor`. A named input is a list of
atoms. A `Block` is a signed product of named inputs. The lists of blocks
for $E,G,J,6C$ have lengths 13, 14, 79, 26. The [type 1](lower_1.txt)
and [type 2](lower_2.txt) records give every occurrence, even if it is
absent from every weighted sum. They have 2,296 and 2,407 atoms in 93
inputs, using 1,693 and 1,803 distinct profile polynomials. To look up
factor $r$ use the definition named `fac` followed by $r$ in the generated
`FifthCatalog` and `FifthForms`
files for the appropriate speed. [emit_sparse.py](emit_sparse.py) and
[its hashes](emit_sparse.txt) determine them exactly.

1. [FifthSparse](FifthSparse.lean) distributes finite sums, then takes
   the coefficient of $z^i$ by adding exponents. Before any slot lookup,
   verify $p=s+2j$ for some natural $j$ and $0\le e\le3$. Here the four
   shifts $s$ are $-16,-18,-16,-18$ respectively, **each increased by
   $2i$**. For $e\ge2$ replace a term of coefficient $c$ by $-c,2Ac,-c$
   at indices $j,j+1,j+2$, with bit $e\bmod 2$. The lemma `realize`
   proves the resulting pair represents the entire column. Applying
   [Correct.rep](FifthFromSparse.lean) divides the last one by six.
2. The generated proofs check all 44 column grades with `decide +kernel`,
   including columns with no requested weights. They prove by `rfl`
   that the list of signed factors selected at each of the 180 keys is
   exactly the ordered list used in `slot_ok`, after forgetting its
   integer witness. This verifies omissions, empty lists, multiplicities,
   and signs. See the [full](filters1_lean.txt) and [half](filters2_lean.txt)
   assemblies. Thus [of_forms](FifthArc.lean) only asks for the four
   ordinary homogeneous expressions of the actual residuals.
3. [FifthHomogeneous](FifthHomogeneous.lean) proves `part_coeff` and
   the product formula $[PQ]_m=\sum_{i=0}^m[P]_i[Q]_{m-i}$ by induction
   on binary monomials. It proves the upper and center conditions on
   the fourth shape and its axial velocity. [emit_physical.py](emit_physical.py)
   generates the four [physical identities](entries_lean.txt) from
   `curl_eq`, `part_mul`, the Euler multiplier and those endpoint
   conditions. This step uses ring identities without evaluating the
   profile constants. The final [of_entries](actual_lean.txt) asks only
   for the 93 named polynomial equalities in each applicable chart.
   The names, indices and right sides are generated in `FifthEntries`
   and `FifthActual` with [these hashes](emit_physical.txt).

### Reducing 93 physical inputs to 17 base fields

The [next check](FifthBase.lean) asks the lower-jet proof for one
choice of the 13 extra constants $x$ on the whole arc. Use the six
fifth strengths in increasing $v$ order, $I_6,j_4$, pp4 and the four
quartic amplitudes from `Wave.quartics`. The point $y$ appends these to
the 22 statement coordinates. In particular $y_{29}=x_7=j_4$.
For each applicable speed the 17 fields of `Base` have uniform form

$$
 \forall l\in J,\qquad
 \sum_{(i,p,e,f)\in L} z^i k(l)^p(-η(l))^e f(y)=[P]_{m,l}(z).
$$

Here $L$ is the list denoted by `input_` followed by the name with
periods replaced by underscores in [type 1](lower_1.txt) or
[type 2](lower_2.txt). Compare each $z^i$ coefficient separately if
the lower tables already represent the binary coefficients.

| Input | $P$ | $m$ |
|---|---|---:|
| V1.N through V4.t | $N,L,T$ of `shape d 4` | 1 through 4 |
| qSB3 | $q(Sβ)$ | 5 |
| SG5 | $SG_*$ | 5 |
| S4 | $S$ | 4 |
| RSB4 | $R(Sβ)$ | 4 |
| SJ4 | $SJ_*$ | 4 |

The following steps discharge the other 76 fields.

* [FifthDisk](FifthDisk.lean) proves that $\partial_u,\partial_v$ act as
  $m-z\partial_z,\partial_z$ on the degree-$m$ polynomial. Thus $R$ acts
  as $\partial_z-z(m-z\partial_z)$. Multiplication by $q$ acts as
  $1+z^2$ with the degree shift two. At nonpositive shifted degrees use
  $R[\,\cdot\,]_0=0$.
* [FifthClockTerms](FifthClockTerms.lean) differentiates a `Cell`
  equality on the open arc, for every signed $p$. For bit zero the
  derivative multiplier is $pω k^{p-2}b$. For bit one it is
  $ω(-p k^{p-2}+2A(p+1)k^p-(p+2)k^{p+2})$.
  [FifthVelocity](FifthVelocity.lean) uses these identities, the exact
  torsion, and the full speed $n+j_2q+j_4q^2$ to produce $F,W$ and their
  disk degree bounds. Three entries are the central $F_0=(0,0,1)$.
* [FifthAffine](FifthAffine.lean) groups the required equalities by
  $(i,p,e)$ and checks the signed integer polynomial products with
  common denominator 144. A zero multiplier is encoded by an empty
  polynomial. A singleton with coefficient zero can survive the list
  reducer. [emit_affine.py](emit_affine.py) generates 12 axial velocities,
  15 velocities with angular terms, 24 u and 24 v derivatives per speed.
  Two auxiliary $W_5$ components needed only via their derivatives make
  75 arithmetic checks for 73 of the 93 inputs. The [first](filled1_lean.txt)
  and [second](filled2_lean.txt) assemblies use these on the actual
  displacement. The [hashes](emit_affine.txt) and [axiom report](base_lean.txt)
  specify the resulting reduction.

## 9. Checks, estimates and replay

The lower-table expense is shared. In the supplied [size count](brief/frame_sizes.txt)
the homogeneous fourth shape has 3,765 or 5,338 profile monomials in
orthonormal coordinates, versus 4,247 or 6,215 after the metric change.
Materializing the fifth shape would add 23,405 or 30,233 monomials.
The **whole** orthonormal lower forcing would add 35,968 or 50,563
[before slot selection](brief/forcing_sizes.txt), compared with 15,025 or
5,489 selected in §6. The normalized linear part has only 147 or 163
nonzero monomial edges counting repeats, with extra $K$ powers 0 through
3. The lower product and table checks dominate the size estimate.

No whole-project time or RAM was measured here. [M279](../M330/m279/result.md)
reports about 22 s and 1.9 GB for FullEval, 43–53 s and 2.3 GB for HalfEval.
Those figures cover arithmetic with the specialized inputs. The raw generic
factor sums have about 4.2 and 1.1 times as many summands before allowing
for the larger factors. The [plan's estimates](../../rounds/R25/X313_ending/plan.md#5-new-calculations-in-qsdata)
for wave-free lower tables are 249 s / 21.5 GB and 877 s / 88 GB. Wave
cost and the cost of proving the initial lower tables remain unmeasured.
The structural route is viable in these tests. All individual arithmetic
and factor-to-slot modules elaborated under the workstation's 3 GB
limit, one at a time. This does not estimate peak memory under a parallel
project build. The fallback stays available at the same public statement.

[direct_check.py](direct_check.py) checks Lemmas 1–3 against the entire
literal recursion with all constants symbolic, the chosen and a nonconstant
alternative trial, then 24 rational specializations of the identities. The
extra type-2 pivoted active cases here may have $j_2V\ne0$ and test the
formal identity without the selection rule. Pivots alone are not all of P5.

[jet_check.py](jet_check.py) is a second, rational Taylor-series calculation.
It builds the disk and each source over $\mathbb Q[[l]]$, applying 19 without
Laurent differentiation. For $A=17/8$ the four bases $(k,b)$ are
$(2,0),(1,-3/2),(1/2,0),(1,3/2)$. There are three data sets per speed,
including $V=0$, a pure V wave with $j_2=j_4=0$, and general wave and
quartic phases at $I=0$. One may take $g=1/|n|$ for the active selection
rule. Start with precision 64. Each of four advances adds at most four
derivatives to a dependency path and the final rows one more. The program
checks at least 44 coefficients remain. Recover the $K^{-10}$ through $K^8$
slots with both $b$ bits from 38 Taylor coefficients of each $K^{10}$-scaled
function, check six more, and require identical tables at all four bases.
Then compare the projections of the actual solved rows to the adjoint
on the four lower residuals and to the statement. This test catches signs
and shifts at turns. The symbolic calculation supplies the all-parameter
identity. Neither rational sampling nor a finite Taylor fit establishes it.

Run each line separately at the repository root. See also [NL1a replay](NL1a.md#replay-and-scope).
The files named by the Python checks have the same basenames with `.txt`.
[replay_lean.sh](replay_lean.sh) generates the three stencil proofs and
[bundles](prepare_draft.py) the five X325 draft definitions and statements
without changing their bodies. Imports use the main checkout and scratch
objects built inside this lane. See [draft hashes](prepare_draft.txt),
[generated proof hashes](emit_stencil.txt) and the axiom reports for
[linear](linear_lean.txt), [free](free_lean.txt), [space](space_lean.txt),
[columns](columns_lean.txt), [response](response_lean.txt), [phases](phases_lean.txt),
[tables](tables_lean.txt),
[H](stencilh_lean.txt),
[L](stencill_lean.txt), [B](stencilb_lean.txt) and [transfer](transfer_lean.txt).

~~~sh
swarm/sw run X324 -u swarm/X324/adjoint.py
swarm/sw run X324 -u swarm/X324/valuation.py
swarm/sw run X324 -u swarm/X324/raw_contract.py
swarm/sw run X324 -u swarm/X324/factors.py
swarm/sw run X324 -u swarm/X324/pole.py
swarm/sw run X324 -u swarm/X324/direct_check.py
swarm/sw run X324 -u swarm/X324/jet_check.py
bash swarm/X324/replay_lean.sh
bash swarm/X324/replay_arithmetic.sh
bash swarm/X324/replay_products.sh
bash swarm/X324/replay_sparse.sh
bash swarm/X324/replay_physical.sh
bash swarm/X324/replay_affine.sh
~~~

The single command `bash swarm/X324/replay_all.sh` includes the statement
generator and both pivot chains, then runs the above checks serially.
