# Analytic continuation from one transverse QA torus of revolution

**CLAIM, internal proof.** In the [brief](BRIEF.md) suppose just the **set** underlying the transverse QA torus is invariant under rotations about a line. Assume finite transform (so $\iota\ne0$ by transversality). Then

* at irrational transform that rotation preserves the analytic field, with no shear assumption,
* at nonzero shear the same conclusion follows unless the transform is rational, $dp\ne0$ there and the scalar (1) is $k(k+1)$ for an integer $k\ge2$.

This covers locally constant pressure and isolated pressure critical levels at nonzero shear. It does not assume a rotational field on either side or a perturbative branch. In particular with $dp=0$ a transverse QA torus of revolution in the nonrotational analytic filling must have zero shear. The [resonant case](revolution.md) is excluded even at zero shear. The rational active-pressure alternative below is a necessary condition, with no existence claim. In a smooth field the conclusion outside the alternatives is flatness of the rotation defect.

## 1. The quantities on the torus

Use the physical rotation $R$ with period $2\pi$. By [the intrinsic transverse lemma](transverse.md), on this torus $R$ preserves $B$ and the strength. Also $R$ is parallel to the angular generator $K$ of QA. Their magnetic pairing cannot vanish. Otherwise $B$ would be everywhere meridional, with no finite slope in the marking by meridian and preferred longitude. Orient $R$ to equal $K$ by that lemma. In particular $|\nabla s|$ on this torus for any regular label is invariant under $R$, by the contravariant Boozer property.

Take Boozer coordinates $(s,\theta,\phi)$ with $s$ signed poloidal flux in units of $2\pi$ shifted to zero on the torus, choosing orientations so
$$
 dV=H\,ds\,d\theta\,d\phi,\quad H>0,\qquad
 B=H^{-1}D,\quad D=\partial_\theta+q(s)\partial_\phi,\qquad
 q=1/\iota .
$$
Here and below the signs of the angular marking are taken consistently with these formulas. One may reverse the meridional coordinate to have positive poloidal velocity. One constructs the angles smoothly in $s$ by period-normalizing the two independent closed forms on the leaves, the magnetic covector and the form obtained from magnetic flux by factoring out the label differential. Their periods have nonzero determinant by integration of the wedge product, giving a degree-one local diffeomorphism. Thus the angles agree on $S$ with the specified ones up to constants and any stated change of orientation. The poloidal flux label exists since the poloidal period of the contravariant field is nonzero. On $S=\{s=0\}$ the vector $R$ is $\partial_\phi$, $H_0=H|_0$ is rotational by $B=H^{-1}D$ and the invariant trace, and so is the two by two induced angular metric $G_0$. In full space $R$ need not be $\partial_\phi$ off $S$.

Put $P=p'(0)$ and $l=q'(0)$ with primes denoting $s$ derivatives. Let $\langle\cdot\rangle$ be the unweighted angular mean over both angles at $s=0$, $r=(-q(0),1)^t$, $e=(1,0)^t$, $M=H_0 G_0^{-1}$. Define
$$
 A=\langle r^t M r\rangle,\quad D_* =\langle H_0 r^t M e\rangle,
 \quad C=\langle H_0^2 e^t M e\rangle,\quad E=\langle H'_0\rangle .
$$
Here $H'_0=(\partial_s H)|_0$ at fixed Boozer angles. In particular $A>0$, $AC-D_*^2>0$. The scalar required at $l\ne0$ is
$$
 \boxed{\displaystyle
 \mathcal I=\frac{P(A E+D_* l)-P^2(AC-D_*^2)}{l^2}.}              \tag{1}
$$
The first term in the numerator has an extra $P D_* l$ compared with the irregular higher-order crossing in [X167, pressure (6)](../X167/pressure.md). We derive the formula for the actual rotation defect.

## 2. Exact equations off the torus

Here $P(s)=p'(s)$ except where its value at zero is explicitly used. Write
$$
 J=I B-P\partial_\phi,\qquad I=H J^\theta,\qquad D I=P\partial_\phi H.
 \tag{2}
$$
This is tangency, force balance and divergence of $J$. In contrast to the rotational ansatz, $I$ need not be a flux function. For the actual magnetic and label variations under rotation put
$$
 b=[R,B],\quad j=[R,J]=\operatorname{curl}b,\quad u=R s,\quad
 U=H b^s,\quad V^a=H b^a\ (a=\theta,\phi),\quad \beta=b^\flat,
 \quad W=H j^\theta-I V^\theta .
$$
The exact equations include
$$
 \begin{aligned}
 U&=-D u, & U'&=-\partial_a V^a,\\
 H j^s&=I U+P H\partial_\phi u,\qquad
 & H j^\phi&=I V^\phi+q W+P H V^\theta-H(Pu)' .                \tag{3}
 \end{aligned}
$$
Indeed $B u=-b^s$ and $J u=-j^s$. The last formula comes from the radial component of $j\times B+J\times b=\nabla(Pu)$. Taking the divergence of $j$ gives
$$
 D W=-I' U-(\partial_a I)V^a-P H'\partial_\phi u
                    +(\partial_\phi H)(Pu)'-P\partial_\phi(H V^\theta).
                                                                    \tag{4}
$$
The term containing $\partial_\phi H$ must be kept even though its value on $S$ vanishes, since $(Pu)'$ loses one radial order.

## 3. Leading order and the first derivative

If the bracket is not flat on $S$, let $b=s^k b_k+O(s^{k+1})$, $k\ge1$, with a coefficient not identically zero. Denote all Taylor coefficients by subscripts without factorials. Then $U=O(s^{k+1})$ by divergence. A leading nonzero coefficient of $u$ has zero azimuthal mean, since $R$ generates a periodic rotation and preserves the torus. More explicitly, in physical rotational normal coordinates $(x,y,\varphi)$ one has $R=\partial_\varphi$ and $s=c(y)x+O(x^2)$ with $c$ nowhere zero and independent of $\varphi$ by rotational spacing. Thus $u=O(s^2)$, and at any first nonzero degree the coefficient in $s$ is the physical derivative coefficient divided by $c$ to that degree. Restriction of the angular change to $S$ conjugates the same rotation without a speed change. The identical reasoning for $b=[R,B]$ gives zero azimuthal means of its leading components in the surface frame, as $b_k$ is tangent and the surface change of frame is equivariant.

Let $\Pi$ be projection onto modes in $\ker D_0$, the line average for rational $q(0)$ and the full mean for irrational $q(0)$. At irrational $q(0)$, $U=-D u=O(s^{k+1})$ implies $u=O(s^{k+1})$ by taking a first nonzero coefficient and using its zero mean. At $l\ne0$ the same argument up to resonant modes yields
$$
 u=O(s^k),\qquad D_0u_k=0.
$$
Indeed for a leading degree $d<k$, $D_0u_d=0$ and projecting the next degree gives $l\partial_\phi u_d=0$. These imply constancy, hence zero. This is valid for $d=k-1$ because $U_k=0$.

From the angular curl formulas
$H j^\theta=\partial_\phi\beta_s-\beta_\phi'$ and
$H j^\phi=\beta_\theta'-\partial_\theta\beta_s$, write $c=\beta_{\phi,k}$ and obtain
$$
 W_{k-1}=-k c,\qquad
 (\beta_\theta,\beta_\phi)_k^t=r c-P H_0 e\,u_k,\qquad
 V_k=M(r c-P H_0 e\,u_k).                                        \tag{5}
$$
In the formula for the angular vector the radial component is one order higher. Equation (4) at degree $k-1$ gives $D_0 c=0$. Also $c$ has zero azimuthal mean. At irrational $q(0)$ this already forces $c=u_k=0$, contradicting a nonzero $b_k$.

For rational $q(0)$ with $l\ne0$, compare the degree $k$ of the divergence equation in (3) with degree $k+1$ of $U=-D u$, and project. For any $Z$, $\Pi\partial_\theta Z=-q(0)\partial_\phi\Pi Z$. Multiplication by a function of $\theta$ alone before projecting a resonant function just multiplies it by that function's mean. After cancelling $\partial_\phi$ on the zero-mean resonant modes this gives
$$
 (k+1) l\,u_k=A c-P D_*\,u_k .                                   \tag{6}
$$
For $k=1$ we know $u_1=0$ by rotational spacing. Then $c=0$ as well, impossible. Thus $k\ge2$. In particular $j|_0=0$ and $J|_0$ is rotational because $R,J$ are tangent there. By (2) $I_0$ is then constant. Differentiating (2) once and projecting gives
$$
 P\partial_\phi\Pi H'_0=0.                                      \tag{7}
$$
If $P\ne0$ the projected derivative is just its constant mean $E$.

## 4. The exceptional index

Now project (4) at degree $k$. The $I$ terms vanish because $U=O(s^{k+1})$ and $I_0$ is constant. The term with $(Pu)'$ projects to $k P u_k\partial_\phi\Pi H'_0=0$ by (7). The term with $H'$ contributes $-P E\partial_\phi u_k$, including the case $P=0$. From $W_{k-1}=-k c$ and (5), cancelling $\partial_\phi$ again yields
$$
 (k l-P D_*) c=(P E-P^2 C)u_k .                                 \tag{8}
$$
Here $u_k$ cannot vanish identically by (6) and (5). Elimination between (6) and (8) gives
$$
 k(k+1) l^2=P(A E+D_* l)-P^2(AC-D_*^2),
$$
as stated. If there is no such integer, every jet of $[R,B]$ on $S$ vanishes. Analyticity of the field in space, including across the torus, makes the bracket zero throughout the connected filling. Analyticity of the coordinates or pressure profile in $s$ is not used.

## 5. Check of units and signs on a periodic cylinder

For $B=r h(r)e_\theta+f(r)e_z$ with positive $h,f$ use $s_r=r h$, $H=1/h$, $q=f/h$, $G_0=\operatorname{diag}(r^2,1)$, $p_r=-f f_r-2r h^2-r^2 h h_r$. Then
$$
 A=(1+q^2/r^2)/h,\quad D_*=-q/(h^2r^2),\quad C=1/(h^3r^2),
 \quad E=-h_r/(r h^3),\quad l=q_r/(r h).
$$
Thus (1) reduces to $2 (h/f)^2 p_r/(r f^2 ((h/f)_r)^2)$, the ratio in [X144, resonances (2)](../X144/resonances.md). The calculation here uses no cylindrical approximation in the torus theorem. It does not settle whether the exceptional integer cases continue analytically all the way to a magnetic axis.

[Symbolic coordinate check](indicial.py), [output](indicial.txt). Reproduce from the root with
`SW_MEM_GB=1 swarm/sw run X170 swarm/X170/indicial.py`. The identities checked are the three force slots from (3), the divergence in (2) and (4), elimination between (6) and (8), and the cylindrical expression. These are internal algebra checks.
