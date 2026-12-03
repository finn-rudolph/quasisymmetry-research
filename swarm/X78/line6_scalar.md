# The frozen level-six scalar derivative on position sections

On the open chart of [the position-section generator](line_ideal.py), set `need_h5=True` to request the row `Dh5`. The same row is available with `--extra Dh5`. All differentiations take place along the ambient level-four Bishop flow before imposing the position section. The lower recovered profiles and the chosen quartic profile are held fixed during differentiation.

Write $A=(1,a)$, $B=(1,b)$, $t=b-a$, $\alpha=Da/t$, $\beta=Db/t$, and $q_j=N(A^{4-j},B^j)$. The three value rows $W^6_{j,4-j}[0]$ supply $q_1,q_2,q_3$. More explicitly, $q_j$ is the residual with $N=0$, divided by $w_0 K^{4-j}\bar K^j/(j!(4-j)!)$. Let $q'_j$ be the first derivative of this normalized residual with the lower profiles frozen. The two outer first rows give

$$
q_0=q_1-\frac{q'_1-3\alpha(q_2-q_1)}{\beta},\qquad
q_4=q_3+\frac{q'_3-3\beta(q_3-q_2)}{\alpha}.
$$

Indeed $DA=\alpha(B-A)$ and $DB=\beta(B-A)$. Changing basis by $e_F=(bA-aB)/t$, $e_G=(B-A)/t$ recovers all five coordinate coefficients of $N$. Their common cleared denominator is $\Delta^m\alpha\beta$, where $\Delta$ is the cubic recovery determinant and $m$ the maximum total number of cubic-recovery numerator factors in any mixed quartic row. Both slope derivatives and $\Delta$ are units on the guard.

Let $T=H^6_{23}|_{h_{FFFFF}=0}$ evaluated at the recovered $N$. In $H^6_{23}$ the coefficient of $h_{FFFFF}$ is $C=-K^3\bar K^2/12$. Solving the zeroth row gives $h_{FFFFF}=-T/C$. Its first frozen residual therefore equals

$$
H^6_{23}[1]=D_{\rm frozen} T-
\left(3\frac{DK}{K}+2\frac{D\bar K}{\bar K}\right)T.
$$

The [implementation](line6_scalar.py) clears the shared power of $\Delta$ and the single factor $\alpha\beta$ before adding the raw terms, then discards only factors invertible on the guard and normalizes the result to be monic. This is a numerator for the raw scalar at arbitrary guarded points. Together with $G,\Psi,N_u,N_v$ it cuts out the entire level-six first-derivative locus of the recovered profiles on the section. The equivalence follows by differentiating the five invertible quartic recovery identities on $G=0$ and then differentiating the scalar recovery identity. [Derivatives of the recovery identities](proj6_modular.md)

The [audit](line6_scalar_audit.py) compares all five coordinate quartic coefficients and the unfactored raw scalar with independent linear solves against the original Bishop residual tables. The product-section balance uses the fixed unit $c$ and the equation $cd=S$. [Audit transcript](line6_scalar_audit.txt)

For the four points on $G=0$ in the witness table, the raw scalar is $5,6,3,11$ in characteristics $13,17,13,17$, respectively. The final two points have $\Psi=0$. At the production-profile sample off $G$ in characteristic 65537, both calculations give 6214. On that product section $t=7633,cd=19488$, the monic numerator has 6,354 monomials and degree 26 in $(a,u,v,e,c)$. Multiplying by $c^{-10}$ and expressing negative powers of $c$ in terms of $d$ gives degree 16, with multidegrees $(15,10,10,7,7,4)$ in $(a,c,d,u,v,e)$. [All five raw comparisons and degree checks](line6_scalar_audit.txt)

## The original SL37 affine pencil

With the actual SL37 tuple and seed at $p=65537$, the guarded monic numerator of $H^6_{23}[1]$ has total degree 29 and 13,512 monomials. The middle consistency has degree 26 and 8,103 monomials. The additional undifferentiated combination $6i(KH^6_{32}-\bar K H^6_{23})$, computed from the three mixed quartic values after setting the two free outer contractions to zero, has the same degree and size as the middle consistency. Their successive polynomial remainders by $X,L,U,V$ are proportional. [Pencil transcript](line6_harmonic.txt)

Two other simplifications were tested on that same pencil. Eliminating the quadratic spin coordinate with the nonzero first subresultant from $L$ produces four-variable numerators of degrees 37 through 50 and also requires handling the complementary pivot loci. Optimizing Laurent-unit shifts of the four velocity coordinates at the three marked position points, allowing each marked point in turn to be infinity, keeps the minimum summed degree of the seven original rows at 159 for shifts between −6 and 6. The tested substitutions did not reduce the maximum from 31. [Spin elimination](line6_quadratic.txt) and [position reparameterizations](line6_toric.txt)
