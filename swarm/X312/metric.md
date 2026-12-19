# Replacing the displacement solves by flatness of one metric

**X312 • CLAIM, internally checked.** A proposal for [12](../../lean-pressure/statements/RankOneDisk.md) and [19](../../lean-pressure/statements/PressureRows.md). It gives the same necessary rows for 13, 14 and 20–29. One can retain the original sources in each case. The new unknown at degree $d$ is the $2\times2$ transverse metric, one degree lower than the displacement. Its **flatness equations** give a triangular solve with no displacement or free tangential gauge. For the common four-row input to 13, 20, 27 and 28 the final solve only needs two transverse derivatives on a single line. Section 5 reports exact polynomial comparisons with the accepted reduced equations.

This is an opportunity to merge geometric derivations. There is also a cost. Intermediate metric blocks can be large, and one needs the two elementary curvature identities below. The many subsequent arguments about trajectories and places remain. If the task is just evaluation at a conic I recommend [the scalar curl](scalar.md) instead.

## 1. Four given quantities

Use the disk of either 12 or 19, with $u,v$ the original Cartesian variables and $l$ arclength on the axis. Choose **unit longitudinal coefficient** in the magnetic generator $W$. Write
$$
 W=\partial_l+w^i\partial_i,\quad N=g(W,W),\quad
 \gamma_i=g(W,\partial_i),\quad V=\sqrt{\det g}.
$$
Here $g$ is the pullback Euclidean metric. $w,N,\gamma,V$ are given functions through the needed orders. They follow from the known sources, before any shape solves.

* For [12](../../lean-pressure/statements/RankOneDisk.md), $F=(1+u)^2$, $W=Y/q$ where $Y=B/F$, $w=J\nabla H/q$, $N=1/(Fq^2)$, $\gamma=(\Lambda/(Fq))(-v,u)$, and $V=1/F$. The extra covector $\rho\,dH/(Fq)$ has zero Taylor series by the relative estimates. The actual covector is still needed in the smooth argument of 15.
* For [19](../../lean-pressure/statements/PressureRows.md) put $r=(u,v)$, $q=r^\top r$. Then $W=\partial_l+\omega R$, $w=\omega Jr$, $N=S(G+\omega I)$, $\gamma=S(\beta r+J_* Jr)$, $V=S$. Here $J$ is the positive quarter turn and $J_*=I/q$ is scalar, with the notation of 19. All earlier waves and transform terms are used wherever allowed.

In either case $w(0)=\gamma(0)=0,\ N(0)=V(0)=1,\ d_{\rm disk}N(0)=-2du$. The axis and first columns are as in [the common frame](frame.md). Set $K=k^2$, $X=-b\sigma$, $p=D\log k+X$, $Y_0=\tau-I_0+b/K$, where $I_0$ is half the axis curl (the $I_2$ of 19), $\sigma$ is tilt and $b$ is the $vv$ Hessian coefficient in the linear transport. Here $b=n,1,0$ in the definite, V and L cases respectively.

For the next formulas use **sheared coordinates** $(u,z)=(u,v+\sigma u)$, holding them fixed in $D=\partial_l$. The area stays the same. In the new coordinates $w$ has components $w^u,w^v+\sigma w^u+(D\sigma)u$ and the disk covector $\gamma$ has components $\gamma_u-\sigma\gamma_v,\gamma_v$ after substitution. The unknown block $h_{ij}=g(\partial_i,\partial_j)$, $i,j=1,2$, and the matrix of first derivatives of $w$ start with
$$
 h_0=\begin{pmatrix} K^{-1}&0\\0&K\end{pmatrix},\qquad
 L_0=\begin{pmatrix}-X&-b\\ b/K^2-2Y_0/K&X\end{pmatrix}.
$$
This uses just the tilt equation. In the frame $(\partial_1,\partial_2,W)$ the matrix and determinant constraint are
$$
       g=\begin{pmatrix}h&\gamma\\ \gamma^\top& N\end{pmatrix},
                 \qquad \det g=V^2 .                         \tag{1}
$$
In this display $\gamma$ is a column. All later inversions may use the adjugate divided by the **given** $V^2$ to the order to which (1) holds.

## 2. Two curvature identities

Denote transport of a bilinear form by $\mathcal L_W h=Wh+L^\top h+hL$, $L^i{}_j=\partial_jw^i$. For a disk covector use $\mathcal L_W\gamma=W\gamma+L^\top\gamma$. Define
$$
 \begin{aligned}
 B_{ij}&=\tfrac12\big[(\mathcal L_W h)_{ij}+\partial_i\gamma_j-\partial_j\gamma_i\big],
 &B_i&=(B_{i1},B_{i2},\tfrac12\partial_iN),\\
 a&=(\mathcal L_W\gamma-\tfrac12 d_{\rm disk}N,\tfrac12 WN),\\
 C_{ij,k}&=\tfrac12(\partial_i h_{jk}+\partial_j h_{ik}-\partial_k h_{ij}),
 &C_{ij}&=(C_{ij,1},C_{ij,2},\partial_i\gamma_j-B_{ij}).
 \end{aligned}
$$
These triples are lower-index components of $\nabla_i W,\nabla_W W,\nabla_i\partial_j$ respectively. For instance the symmetric part of $B$ is half the metric transport because $[W,\partial_i]=-L^s{}_i\partial_s$. Its skew part is half the disk exterior derivative. Use the inverse of (1) for the bracket of triples. The two equations are
$$
\begin{aligned}
 E_{ij}&=\partial_i a_j-\langle a,C_{ij}\rangle+
                 \langle B_i,B_j\rangle-(\mathcal L_W B)_{ij}=0,\\
 F_j&=\partial_1 B_{2j}-\partial_2 B_{1j}
        +\langle B_1,C_{2j}\rangle-\langle B_2,C_{1j}\rangle=0 .
\end{aligned}                                                    \tag{2}
$$
Indeed these are the contractions of $R(\partial_i,W)W$ and $R(\partial_1,\partial_2)W$ with $\partial_j$. Differentiating the inner products gives (2). The two terms correcting $WB$ to tensor transport in the first equation come from the bracket and $\nabla_W\partial_j=\nabla_j W-L^s{}_j\partial_s$. This proof uses only commutation of derivatives in Euclidean space.

## 3. The triangular solve

Let $m\ge2$ be the physical displacement order and $d=m-1$. Brackets $[\ ]_j$ take the homogeneous degree $j$ in $u,z$. Compute $E_{ij}^{-}=[E_{ij}]_{d-1}$ with only $h_{<d}$. Inserting $H=[h]_d$ changes $E^{-}$ by exactly
$$
  -\frac K2
   \begin{pmatrix}
    H_{11,u}&H_{11,z}\\
    H_{11,z}&2H_{12,z}-H_{22,u}
   \end{pmatrix}.                                               \tag{3}
$$
Only a disk derivative of $H$ can enter at that degree. The only such derivative comes from $C$ in (2) since $W$ preserves disk order, and $a(0)=(1,0,0)$.

1. Integrate $2E_{11}^{-}/K$ in $u$, starting at zero. Add $2z E_{12}^{-}(0,z)/(Kd)$ to get $H_{11}$. Using only the restriction of the second equation here reduces the jet order of a later row.
2. Solve (1) in degree $d$ for $H_{22}$ with pivot $1/K$. The off-diagonal entry never enters this step, since the base matrix is diagonal.
3. For $H_{12}$ take the primitive in $z$ of $E_{22}^{-}/K+H_{22,u}/2$ starting at zero, plus $f u^d$.

For $[F]_{d-1}$ use these entries. The scalar homogeneous polynomial $\mathcal R_d=\sum_{i=0}^d c_i u^{d-i}z^i$ is obtained by
$$
 c_0=\frac2d[u^{d-1}] F_1,\qquad
 c_i=\frac2i[u^{d-i}z^{i-1}] F_2\quad(1\le i\le d).
                                                               \tag{4}
$$
The effect of the free $f$ on $\mathcal R_d$ is exactly
$$
            [Df-(2p+dX)f]u^d-db f u^{d-1}z .                  \tag{5}
$$
For example $B_{22}(0)=pK$. Inserting $f u^d$ changes $B_{22}$ by $-b f u^d$ at degree $d$ and $B_{12},B_{21}$ by $\{(Df-dX f)u^d-db f u^{d-1}z\}/2$. At degree $d-1$ only $C_{11,2}$ changes, by $d\,f u^{d-1}$ where $d$ is the integer. These terms give (5).

Thus for $b\ne0$ solve $c_1=0$ algebraically, append the other rows, and keep the full metric block. For $b=0$ retain $f/K$ as a periodic primitive since $2p=D\log K$, and impose all $c_i=0$ for $i>0$. There is no need to divide by a state variable other than $K$ in (1)–(5). A physical disk solves the recurrence by flatness, even at zeros of the strain.


## 4. Why these are exactly the earlier constraints

This comparison is useful for retaining existing consumers. It proceeds by induction on $m$, assuming all earlier equations. For a direct proof of necessity on a physical disk one can instead stop at §3.

Run the older displacement solve up to the three non-curl pivots at degree $m$, leaving the free displacement arbitrary. Form the **induced** metric of that polynomial immersion. Its determinant agrees with (1) through degree $d$. Its actual $\gamma$ agrees with the prescribed one through degree $m-1$. Indeed the degree-$j$ covector error, $j<m$, has zero curl by the preceding equations and zero radial contraction by the solves already made, including the degree-$m$ one. An exact homogeneous covector with zero radial contraction is zero by Euler's formula. At rank one division by $q$ is harmless since $q(0)=1$. The actual $N$ agrees through degree $m$ by the norm solve in 12. In 19 the same conclusion follows from the longitudinal solve and the already matched disk pairing multiplied by $w$, which has positive degree.

Comparing (2) with the actual flat metric now gives the following.

* In $[E]_{d-1}$ the errors are invisible. At most two disk derivatives fall on $N$ and at most one on $\gamma$. Thus the induced $H$ satisfies (3) and (1) at the needed orders, so it is precisely the metric block for some $f$.
* Put $\pi=[\gamma_{\rm actual}-\gamma]_m$. At degree $d-1$, the change in $F$ from the prescribed to the actual data is exactly $-\tfrac12 d_{\rm disk}\operatorname{curl}\pi$ by the skew part of $B$. Products in (2) differentiate the error at most once. Higher terms of $h$ cannot contribute either. Since $F_{\rm actual}=0$, equation (4) gives $\mathcal R_d=\operatorname{curl}\pi$. Only the differential of a scalar is lost in removing the degree-$(m+1)$ tangent displacement, so it is immaterial.
* A binormal change $k f_{\rm dis}u^m$ of the displacement changes the coefficient $f$ by $mK f_{\rm dis}$. This follows by the product with the first $z$ column $k\mathbf L$ in $h_{12}$. The offset comes from already fixed terms, hence is periodic on periodic lower solutions. Formula (5) now gives the free equation of 12, including the primitive condition in L. The vanishing tests and all subsequent solved coefficients correspond recursively.

For comparison with the **unsheared** rows of 19 substitute $z=v+\sigma u$ in $\mathcal R_d/(m+1)$. Write $a_i$ for the resulting coefficients of $u^{d-i}v^i$. Eliminate the shift of the free coefficient using
$$
                 Q_m=dn a_0+(D-2p)a_1,\qquad
                 C_{mi}=a_i\quad(i\ge2).                       \tag{6}
$$
This follows by applying (5) after substitution and using $X=-n\sigma$. When lower equations are satisfied this returns the original rows. At earlier steps the shear pivot $c_1=0$ and the original pivot $a_1=0$ give the same coefficient once all columns $i\ge2$ vanish. Away from the lower equations the row polynomials can differ. This is why a comparison with **free** jets needs multipliers, as below.

**Terminal transport in one line of geometry.** In fixed coordinates a new homogeneous $H_j^*$ of degree $j=m-1$ changes $\gamma_m$ by the column $H_j^*\,(u,v)^\top$. Neither (3) nor the determinant changes. The same skew derivative gives the direct row increment $-\operatorname{curl}(H_j^* (u,v)^\top)/(m+1)=R H_j^*/(m+1)$. Equation (6) gives the table of 19 by substituting the oscillator derivatives. This is only the terminal effect. The changed $f$ and $\gamma$ both enter later steps.

## 5. How much to compute

**At the last column.** For $d\ge2$ the coefficient of $z^d$ requires just $[F_2]_{d-1}$ at $u=0$. In the top unknown block only
$$
        H_{11},H_{22}\pmod {u^3},\qquad H_{12}\pmod {u^2}
$$
can enter. Indeed $\partial_u B_{22}$ sees up to two $u$ derivatives of $H_{22}$ and one of $H_{12}$, and $\partial_z B_{12}$ sees only first $u$ derivatives. In products at most first derivatives occur. Formula (3) hence needs $E_{11}^-,E_{22}^-$ modulo $u^2$ and $E_{12}^-$ just at $u=0$. Drop the free term. This is particularly useful in the common four-row proof where $m=4$, yielding $C_{43}$ without $C_{42}$ or $Q_4$. Those rows are still needed by other parts of the present proof.

Here are term counts in free Laurent jet variables. Each pair is old displacement then new metric, **before** the row reductions. Only compare within each row. V is in sheared coordinates and the definite system is in fixed coordinates after (6). The definite comparison uses the particular source with transform jets. The values for the degree-three angular row are smaller even than the corresponding reduced rows.

| Case | First equation | Degree 3, last | Degree 3, first | Degree 4, last | Degree 4, middle | Degree 4, first |
|---|---|---|---|---|---|---|
| V | 32 → 32 | 218 → 144 | 669 → 596 | 1619 → 1082 | 3266 → 2231 | 8025 → 7127 |
| Definite | 46 → 46 | 384 → 241 | 1232 → 899 | 3396 → 2239 | 7118 → 5014 | 15791 → 14881 |

The direct degree-three last row in **both** systems already has top derivative $Y_0 D^3p-pD^3Y_0$ when divided by four as in 19. Together with the top derivative $8(pD^2p+Y_0D^2Y_0)/3$ of the first row divided as in 19, this explains the two polar pivots. For V the difference from the accepted reduced $C$ is only $(K^{-1}-3I_0+3Y_0)Q/4$. Forcing by all pairs through degree three changes the definite first four sizes to $48,249,969,2343$, with the same pivots. The [general leading derivative formula](symbol.md) gives these two pivots and the later ones without expanding any row. The degree-three **first** row still carries $D^4p,D^4Y_0$. An early attempt to correct just the previous velocity by integrating its curl in one direction was less effective. Using the full Euler primitive of $E_{11}^-,E_{12}^-$ in place of step 1 also retains a fourth derivative in the degree-three last row (224 terms in V).

For the last-column test alone the total term count in the new degree-three block drops from $18199$ to $7638$ in V and from $36299$ to $15800$ in the particular definite case. Intermediates are large. These are counts of expanded polynomials in a specified representation. No build-time gain is asserted.

**Exact comparisons.** The [rank-one run](metric.txt) uses [12's sources](../X157/disk.py), checks agreement of the first rows with the original exporter in both orientations, and recomputes the fourth last column in the restricted block. In L the free letter in the new calculation represents $f/K$ and can have a lower-order offset from the old $f_m$. Later free-jet comparisons in that case would need the offset.

The [V calculation](metricv.txt) uses the profile substitution from [X157](../X157/vcheck.py) and checks the four corrected rows $Q,C,M,N$ by exact differential combinations, on unrestricted data including $d_3$, $H_{40}$ and both pressure derivatives. [Definite](metricd.txt) uses [X87's sources](../X87/boozer.py) and the [X151 reductions](../X151/row_lifts.py). [With transport](metricwave.txt), the target is [X161's four rows](../X161/rows.py) from a different displacement implementation, with both phases of all four pairs of degrees one to three. The zero remainders after polynomial subtraction are what certify the identities.

For clarity, in all three comparisons the difference of the metric last row at degree four and the old reduced $N$ contains the combination
$$
        -2K\,DM/15+2K(X+2p)M/15.
$$
After its subtraction one can remove successively $D^iQ$ for $i=3,2,1,0$ and $D^i C$ for $i=1,0$. The coefficient of $D^3 Q$ is $1/120$ in all three. The two leading pairs $(p,Y_0),(Y_0,-p)$ supply trial multipliers by dot products and polynomial division. A final subtraction tests them without any $G\ne0$ condition. The full identities are verified before passage to any moving arc, including $G=0$. These checks give the four reduced equations required in the algebraicity proofs. They do not reconstruct the remaining P5 and P6 multiplier tables. The geometric comparison of §4 applies to those equations as well.

From the repository root run one at a time

~~~sh
SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/metric.py
SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/metricv.py
SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/metricd.py
SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/metricwave.py
~~~
