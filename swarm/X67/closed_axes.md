# Closed elliptic axes of the flow before imposing constancy of \(\Xi_4\)

For every sufficiently large integer \(N\) there are real analytic embedded axes in \(\mathbb R^3\) with \(N\) field periods, normalized vacuum data, \(W_0=6,\ h_F=-3/4\), and \(Q\) nowhere zero. They solve equations (I) and (II) of M126 Proposition 7.1 everywhere. Equivalently they satisfy level two, all of level three, and all the \(W\) equations of level four. The remaining scalar \(\Xi_4\) is nonconstant. They satisfy the pointwise lower bound \(h_{FFF}\geq\Xi_4^{\min}\) for a suitable single profile constant. This gives a counterexample to using that bound in place of the last equality, even with exact Euclidean closure and regular finite \(W\).

## The quotient and its reversible shooting problem

Write \(k=\kappa>0,\ w=W_0/4,\ a=g/K=p+iw/k^2\). In the Frenet gauge put \(q=c+id=Qe^{-2i\Theta}\), \(q_1=m+in=Q'e^{-2i\Theta}\), and \(J=\Im(\bar Q Q'')\), where \(\Theta'=\tau\). The seven real coordinates are \(k,p,c,d,m,n,J\). For \(q\ne0\) equations (I),(II) give the analytic vector field of M126. In these coordinates its right side is
\[
\begin{split}
k'&=k(p-2c),\qquad p'=\Re\{h_F-a^2-2(\bar a-a)q\},\qquad \tau=w/k^2-2d,\\
q'&=q_1-2i\tau q,\qquad q_1'=q_2-2i\tau q_1,\qquad
J'=\Im(\bar q_1q_2)+\Im(\bar Q Q''').
\end{split}
\]
Here \(q_2=Q''e^{-2i\Theta}\) and the last scalar are the rational functions supplied by (I),(II). To evaluate them one may choose the Bishop axes aligned with the Frenet frame at the evaluation point, giving \(K=k,\ g=ka,\ Q=q,\ Q'=q_1\).

Set \(\omega_F=\omega_G=\ell_{FG}=0\). Time reversal fixes \(k,d,m\) and negates \(p,c,n,J\). This follows from M126 Lemma 7.1 or directly from the two equations and the aligned-frame formulas. Carry \(h_{FF},\ell_{FF}\) as constant even coordinates. Write \(Y=(k,d,m,h_{FF},\ell_{FF})\) and \(Z=(p,c,n,J)\). Start at \(Z=0,\ k=1\). For a positive half-period \(H\) impose \(Z(H)=0\). Uniqueness and reversal then make the solution \(2H\)-periodic, with \(k,\tau,\Xi_4\) even about both endpoints.

Let \(\ell=\ell_{GG}\) be a variable parameter. On the helical equilibrium line take \(k=\tau=1,\ d=1/4,\ m=-1/2,\ w=3/2,\ h_F=-3/4\). The other constants \(h_{FF},\ell_{FF}\) are set by stationarity, with \(h_{FF}=-111/16\) and \(\ell_{FF}\) affine in \(\ell\). At
\[
\ell_*=-119693/11808,\qquad \ell_{FF}=10469/5248
\]
the linearized flow with augmented constants is \(\dot Y=A Z,\ \dot Z=B Y\) for perturbations about the equilibrium. The following are exact rational identities. The matrices, verification script and its output are in [closed_flow.py](closed_flow.py) and [closed_flow.txt](closed_flow.txt). The check uses X64's exact export of M126 Proposition 7.1. The unreduced symmetric Fourier check is in [resonant_symbol.py](resonant_symbol.py) and [resonant_symbol.txt](resonant_symbol.txt).
\[
\det(zI-BA)=\frac{z}{256}
 (256z^3-16336z^2+52440z+531351+(-3456z+28512)\ell).
\]
At \(\ell_*\) this becomes \(z(z+2)(2624z^2-172692z+1241973)/2624\). The root \(-2\) is simple and its derivative with respect to \(\ell\) is nonzero, since \(\partial_\ell\det(-2I-BA)=-1107/4\). There are no other negative roots. On the four allowed initial variations \(E=\{\delta k(0)=0\}\subset\mathbb R^5\), \(\det B|_E=9/32\). A cosine eigenvector \(ABv=-2v\) is
\[
v=(41/13,-67/104,1,0,0).
\]
Its curvature and torsion amplitudes \(v_k,v_\tau\) satisfy \(k v_\tau-\tau v_k=-589/52\). Its \(\Xi_4\) amplitude is \(-110912365/136448\).

## Closing the screw displacement

Integrate the Frenet and position equations from fixed initial position and frame. Let \(n(s)\) be the principal normal. Define
\[
C=(\gamma(H)-\gamma(0))\mathbin{\cdot}(n(0)\times n(H)).
\]
For the helix, put \(\sigma=\sqrt{k^2+\tau^2}=\sqrt2\), \(e_D=(\tau T(0)+k b(0))/\sigma\) and \(H_0=\pi/\sigma\), where \(b\) is the binormal. The normal rotates about \(e_D\) with angular speed \(\sigma\), and \(e_D\cdot T=\tau/\sigma\). At \(H_0\), \(n(H_0)=-n(0)\), \(C=0\), and \(\partial_H C=-\tau H_0\ne0\). The analytic implicit function theorem solves \(C=0\) for \(H\) as a function of the starting data and \(\ell\). On the helical equilibrium line \(H=H_0\).

Let \(F(x,\ell)=Z(H)\) with this choice of \(H\), where \(x\in E\) is the difference from the helical starting data at the same \(\ell\). Then \(F(0,\ell)=0\). At \(x=0\) its linearization in \(x\) is
\[
D_x F=f(BA) B|_E,\qquad
 f(z)=\sum_{j\ge0}\frac{H_0^{2j+1} z^j}{(2j+1)!}.
\]
This follows by solving the constant variational equation with initial odd coordinates zero. The derivative of \(H\) drops out since the helical field is stationary in the quotient. The zeros of \(f\) are \(-j^2\sigma^2,\ j=1,2,\ldots\), all simple, and \(f(0)=H_0\). Thus \(D_xF\) has rank three at \(\ell_*\) and its determinant has a simple zero as a function of \(\ell\).

For clarity, these hypotheses give an analytic branch of actual periodic solutions. Split \(x=t u+y\), where \(u\) spans \(\ker D_xF\), and choose a complementary space for \(y\). Project onto the three-dimensional range and solve for \(y(t,\ell)\). The remaining scalar \(g(t,\ell)\) is divisible by \(t\), since the helical solutions have \(x=0\). At \(t=0,\ell=\ell_*\), its quotient has nonzero \(\ell\)-derivative. Indeed after elimination \(g_t(0,\ell)\) is the Schur complement of the invertible three-by-three block, and the determinant has a simple zero. Solving \(g/t=0\) gives the branch. Its state variation along a half-period has a nonzero multiple of \(v\cos(\sigma s)\) and a static part. To see this, \(Bu\) belongs to the simple \(-2\) eigenspace of \(BA\), is nonzero by invertibility on \(E\), and one may subtract a multiple of \(v\) from \(u\) to obtain a vector in \(\ker B\). Changing \(\ell\) along the trivial branch contributes only a static variation.

The half-turns about the two lines \(\gamma(0)+\mathbb R n(0)\) and \(\gamma(H)+\mathbb R n(H)\) implement \(s\mapsto-s\) and \(s\mapsto2H-s\). They preserve curvature and torsion and match the oriented initial Frenet data after parameter reversal. Their product is the motion advancing the curve by one cell of length \(P=2H\).

Its rotational part has nonzero first variation. In spatial coordinates the linearized angular increment over the unperturbed cell is
\[
\int_0^{2H_0}\big(\delta\tau\, T+\delta k\, b\big)\,ds
   +\delta P\,\sigma e_D .
\]
This follows by differentiating the Frenet frame equation in its initial frame and conjugating the infinitesimal rotations into space. Static perturbations and the period correction contribute only along \(e_D\). Put \(e_\perp=(k T(0)-\tau b(0))/\sigma\). The parts of \(T,b\) perpendicular to \(e_D\) rotate at speed \(\sigma\), with respective cosine coefficients \(k e_\perp/\sigma,-\tau e_\perp/\sigma\). Hence the transverse angular increment from the normalized cosine mode is \(H_0(kv_\tau-\tau v_k)e_\perp/\sigma\ne0\).

For small nonzero \(t\) the two normal lines are consequently nonparallel. By \(C=0\) they intersect. The cell motion is a pure rotation of nonzero angle tending to zero linearly with \(t\). On one side its positive angle is locally invertible, as follows by taking the norm of the rotation logarithm divided by \(t\). Set the angle equal to \(2\pi/N\). The \(N\)-th power of the cell motion is the identity, including its translation.

The resulting closed curves are embedded. Let the initial position be zero, let \(D_t=\gamma(P)\), and let \(c_t\) be the closest point of the cell's rotation axis to zero. Then
\[
|c_t|=\frac{|D_t|}{2\sin(\pi/N)},\qquad
D_t\longrightarrow (2H_0\tau/\sigma)e_D\ne0.
\]
The first cell has bounded length. The unit vector of increasing azimuth about the rotation axis converges uniformly on that cell, with orientation chosen in the direction of the cell advance, to \(e_D\). Indeed the azimuthal tangent at the starting point differs by an angle \(\pi/N\) from the unit chord \(D_t/|D_t|\), and varies by \(O(1/|c_t|)\) over the cell. The unperturbed tangent has strictly positive component \(\tau/\sigma\) along \(e_D\), uniformly on the cell. Azimuth thus increases strictly and its change is \(2\pi/N\), since its absolute change is bounded by \(P/(|c_t|-P)\) and the two endpoints differ by the cell rotation. The full curve winds once with increasing azimuth. Each azimuth meets it once.

## Vacuum realization and the remaining scalar

On the branch \(\Xi_4\) has the nonzero cosine amplitude displayed above after a choice of branch parameter, so it is nonconstant for every sufficiently small nonzero parameter. Also \(q\) stays away from zero uniformly on each cell and hence on the closed axis. Choose \(h_{FFF}\) at least \(\max\Xi_4^{\min}\) on the compact axis to meet the one-sided square bound. All the profile constants remain bounded as \(N\) increases if this choice is made at the maximum. The field period grows into a globally closed curve of length \(2NH\) while the local curvature and torsion converge to those of the control helix.

These are jets of genuine Euclidean harmonic potentials on the closed tubes. Prescribe the aligned quadrupole from the flow and the sextupole and octupole from the harmonic parts of the two \(W\) equations. They are analytic and periodic in the Frenet frame. To realize them, write \(\chi=s+f\) in analytic Frenet coordinates \((s,x,y)\). The Cauchy surface \(y=0\) is noncharacteristic for the Laplacian. Prescribe polynomial-in-\(x\) data \(f(s,x,0)\) and \(f_y(s,x,0)\), starting at transverse degree two for \(f\). At each degree \(j=2,3,4\) the freely harmonic part is \(\Re(c_j(x-iy)^j)\). Its two Cauchy coefficients are \(\Re c_j\) and \(j\Im c_j\). The Laplace recursion determines the contributions from lower degrees. This assigns the desired multipoles successively. Analytic Cauchy existence and uniqueness glue the periodic data on a thinner tube, with \(\chi-s\) single-valued. The field \(\nabla\chi\) is tangent and unit on the axis. Profile jets may be realized by choosing \(\log|w(F,G)|\) with the stated Taylor coefficients and integrating \(\partial_G(h/w)=-\partial_F(G/w)\) from \(G=0\), prescribing the pure \(F\) derivatives there. A constant \(h_{FFF}\) cannot fit \(\Xi_4\) everywhere. The construction establishes no exact QS germ.
