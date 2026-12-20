# Local and physical endings

Both are accepted for their respective inputs in [X312 review 39–58](../X312/REVIEW.md#L39). Both start with the [same P5 leaves](route.md#coverage), including exclusion of $4/3$ by 26C. During the clock proof use $\rho=\omega/n$, so there $4/3$ corresponds to $\rho=3/4$.

## Local · three projections

Use [19π](statements/ProjectedPressureRows.md#19π--identification-and-necessity) on an open subinterval. The type 1 inputs are six slots, $Q_5[-4,0],[0,0]$, $C_{52}[0,0],[2,0],[4,0]$ and $C_{53}[1,1]$ in $k,w$. The type 2 inputs are $C_{52}[4,0],[8,0]$. Keep earlier shear and both phases. [X312 conics 94–124](../X312/conics.md#L94) and [the exact log](../X312/conic.txt) give the following checks, after nine and six unit pivots per speed and elimination of the real part of the lower wave.

| Family | Additional tests and guards | Reviewed determinant certificate |
|---|---|---|
| Full | $Q_3[1,1]=-4U_0$, $j_2+V_0=n(1-2AI^2)/4$, $j_2 V_0=0$. Split without dividing by the amplitude. At $I=0$, $Q_4[-2]=(A-1/A)\omega^4+3\omega^2/2>0$. Otherwise use $Q_4[-4],C_{42}[0],H,L$. | In $R=A^2,u=AI^2,v=\omega/(AI)$ the four scaled equations have 12,22,11,43 or 42 terms. Per choice eliminate $R$ by sizes 3,5,5 then $v$ by 15,18, giving degrees 72,85 in $u$ with Bézout gcd 1. |
| Half | $C_{43}[2]=-2U_0/15$. With $r=I/\omega-A$ and $S=A(r^2+13)-10r$, $B=0$ forces $S\omega^2=2$. Eliminate $V_0$ using $Q_3[0],3\omega C_{42}[0]-2A Q_4[-2],j_2 Q_4[-2]_{V_0=0}$. | Bidegrees $(3,5),(4,7),(4,8)$ in $A,r$. Sizes 12,13 give degrees 40,44 in $A$, gcd $A^2(A^2-1)^2(36A^2+25)/36$. |
| High cubic, both endings | Only P5. Eight plus eight pivots, $U_0=0,V_0=4\omega^3/243$, $r=I/\omega-A/3$, $(9Ar^2+A-18r)\omega^2=27/4$. Use $Q_3[-2],Q_4[-2],Q_4[0]$. | [X158 C 100–112](../X158/conics.md#L100), [log 23–28](../X158/conic_cert.txt#L23). Sizes 12,12, degree bounds 41,46, 42 and 47 integer evaluations, degrees 38,41 and gcd $A^7(A^2-1)^2$. |

Use fixed sizes before specialization. Leading coefficient loss preserves the necessary common-root implication. Retain all unit guards, including $\omega\ne0,A>1$. The last full-speed comparison cannot be shortened by replacing $L$ with $Q_5[-2]$ or $C_{52}[-2]$, which already reduce to zero modulo the preceding three equations in the reviewed scaling.

**Formalization price.** The fallback needs 14 Sylvester determinants across the two full branches, half and high cubic, with four final univariate Bézout checks. The main cost is identifying the selected slots, including the actual waves and substitution of the lower pivots. A single scalar recursion can serve all three speeds. [Evaluation](evaluation.md) gives a finite linear map to those slots in combination, and [the optional integer certificates](certificates.md) replace the last determinants by 11,615 integer term products plus additions and cancellations. The latter full-speed inputs use regularity after the two pole tests. These are counts of verification work. They do not measure runtime.

**Closure.** This proof gives interval 29′. Once 30 has a physical disk, 08 alone uses its periodic spatial displacement and embeddedness. With constant curvature and torsion the vector $\tau T+kL_f$ is constant. Its dot product with total displacement is $\tau$ times the positive length. Thus $\tau=0$, $L_f$ is fixed and $\gamma+N_f/k$ is the center. Undo the positive scaling as in 30.

## Physical · pole plus return

Use the [optional statement](statements/DefiniteReduction.md#optional-p--pole-and-spatial-return-in-place-of-π) on a periodic spatial curve. The identity on one moving subarc must give a global conic. The early case follows pointwise from 28 and 25E and the ODE for $K$. Use 22 at turns in the particular case and [X158 S 90–96](../X158/sharpness.md#L90) in the cubic case, where $G_c>0$ permits ordinary uniqueness. For the actual filling one can alternatively use [31](../../lean-pressure/statements/MagneticTimeAnalytic.md) as in [X312 review 209](../X312/REVIEW.md#L209), since magnetic time is affine in arclength on the constant-speed axis and $k>0$. No transverse analyticity is inferred.

### Full speed

With regularity meaning polynomial in $K,b$, [X312 scalar 69–102](../X312/scalar.md#L69) gives regular forcing and a possible vertical pole $(U_*+bV_*)u^j/K$ in shape $j=3,4$. In $Q_{j+1}$ only orders 1, 2 and that pole enter the principal part. The double and, for $I=0$, simple coefficients are respectively
$$
      4jn^2 I^2(bU_*-V_*)/(j+2),\qquad jn^2(V_*-bU_*).
$$
Hence P5 clears order three, and the polar condition clears order four. With the reviewed pivots $U_*=0$ and $I=0$ already fails at the third residue, so even just $H=0$ works at the final step. There is no regular fifth forcing to evaluate. Use the same lower profile pivots and choice of $V_0$ as for full speed locally.

For **each** of the two wave choices take the two residues and the constant $C_{42}$ slot. [X312 Jacobi 68–99](../X312/jacobi.md#L68), [program 92–175](../X312/jacobi.py#L92) give the following price.

1. With $R,u,v$ as above reduce to 12,25,11 terms with degrees $2,2,1$ in $R$. In the last equation the constant term $12(uv-1/2)^2+9+8u$ is positive. Eliminate $R$ by linear substitution or two size-three determinants.
2. The bidegrees $(6,6),(7,7)$ in $v,u$ cost one size-13 resultant. After unit removal the factors are $(8u-3)L_i^4M_i$. Check the specialized gcd in $v$ at $3/8$, a Sturm count of zero positive roots for the sextic $L_i$, and a Sturm count for $M_i$ of degree 20 or 21. The counts are five and four positive roots.
3. Two size-11 minors per branch give one linear relation in $v$ with coefficient coprime to $M_i$. Certify by minors or an ideal-membership identity. Lift on nine disjoint sign brackets of width below $10^{-85}$ for the two polynomials together. At 512-bit precision check all denominators, $v\ne0$ and $R$ relative to one. Six lifts have $R<1$. The other three require return tests.
4. In order of increasing positive $u$ within each branch the survivors are as follows. The values identify boxes only. Use the rational isolations and outward enclosures in [the program](../X312/jacobi.py#L145), never these rounded centers.

| Case | $u$ | $v$ | $R$ | $J$ | Strict lower bound on tail gap |
|---|---:|---:|---:|---:|---:|
| Particular | .207927 | .684036 | 6.005881 | 6 | 61 |
| Quadratic | .122802 | .317032 | 11.630821 | 14 | 141 |
| Quadratic | 1.921982 | 2.698376 | 1.000623 | 2 | 15 |

### Half speed and older controls

Half speed requires no sixth-level input for the physical proof. It **does** require certified containment of all admissible P5 parameters. A return calculation on a few boxes alone is insufficient.

| Family | Proof that the boxes suffice | Inputs to [X312 test](../X312/jacobi.py#L75) and cutoff |
|---|---|---|
| Half particular | [X31 Theorem C 34–149](../X31/fourth_complete_theorem.md#L34), accepted through [X151 review §5](../X151/REVIEW.md#L47). The cited route uses a saturated four-variable ideal, 35-element basis and quotient dimension 58, then a squarefree degree-58 rational univariate representation with substitutions. Sturm counts ten real roots, ten rational isolations and interval signs leave one with $x>0,A>1$. The candidate has a [validated box](../X31/runs/pressure_fourth_candidate_cert.json) of radius $10^{-30}$ in $A,r,x=\omega^2$. An alternative certificate can prove only necessity by supplying the eliminant and coordinate relations in the saturated ideal. | $A\in(1.104,1.105),r\in(.464,.465),\lvert\omega\rvert\in(.1503,.1504)$, $J=10$. |
| Half cubic | [X158 S 13–64](../X158/sharpness.md#L13), [review 252–262](../X158/REVIEW.md#L252). From the 70 P5 slots retain two polynomial conditions after substitution. A degree-45 resultant (degree bound 46, checked at 47 points) leaves a squarefree degree 28. Sturm variations 13,12 give one root above one. Certify the linear subresultant and invertibility, 230 sign bisections and the 280-bit lift. | $A\in(2.0514,2.0515),r\in(1.1700,1.1701),\lvert\omega\rvert\in(.2231,.2232)$, $J=10$. |
| Optional full at zero slope | [X164 controls 40–62](../X164/controls.md#L40), [review 96–104](../X164/REVIEW.md#L96). The two degree-14 squarefree eliminants have three roots each above one. Linear subresultants, six isolations of width at most $10^{-78}$ and 300-bit lifts leave four positive $\omega^2$. | Four boxes in $A,r,\omega^2$ in [jacobi.txt 6–13](../X312/jacobi.txt#L6), cutoffs $2,8,2,6$. This bypasses even the pole at zero slope. |

The default physical route uses **five** return boxes, the three new ones plus the first two old ones. The full-speed pole argument allows either pressure slope, so the four extra controls need no separate Lean proof there. The six old enclosures were checked in [X312 review 45](../X312/REVIEW.md#L45). No bound on displacement per repeat is required.

### The infinite tail

[Jacobi 11–45,56–66](../X312/jacobi.md#L11) supplies the analytic step. Put $\theta=\omega(l-l_0)$, $r=\alpha/\omega$, $\alpha=I+(1-a)A\omega$ and $\Delta=\sqrt{A^2-1}$. The frame return over one intrinsic cell is a fixed rotation by Frenet uniqueness. A fixed unit direction exists even for identity return. Smooth closure requires an integer number of curvature cells. The projection of the tangent on that direction is periodic with zero mean, since each cell contributes the same displacement along it. In the rotating frame the normal components are antiperiodic.

Integration by parts in the one-harmonic frame gives the even Fourier coefficients $z_j$ of this tangent projection, $z_0=0$. All boxes have $0\le r^2<9,\ r^2\ne1$, so odd denominators are nonzero. Eliminating the normal coefficients gives
$$
 D_j z_j=C_{j-2}z_{j-2}+C_j z_{j+2},\quad
 D_j=2j\left(1-\frac{A(j^2-1-r^2)-2r}{\omega^2((j^2-1-r^2)^2-4r^2)}\right),\quad
 C_j=\frac{\Delta(j+1)}{\omega^2((j+1)^2-r^2)}.
$$
Here $z_2\ne0$, since otherwise the recurrence, conjugation and the normal equations would kill every Fourier coefficient of the fixed unit vector. Use Fourier uniqueness. Take $H_{-2}=0,H_0=1$, $H_j=D_jH_{j-2}-C_{j-2}^2H_{j-4}$, unrelated to 19π's $H$. Verify
$$
 J-1>|r|,\quad D_J>0,\quad D_J^2-2(C_{J-2}^2+C_J^2)>0,\quad
 H_{J-2}^2-C_{J-2}^2 H_{J-4}^2>0 .
$$
The last inequality gives $|z_J|>|z_{J-2}|$ by the determinant formula. For $j\ge J$ the four positive denominators in the expanded diagonal increase and the two positive off-diagonal entries decrease. Strict dominance propagates the strict increase forever, contradicting Fourier decay. No assumed cutoff in repeat number or guessed truncation is involved.

**Lean price.** The return comparisons use only rational interval operations on $r^2,A/\omega^2,r/\omega^2,(A^2-1)/\omega^4$ and leading minors of size at most six. For the five required boxes the respective determinant depths are $2,6,0,4,4$, with 21 diagonal evaluations through the five prescribed cutoffs. The demanding new work is the coverage of the boxes, including four full-speed Sturm counts and nine lifts, and the half-speed eliminants, exact isolation, denominator signs and interval transfers above. One also needs a frame-change lemma, fixed axis of the cell rotation, Fourier uniqueness, integration by parts and tail monotonicity. One can verify rational brackets and rational interval Horner evaluations directly, without implementing floating arithmetic or redoing the historic spatial integrations. The accepted closed-axis proof merges the moving part of 29 into 30. After all motion fails it still uses 23K and 08. This larger proof burden is why I recommend the local ending.
