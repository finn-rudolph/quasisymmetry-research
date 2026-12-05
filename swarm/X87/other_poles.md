# Fast speed, divergent spin and the signed-chart checks

Write \(t=1/k,\ h=t^2,\ x=-\sigma,\ l=k'/(\nu k),\ z=(\tau-I_2)/\nu\). A dot denotes \(D_s/\nu\) and \(E=k\,d/dk=-t\,d/dt\). The calculations concern algebraic axis orbits on the particular pressure branch. [Earlier three-type table](poles.md)

## Fast speed and bounded tilt

Assume \(L=tl\to J/(2\nu)\) with \(J^2=-1\), and \(x,z\) bounded. In this section \(J\) specifies the **speed** residue. Put \(X_0=x(0),Z_0=z(0)\). The arclength \(s\) extends analytically at the place on the compact normalization of the axis orbit. Both \(t\) and \(s-s_0\) are uniformizers there and
\[
 s-s_0=2Jt+O(t^2),\qquad k=\frac{2J}{s-s_0}+O(1).
\]
This assumes the stated pole type. The proof uses levels through 4 and does not assume real residues.

After multiplying each polynomial Euler row by the least power of \(t\) making it regular, its constant and linear terms depend only on its monomials of highest weight. Give \(k\) and each \(E^jl\) weight one, \(k^{-1}\) weight minus one, and the tilt, spin jets and constants weight zero. For a perturbation of degree \(d\) in \(L,z\), the perturbations in the normalized Euler jets are \((1-d)^j L_d\) and \((-d)^j Z_d\). In Riccati the exact equation is \(-Lt\,x_t=t(1+x^2+t^4+2t^2z)\).

Use \(C_r\), the symmetric part of the signed \(C_{32}\) row after \(Q_2\) has been imposed and its denominator cleared. Both signed denominators have leading term \(l\), so both are units after multiplication by \(t\). The constant residues of \(Q_2,C_r\) vanish. The weight of \(Q_2\) is four, and its first variation in \((X_d,L_d,Z_d)\) is
\[
 \big(0,\ -J\nu(d-2)(d-1)/3,\ 0\big).
\]
The corresponding weight of \(C_r\) is seven and its row is
\[
 \left(0,\ -\frac{Z_0(d-2)(d^2-8d+4)}{32\nu},\
              -\frac{Jd(d-3)(d-2)}{128\nu^2}\right).
\]
At a first nonintegral Puiseux exponent \(d>0\), every forcing term from earlier exponents has integer degree. Riccati first gives \(X_d=0\), then \(Q_2\) gives \(L_d=0\), and \(C_r\) gives \(Z_d=0\). This contradiction gives integer Laurent series for all three state functions. Algebraicity gives convergence. The function field they generate with \(k\), including their arclength derivatives, has integer \(t\)-valuation and contains \(t\), which makes the place unramified over \(t=0\). Finally \(D_s t=-\nu L\) is a unit. Integrating its reciprocal proves the arclength formula. [Exact indicial rows](fast_indicial.py) · [Output](fast_indicial.txt) · [Second recurrence on the signed rows](reduced_m23.txt)

One resonant compatibility already relates the pressure data to the local speed jet. Set \(K=b_{02}-2b_{20}-\mathrm{pp}/2\) and \(L_1=[t]L\). The \(t^2\) coefficient of \(t^4Q_2\), multiplied by \(-6/\nu^2\), is
\[
 (8-4X_0^2)K-12b_{11}X_0+12b_{20}-4L_1^2-18L_1X_0
        +6\mathrm{pp}-12X_0^2-1 .
\]
The indicated coefficient must vanish. The generator retains the two speed resonances at \(d=1,2\), the spin resonances at \(d=2,3\), and all profile parameters. Its table through normalized order seven includes every raw row through physical level 5 and both signed lower combinations. The degrees reported for different rows use their own leading powers of \(k\). Reproduce with the command below. The transcript includes the SHA-256 of the generated JSON. The remaining compatibility equations have not been eliminated. [Jet pullback](euler_pullback.py) · [Generator](fast_pole.py) · [Table degrees, resonance and hash](fast_pole.txt)

~~~sh
swarm/sw run X87 swarm/X87/fast_pole.py 7 --order 4
~~~

## Bounded speed and divergent spin

Assume \(x,l\) bounded and \(z\) divergent with \(z=O(k)\). Put \(w=1/(z+h)\), \(U=(z+h)/k\), \(G=(l+x)^2+(z+h)^2\), and \(H_j=\dot{}^jG/G\). These \(H_j\) are bounded on an algebraic orbit because \(\dot{}=lE\) preserves the valuation and the leading term of \(G\) is \((z+h)^2\). Differentiating \(G\) expresses \(\dot w/w\) and \(\dot U/U\) using \(H_1,x,l,\dot l,w\). In the resulting variables the exact \(3hQ_2/(2\nu^2)\) is polynomial, contains no \(\ddot l\), and the coefficient of \(\dot l\) is
\[
 1+2\nu^2U^4w^3\{1+w^2(x+l)^2\}.
\]
This is a unit even when \(U(0)=0\). At the pole \(x(0)=J,\ J^2=-1\), by Riccati. Write \(Y=l(0)\), \(U_0=U(0)\). For \(U_0\ne0\), \(H_1(0)=2Y,\ H_2(0)=4Y^2\). At \(U_0=0\), the terms with \(H_j\) have zero residue. In either case \(Q_2\) gives
\[
 b_{02}-b_{20}-\tfrac12+JY-Jb_{11}+(4JY-1)\nu^2 U_0^2=0 .
\]
This derives the earlier edge relation in regular coordinates and supplies a speed equation to use at subsequent orders. The levels 5–6 exclusion in this chart remains open. [Exact speed equation](spin_edge.py) · [Output](spin_edge.txt)

## Unbounded tilt and independent row calculations

The previous signed-chart calculation uses \(R=l+x+J(z+h)\), \(q=l+x-J(z+h)\), \(G=qR\), and \(s_\ast=x-Jh\). For this continuation M23's recurrence rebuilt the original \(Q_2\) in \((k,s_\ast,R,G)\), solved it anew for \(\ddot G\) with separant \(4\nu^4/3\), and reconstructed \(C_{32},Q_3\). It used the original Riccati equation for the derivative of \(s_\ast\). Complete coefficient comparisons hold for \(Q_2,C_{32},Q_3,\Xi,W_p,H\), including all profile offsets. Evaluating the two signed substitutions on \(R^3C_{32}\) also reproduces both full polynomials \(C_r,C_i\) on the ordinary Euler chart. The second recurrence uses the same polynomial ring for arithmetic. [Code](reduced_m23.py) · [Coefficient counts and checks](reduced_m23.txt)

For \(x\sim aYk^a,\ l\sim Yk^a,\ a>1\), take the signed edge \(R\sim 2(a+1)Yk^a\), \(q\sim Zk^{2-a}\), with \(U=YZ\nu^2\). Use \(K=2b_{02}-4b_{20}-\mathrm{pp}\) in this paragraph. Each monomial of the M23 rows has weight \(c+ma\). A separate evaluator certifies its maximality at the endpoints of each interval and along the unbounded ray. At \(a>2\), the augmented determinant of \(Q_2,C_{32},W_p\) in \((K,U,1)\) is
\[
 \frac{J}{2}a^4(a+1)^2(a+2)(185a^3+378a^2+216a+32).
\]
It never vanishes there. At \(1<a<2\) the \(H\) row on the exact small-quadrupole edge gives \(5K b_{11}+12b_{11}b_{20}+6b_{11}\mathrm{pp}-4c_{03}+4c_{21}=0\).

For \(a=1\), write \(R\sim \theta Yk,\ G/k^2\to\theta(4-\theta)Y^2\), allowing a vanishing \(G/k^2\). The tied \(Q_2\) gives \(K=6-20Y^2\nu^2\theta(\theta-4)\). Substitution in \(C_{32}\) gives
\[
 (\theta-2)\{32Y^2\nu^2\theta(\theta-4)+58\}=0.
\]
Thus either \(\theta=2\) or \(K=169/4\). In particular \(\theta=4\) cannot solve these two equations. These are lower-order restrictions. The surviving \(a\le2\) sectors still need higher-level obstructions. [Separate M23 face evaluation](reduced_pole_faces.py) · [Exact determinant and factors](reduced_pole_faces.txt)
