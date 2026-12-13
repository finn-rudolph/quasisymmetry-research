# M178 referee report · Spatial closure for periodic curvature and torsion

Reviewed the repository lane at `f7c3d55` against [the brief](BRIEF.md), [R22 §8.1](../../rounds/R22/strategy/strategy.tex#L441)
and [Question 1](../../OPEN_QUESTIONS.md#L25). No independent-lane dictionary or cluster job applies.

**Verdict on the brief.** The motion computation and the required numerical controls pass. Use it for
well-resolved inputs, with explicit checks on resolution and on both residuals. I reject the general
rigorous input bound and the unqualified search and repetition guarantees. I certified the reported ranks
at the three exact X31 roots using just six Fourier columns. This is a geometry result. R22's pressure
question remains open.

## Important

- **Do not use `closed` or `repetitions_to_close()` as an automatic acceptance filter.** A smooth positive
  example below gets `closed=True` with actual frame error \(3.54\,10^{-5}\) and estimated budget
  \(1.16\,10^{-13}\). Even a large independent disagreement can currently produce a pass.
- Keep the identity branch and handle half-turns with local signed coordinates. Correct the input bound
  before treating any part of the budget as rigorous. No accepted graph fact needs retraction. In particular
  X31 certified nearby roots, while its stored decimal approximations have tiny nonzero drift if used literally.

## Verdicts

Grades below distinguish exact statements from reproduction of numerical experiments. **ACCEPTED
(numerical)** grades the stated finite observation only. Extending it to a mathematical guarantee needs
error enclosures or an analytic argument. Each rejected generalization has its correction below.

1. **Interface and integration** ([closure.py](closure.py) 1–145, 184–252, 288–459, 476–553,
   [example.py](example.py), [test_closure.py](test_closure.py)). **ACCEPTED** for the equations,
   conventions and numerical implementation on the controls. Smooth real \(k>0,\tau_f\), positive speed,
   specified start and duration, no symmetry assumption. With \(g=1\) the duration is arclength.
   With \(\phi=2\pi s/P\), take \(g=P/(2\pi)\), duration \(2\pi n\) and \(L=nP\). Taking \(P=L\)
   gives the single full-circuit convention. The columns are \((T,N,B_f)\) in the initial frame,
   a cyclic change from [X28](../X28/vacuum_reduction.md#L243), whose \(g\) is constant.
   Both returns are needed for smooth periodic continuation. Angle by skew norm **and trace** catches
   a half-turn. I checked the block solve, chronological composition, quadratures, adaptive check, scalar
   and batched evaluation, sampling, interpolation and both precision paths. All 19 tests passed.
   The cross-check in `closure` shares the skew generator. The independent checks below avoid it.
2. **M23 controls** (`result.md` 65–78, [x31_axes.py](x31_axes.py), `runs/x31_axes.*`).
   **ACCEPTED (numerical)** for all six integrations and the 40-digit refinements. For the three
   [X31 inputs](../X31/runs/closure_mp.json) in order \(\rho=0,1/5,2/5\), \(P=\pi/\nu\),
   the one-cell distances are \(2.744950,2.619383,2.452684\). Both returns fail, angle \(2\pi/3\)
   to \(10^{-13}\), pitch consistent with zero. At \(3P\) both pass, \(|d|/L,\theta<3\,10^{-15}\)
   in my float replay and respectively below \(4.1\,10^{-32},2.7\,10^{-31}\) in the final 40-digit
   integration. The changes from 72 to 144 steps are of order \(10^{-23}\), so those tiny residuals
   alone do not establish 31 correct digits. The Bishop comparison agrees to the quoted rounding
   (both differences below \(2.5\,10^{-15}\)). I checked the Taylor recurrence in
   [X31's integrator](../X31/closure_mp.py), its length rescaling and the final normal reconstructed
   from the curvature vector. The initial columns there are \((e_3,e_1,e_2)\), so the left multiplication
   by \(Q^\top\) is correct. **ACCEPTED (exact)** for the corresponding roots by
   [X31's two half-turns](../X31/closure_proof.md) and existing fact `e9ddaa30`.
3. **Helix, circle, planar converse and pilot** (`result.md` 79–90, `test_closure.py` 29–132,
   [brief/pilot.py](brief/pilot.py), [precision.py](precision.py), `runs/precision.*`).
   **ACCEPTED** analytically and as numerical controls, with the normalization correction below.
   For constant \(k>0,\tau\), \(w=\sqrt{k^2+\tau^2}\), let \(a=(\tau,0,k)/w,\ b=(k,0,-\tau)/w\).
   The tangent is \((\tau a+k(b\cos ws+N_0\sin ws))/w\), by differentiation. Thus \(a\cdot d=\tau L/w\)
   and one full turn has \(M=I,d=2\pi\tau a/w^2\). For \(\tau\ne0\) no length closes. For \(\tau=0\)
   the circle closes at full turns. Independent vector checks on all 15 helix cases gave maximum
   \(\|\Delta d\|/L<4.5\,10^{-15}\), \(\|\Delta M\|_F<6\,10^{-14}\).
   On the planar control \(g>0,\ kg=1\), so \(T=(\cos t,\sin t,0)\). The displacement is
   \(2i-(5/9)(18i/5)=0\) by integrating the frequencies \(1,1/3,5/3\). \(L=3\pi\),
   \(M=\operatorname{diag}(-1,-1,1)\). The two-cell circuit returns, already with a repeated point
   at its midpoint. The pilot, half-turn checks, pitch sign cases and precision tables reproduce.
4. **General inputs** (`result.md` 91–97, `test_closure.py` 207–292).
   **ACCEPTED** for both exact decimal Fourier curves and **ACCEPTED (numerical)** for the
   sampled agreement, partial endpoints and extrema at the stated scale. The first curve has
   \(k\) near \(0.01667\) and \(\tau\) near \(-103.53\) at the dips, by local refinement.
   The second rotates about the vertical axis by \(2\pi/3\) per cell by inspection of its modes.
   Exact regularity and symmetry checks are below. Also checked a new arc starting at \(-0.75\)
   with nonconstant speed against Cartesian subtraction and \(F_0^\top F_1\), both errors below
   \(8\,10^{-15}\) (normalized position and Frobenius frame).
5. **Refinement, precision and interpolation** (`result.md` 21–23, 44–61, 98–118,
   `test_closure.py` 153–205, 320–336, [gray_zone.py](gray_zone.py), `runs/gray_zone.*`).
   **ACCEPTED (numerical)** for the sample and step counts, the \(400s\) oscillatory test, the
   explicit \(4\to8\) unfinished test, the sign-changing input warning, and the 15-digit length effect.
   The \(24\)- versus \(256\)-sample experiment is for \(\rho=0\) only. The tail is a diagnostic.
   For \(\rho=1/5\) and relative \(A\) shifts \(10^{-9},10^{-10},10^{-12},10^{-13}\) the reported
   float behavior reproduces, including the pass on the last one. At \(10^{-9}\) the larger declared
   relative uncertainty \(10^{-8}\) covers the shift. Indeed for \(H=k^2\), \(B=\sqrt{A^2-1}\),
   \(|\partial_{\log A}\log H|\le A/B\) by the endpoint values at \(\cos(2\nu s)=\pm1\).
   For torsion multiply by \(1/(1-\rho H)\). The resulting bound stays below 5 over this shift.
   **ACCEPTED (exact for the specified decimals)** for nonzero drift on these four shifts by my
   independent interval check. **Rejected** as a general bound or guaranteed decision procedure.
6. **Projection and scaling** ([projection_probe.py](projection_probe.py), `runs/projection_probe.txt`,
   `NOTES.md` 40–41). **ACCEPTED (numerical)** that per-step polar projection did not improve the
   measured position and angular errors on those three examples. **CLAIM** for any scaling law
   \(u\sqrt N\), \(Nu\), or universal conservatism factor. Three cases, repeated identical steps
   and one precision do not establish an error model. A controlled sweep or bounds would be needed.
7. **Powers, rank and search** (`result.md` 9–20, 119–145, `closure.py` 14–16, 150–181,
   255–285, 353–375, 462–473). **ACCEPTED** for the exact power criterion and fixed-speed variation,
   and for the rank/codimension statements under the precise hypotheses below. **Rejected** for
   unconditional rank two, global smoothness, the order-only converse and the numerical repetition
   guarantee. **ACCEPTED (numerical)** for [jacobian_rank.py](jacobian_rank.py) and `runs/jacobian_rank.*`.
   The central differences test two columns per endpoint. My directly differentiated ODE checks
   all 26 columns, including the one-period endpoint. The three-period leading singular values with
   cell-periodic modes are \(11.69\)–\(12.44\) and \(7.76\)–\(10.26\), the others below \(2\,10^{-14}\)
   in the lane replay. The twist/slide subspace discrepancy is below \(4.1\,10^{-15}\) and the least
   singular value with full-period modes exceeds 2.58. **ACCEPTED (exact)** ranks two and six at
   the actual roots by the additional minor certificate below.

## Independent derivations

### One cell, its powers and the differential

Write \(P\) for a common **arclength** period of \(k>0,\tau\), \(F=(T,N,B_f)\), \(d=X(P)\), \(M=F(P)\) with
\(X(0)=0,F(0)=I\). For a different parameter all three functions \(g=ds/dt>0,k,\tau\) must repeat for this
application, and \(P=\int g\,dt\) on the cell. Uniqueness for the moving frame gives
\(F(s+P)=MF(s)\), \(X(s+P)=d+MX(s)\). The motion \(G=(M,d)\) changes by conjugation on moving the start.
After \(n\) cells the rotation is \(M^n\) and the displacement is \(\sum_{j=0}^{n-1}M^jd\).
For \(M=I\) this is \(nd\). Otherwise decompose \(d=ha+d_\perp\) along the rotation axis direction \(a\).
On the perpendicular plane \(I-M\) is invertible, so the transverse sum is
\((I-M^n)(I-M)^{-1}d_\perp\) on that plane. Hence the exact criterion is

- \(M=I\) and \(d=0\), or
- \(M\ne I\), \(h=0\) and \(n\theta\in 2\pi\mathbb Z\).

At \(\pi\) only \(|h|\) is intrinsic. A change of origin adds an element of \(\operatorname{im}(I-M)\)
to \(d\), preserving axial drift. Zero pitch and irrational angle fraction give a bounded nonclosing
trajectory because all iterates rotate the compact cell about one fixed line. If a least intrinsic
arclength period exists, smooth closure forces the closing length to be a multiple of it by periodicity
of the differentiated curve. For an arbitrary common period one gets the **repetitions of that period**.
Constant data need no least period. A nonzero axial displacement gives unbounded iterates, excluding
any closed extension independently of minimality. None of this asserts simplicity of a parametrization.

For fixed speed and endpoints, differentiate the angular velocity in the spatial frame. With
\([\varphi]_\times=\delta F F^\top\), the unvaried generators cancel from its derivative, giving
\(\varphi'=\delta\tau\,T+\delta k\,B_f=:U\) in arclength. Integrate \(\delta X'=\varphi\times T\) in
the opposite order to get
\[
 \varphi(P)=\int_0^P U\,ds,\qquad
 \delta d=\int_0^P U(s)\times(d-X(s))\,ds .
\]
These are the lane's rows, including on open arcs. For a speed variation add
\(\delta g\,F(\tau,0,k)^\top dt\) to \(U\,ds\) and the direct term \(\int T\,\delta g\,dt\) to
\(\delta d\). Varying the endpoint also contributes its ordinary endpoint derivative.

The single-cell map is onto at the differential level even for an open cell with arbitrary smooth
periodic variations of both inputs. Indeed any annihilating pair \(u,v\) gives
\(W(s)=u+(d-X(s))\times v\) perpendicular to \(T,B_f\), by testing bumps in the interior. Write
\(W=fN\). Then \(0=T\cdot W'=-kf\) forces \(W=0\), whence \(T\times v=0\) everywhere and \(v=u=0\)
as \(T\) is nonconstant. This extends the argument of [X67](../X67/endpoint_test.md#the-six-rows)
to the one-cell map needed here.

At \(G^q=1\), right translation of the derivative of the power map gives
\(\sum_{j=0}^{q-1}\operatorname{Ad}_{G}^{j}\) on \(\delta G G^{-1}\). This is \(q\) times the
projection onto the fixed subspace since \(\operatorname{Ad}_{G}^{q}=I\). For \(M\ne I\) put
the origin on the rotation line. The adjoint is now two copies of \(M\), leaving just the axial
angular and translational directions. Moving back gives the span of \((a,p\times a),(0,a)\)
for a point \(p\) of the line. Thus the rank is **exactly two** for unrestricted cell-periodic
variations and at most two on any restricted family. At \(G=1\) the power derivative is \(qI\)
and the unrestricted rank is **six**, including for \(q>1\).

For the nonlinear statement choose a continuous local lift of the rotation to a unit quaternion
\((u_0,u)\) near the target, with \(u\ne0\). The local equations
\(u_0-u_{0,*}=0,\ u\cdot d=0\) select the chosen nonzero angle and zero pitch, also at a half-turn.
They are independent by changing rotation about \(u\) and translating along \(u\). Other possible
angles for fixed \(q\) are discrete. Near the identity only the identity can solve \(G^q=1\).
The endpoint map depends smoothly on the inputs by the linear ODE (equivalently its locally uniformly
convergent iterated integral series with factorial denominators). Six smooth test directions making
the endpoint derivative invertible give local coordinates by the implicit function theorem, e.g. in
periodic \(C^r\) for finite \(r\), with the same finite corrections for smooth data. This proves
local codimension two or six under these freedoms. A physical search with constrained \(\tau\) or a
finite Fourier basis must check transversality separately.

### Independent transport and interval checks

[transport.py](review/transport.py) and [compare.py](review/compare.py) use different equations from both
M178 and X31. Write \(t=ws,\ H=A+\sqrt{A^2-1}\cos(2t),\ k=\sqrt H,\ \tau=J-w/H,\ \rho=J/w\).
For M23, \(w=\nu,J=I_2\). For the separate frequency-separated fourth-order point use
\(w=\omega,\rho=r\) from [X31 §1](../X31/pressure_new_family.md), where \(\nu=2\omega\).
Set \(\alpha^2=A+\sqrt{A^2-1}, a=\alpha/w,b=1/(\alpha w), c=a\cos t, z=b\sin t\).
Choose normals \(U,V\) with \(N=(cU-zV)/\sqrt{c^2+z^2}\). This angle has derivative
\(-ab/(c^2+z^2)=-1/H\). The remaining normal rotation is \(\rho\), so with initial
\((T,U,V)=I\), derivatives in \(t\) are
\[
 T'=cU-zV,\quad U'=-cT+\rho V,\quad V'=zT-\rho U,\quad X'=T/w .
\]
At either odd multiple of \(\pi\), \(F=(T,-U,-V)\). For the float comparison keep the same angle
function when varying the inputs. The two bending coefficients then change proportionally by
\(\delta k/k\), and the spin changes by \(\delta\tau/w\). Integrating the differentiated ODE
directly gives relative Frobenius differences below \(9\,10^{-15}\) from the lane's integral
Jacobian ([comparison](review/compare.txt)). This also predicts the old 15-digit length residuals
without the old code. To first order they are \(|\delta L|/L\) and
\(\sqrt{k(0)^2+\tau(0)^2}|\delta L|\), matching `runs/x31_axes_T15digits.*` to the printed digits.

**Enclosure.** I used Arb at 95 decimal digits. At each step of size \(h=\pi/n<1/10\) the code
checks a real initial component bound of 32. On the complex disk of radius \(1/2\), sine and
cosine have modulus below 2. The checked bounds \(a<9,b<6,|\rho|<1,1/w<7\) give maximum
absolute row sum below 30 for the component system. Integrating along radii bounds each
component by \(32e^{15}\). By Cauchy, the tail after degree \(m\) is at most
\(32e^{15}(2h)^{m+1}/(1-2h)\). The code forms the Taylor coefficients by convolution, divides
by the next degree, evaluates by Horner and inflates each entry by this bound at every step.
This uses the same tail principle as X31 with the generator and bounds above.

- [One-cell enclosures](review/transport.txt) use \(n=32,m=104\). For nonzero skew I obtain
  \(h_{\rm axial}\) by dotting \(d\) with the normalized axial vector of \(M-M^\top\).
  Angle comes independently from \(2\arcsin(\|M-I\|_F/\sqrt8)\). Cubing the motion for
  the unshifted **terminating decimals** \(A,\nu,I_2\) in X31's JSON gives every entry of
  \(d_3,M^3-I\) below \(10^{-45}\) in magnitude, but \(10^{-61}<|h_{\rm axial}|<10^{-58}\)
  on all three. These numbers should be treated as approximations to the certified roots.
- Multiplying the middle decimal \(A\) by \(1+\delta\), leaving \(\nu,I_2\) fixed, gives
  \(0.7844<|d_3|/(3P\delta)<0.7845,\ 2.2950<\theta_3/\delta<2.2951\)
  and \(|h_{\rm axial}|>\delta/10\) at each of the four positive shifts in verdict 5.
  At \(10^{-13}\) the normalized miss is \(7.8441335420\,10^{-14}\). Thus each shifted example
  misses on **every** repetition. These are geometric tests with no pressure compatibility asserted.
- As a negative control I also propagated [X31's entire fourth-order box](../X31/runs/pressure_fourth_candidate_cert.json)
  with \(w=\sqrt x\). The pitch lies in \(-1.82750330025\pm 2.1\,10^{-12}\) and both returns
  fail on one period, in agreement with [X31](../X31/fourth_complete_theorem.md) and `1c5c866f`.

### Exact finite rank at the certified roots

[minor.py](review/minor.py) uses the [X31 boxes](../X31/runs/closure_arb.json) of radius \(10^{-35}\)
in \(a,b\) around the printed centers, with exact \(\rho=0,1/5,2/5\), \(w=1/\sqrt{ab}\) and
\(A=(a/b+b/a)/2\). Use X31's existing existence and closure proof. At the root, \(L=3\pi/w\),
\(d_3=0\), so the columns are integrals of \((D,X\times D)\) in arclength where \(D=fB_f\)
or \(fT\) and \(f=1,\cos(2t/3),\sin(2t/3)\). I enclose the six columns with the preceding
transport (\(n=1024,m=16\), three cells) and a composite trapezoidal rule. The endpoint samples
agree at the root so summing left endpoints is equivalent.

Here are details for the quadrature radius. All derivatives in this paragraph are in \(t\).
The checked bounds include \(a<2.5,\ a/b<4,\ 1/w<1.3,\ L<12\). Put \(r=\rho-ab/(c^2+z^2)\).
Then \(|r|<4\), since \(0\le\rho<1/2\), and \(|r'|<16\) since
\(|(\log(c^2+z^2))'|\le a/b-b/a<4\) by \(2ab|\sin t\cos t|\le c^2+z^2\).
Thus \(|N'|\le 2.5+4,\ |B_f'|<4,\ |B_f''|\le16+4(2.5+4)=42\).
Also \(|T'|\le2.5,\ |T''|\le2.5+2.5(2.5+4)<42\) by differentiating
\(T'=\sqrt{c^2+z^2}N\). Hence \(|D|\le1, |D'|\le5, |D''|\le51\).
Closure gives \(|X|\le L/2<6\), and \(|X'|<1.3, |X''|<4\). Therefore
\(|(X\times D)''|<4+2(1.3)5+6(51)<330\).
The entrywise error after conversion to arclength is at most \(330Lh^2/12\), by integrating
the linear interpolation error on each panel.

For the resulting interval matrix \(J_*\) and a midpoint inverse \(Y\), the verified upper bounds
on \(\|YJ_*-I\|_\infty\) are \(0.079,0.272,0.035\) respectively ([log](review/minor.txt)).
All are below one. Thus even this six-column minor is invertible. In particular the two constant
columns are independent. They already attain the rank-two upper bound for one-cell-periodic
variations. Both spaces occur in the lane's degree-six bases. This proves the ranks at the roots
without using float singular-value cutoffs. The proof uses independent changes to \(k,\tau\) at
fixed \(L\) and imposes no linearized equilibrium rows.

### Asymmetric Fourier controls

For the exact decimal coefficients of `test_closure.py` 243–244 and 266,
[curves.py](review/curves.py) uses Laurent polynomials in \(z=e^{it}\) for \(x+iy,x-iy,h\)
scaled by 100. The three minors of the first two derivatives have gcd 1 after clearing negative
powers, proving regularity and positive curvature. For the two planar coordinates the polynomials
obtained by subtracting their values at \(z=1\) have gcd \(z-1\). Their leading coefficients
after clearing powers are unchanged if 1 is replaced by a generic parameter \(v\).
Thus the generic gcd has degree one (the Sylvester rank can only drop on specialization, and \(z-v\)
always divides both). Its monic linear coefficient recovers \(v\) rationally from the coordinates.
Any Euclidean symmetry therefore lifts to an invertible rational map of the parameter, of degree one
by multiplicativity of degrees. It preserves the pair of poles \(0,\infty\) and the unit circle,
so acts by phase shift or phase reversal. For the squared speed coefficients \(C_j\),
\(\Im(C_m^2\overline{C_{2m}})\ne0\) for \(m=1,3\) respectively ([exact output](review/curves.txt)).
This precludes reversal since after shifting to its fixed point all coefficients would be real.
Nonzero \(C_m\) limits phase shifts to multiples of \(2\pi/m\). The advertised rotations realize them.
The curves span space by the highest height mode and the independent planar coordinates, so no further
isometry fixes them pointwise.

## Errors and overstatements

1. **Accuracy and convergence** (`closure.py` 19–43, 325–330, 408–452, 528–552,
   `result.md` 49–61, 113–118, 156). Diagnostic budgets can badly underestimate errors. For
   \(s\in[0,2\pi],\tau=0,\ k=1+\exp[-D\sin^2((s-c)/2)]\), the frame angle is the integral of the
   exponential, numerically \(2\pi e^{-D/2}I_0(D/2)\). Directly, integrating on
   \(|s-c|\le2/\sqrt D\) modulo the period bounds it below by \(4/(e\sqrt D)\), and
   \(\sin(|s-c|/2)\ge |s-c|/\pi\) on the centered period bounds it above by
   \(\pi\sqrt{\pi/D}<\pi\) in both tests.
   - \(D=10^{10},c=1.234567\). Both methods miss the peak. True angle about \(3.545\,10^{-5}\),
     computed \(4.64\,10^{-16}\), frame budget \(1.16\,10^{-13}\), `closed=True`.
   - \(D=10^7,c=0\). DOP853 sees a \(0.001121\) rad disagreement. Adding this to the acceptance
     budget makes the test pass anyway. `closure_mp` can likewise report `returns` with a
     \(1.95\)-rad change on a deliberately coarse circle test. See [limits.py](review/limits.py)
     and [output](review/limits.txt) for these and the next examples.
   - Require a separate maximum admissible uncertainty and a resolution check tied to the data.
     With no input scale or derivative bounds, no finite set of samples rules out hidden peaks.
     The 4096 midpoint checks also miss the zero of \(1-\cos s\) at the seam. `Nmax` only applies
     after the second solve. `N0=Nmax=32` uses 64, and the automatic start is uncapped. Check
     before allocation. The stall rule at lines 427–429 can accept above `tol`. These flags describe
   the algorithm's stopping criteria. They give no guaranteed accuracy.
2. **Input term** (`closure.py` 32–36, 442–443, `result.md` 51, `NOTES.md` 19).
   **Rejected as rigorous with speed uncertainty.** At nominal \(g=k=T_{\rm duration}=1,\tau=0\),
   increase both \(g,k\) by \(r>0\) small. The relative rotation is \(2r+r^2>2r\). For the stated
   independent pointwise bounds with relative tolerance \(r\) and absolute tolerance \(b\) on both
   curvature and torsion, \(|\delta g|\le rg\) and fixed parameter interval, a sufficient bound is
   \[
     E=(2r+r^2)\Theta+(1+r)\sqrt2\,b L,\qquad
     d_{SO(3)}\le E,\quad \|\delta X\|/L\le r+E
   \]
   using nominal \(L,\Theta\). Indeed the relative rotation path has speed
   \(\|\tilde g\tilde\omega-g\omega\|\le rg\|\omega\|+(1+r)g(r\|\omega\|+\sqrt2 b)\).
   Integrate, then split the position difference into the speed change and the tangent difference
   bounded by rotation distance. At exact speed \(r\Theta+\sqrt2 b L\) suffices for both.
   An uncertain endpoint needs integrals of speed and angular speed over the added or removed arc.
   The code includes no such input, and numerical \(L,\Theta\) lack enclosures.
3. **Repetitions and pitch** (`closure.py` 14–16, 151–181, 353–375, `result.md` 84, 125–130).
   The cutoff \(\theta<10^{-12}\) silently replaces pitch by \(\|d\|\). With
   \(P=1,\ k=(2\pi/10^{13})(1+0.1\cos 2\pi s),\tau=0\), the true pitch is zero,
   and \(10^{13}\) cells close. The frame resolves the angle, yet the tool reports
   \(1\pm5.6\,10^{-15}\) for pitch. Also \(g=1+\frac12\cos t,\ k=(1+10^{-10})/g,\tau=0\)
   on \(2\pi\) with `input_rel_err=1e-11` gives `repetitions_to_close() == 1` despite
   \(\|d\|/L\simeq0.25\) and a position `MISMATCH`. The angular tolerance admits the zero
   multiple while the transverse sum remains large. Check both parts of the actual powered motion,
   including \(n=1\), and suppress predictions for unfinished data or an unresolved axis.
   `None` can just mean that the search stopped at 64. Even for ordinary helices the signed pitch
   in the principal-angle convention flips when \(wL\bmod2\pi>\pi\), as the test correctly allows.
4. **Branches and smoothness** (`result.md` 12–18, 131–145, `closure.py` 462–473, `NOTES.md` 22).
   Rank two needs a nonidentity cell at closure. For example take tangent angle \(t\),
   \(g=1+0.2\cos 2t+0.1\sin3t,\ k=1/g,\tau=0\). No first harmonic gives one-period closure.
   The data have least period \(2\pi\) in arclength as any arclength period would shift the tangent
   angle by a period of \(g\). Two traversals have rank six. Also rank two at a nontrivial solution
   does not persist in a neighborhood. The power derivative is invertible for generic nearby
   rotation angles since \(1+z+\cdots+z^{q-1}\) is nonzero on both copies of the rotation spectrum
   of the block triangular adjoint. See the perturbed half-turn example in `limits.txt`.
   The adjoint order divides \(q\), with equality for a primitive angle.
   - Vanishing of the search pair selects the **specified folded angle** and zero pitch for a
     nonzero target. Order alone does not select the numerator. A circle arc of angle \(4\pi/5\)
     has order five but fails the \(1/5\) residual. Allow all relevant reduced fractions.
   - At a half-turn the principal angle has a cusp and the signed pitch can jump, e.g.
   \(k=0.8,\tau=0.6,L=\pi-10^{-6},\pi+10^{-6}\) gives normalized pitches \(+0.6,-0.6\).
     Use the local quaternion pair above. For a zero target use the full identity test.
5. **Precision and records** (`result.md` 21–23, 58–61, 85, 104, 115–118,
   `closure.py` 483–487, `precision.py` 33–34, `x31_axes.py` 76–102).
   Only nonintegral Python floats in duration, start and speed trigger the runtime warning.
   A pre-rounded `mpf`, including the original low-precision duration, is silent. The floor depends
   on the data, step count and conditioning. The quoted helix numbers are
   \(\big|\|d\|-\pi\big|/L\) at the working precision. Rounding the norm before subtraction
   precludes inferring 44-digit accuracy from the 40-digit figure. The X31 float discrepancy is
   around \(2\,10^{-15}\) on the unshifted examples, so the budget is about 70–90 times that
   position discrepancy. A factor of 1000 is sample-dependent. The 60-digit data are rounded.
   The stored X31 tables predate the final reporting changes. The replay recovers the numbers
   to the stated scale. The first differences in `runs/x31_axes*.json` are `NaN`, invalid in strict
   JSON. Use `null` for unavailable comparisons. The tracked script has no switch for the old
   15-digit run. Its effect was checked independently above.

## Reproduction and evidence

I read the brief and pilot, notes, result, all lane scripts, tests and run records. I checked the
cited local arguments and `git ls-files` for all 28 original lane files and the external repository
sources used here. The new review files are intentionally uncommitted as required by the referee rules.
No run needs the cluster. From the repository root, [replay.sh](review/replay.sh) makes a temporary
copy with a link to X31, runs sequentially and deletes only the copy. All computations ran via
`swarm/sw run M178` with `SW_MEM_GB=1 SW_CORES=4-7 SW_THREADS=1`. The venv worked here
(Python 3.12.14, NumPy 2.5.4, SciPy 1.18.1, mpmath 1.3.0, pytest 9.2.0). No fallback to `run.sh`
was needed. That fallback sets a virtual limit of twice the stated GB without a separate RSS limit.

| Command | Wall time in seconds | Evidence |
|---|---:|---|
| `bash swarm/M178/review/replay.sh` | 19 tests 8.23, pilot 0.32, example 0.36, projection 0.14, rank 0.50, X31 126.59, precision 45.12, gray zone 160.69 | [commands and output](review/replay.txt), peak 123512 KiB |
| `swarm/sw run M178 swarm/M178/review/transport.py` | 3.55 | [intervals](review/transport.txt) |
| `swarm/sw run M178 swarm/M178/review/minor.py` | 4.29 | [minor certificate](review/minor.txt) |
| `swarm/sw run M178 swarm/M178/review/compare.py` | 2.20 | [independent sensitivities](review/compare.txt) |
| `swarm/sw run M178 swarm/M178/review/curves.py` | 1.07 | [polynomial checks](review/curves.txt) |
| `swarm/sw run M178 swarm/M178/review/limits.py` | 1.33 | [controls and counterexamples](review/limits.txt) |

The code implements the stated \(s\)-stage Gauss collocation in exact-arithmetic form.
The row block \((j,i)\) is \(\delta_{ij}I-hA_{ij}g_j\Omega_j\), the stage tangents give
the translation, and each next translation is rotated by the accumulated frame.
For the collocation polynomial \(R_h\) the derivative of \(R_hR_h^\top\) has degree at most
\(2s-1\) and vanishes at the nodes. Gauss quadrature integrates it exactly, proving stepwise
preservation in exact arithmetic. For smooth data, integrate the ODE defect against the
exact propagator to the end of the step. Its Gauss sum is zero, giving local error
\(O(h^{2s+1})\) and global order \(2s\) on a fixed interval. The needed bounded derivatives
follow by expanding the collocation equations on a unit step in powers of \(h\) at zero.
The system is nonsingular there, and through degree \(s\) the coefficient at \(h^j\) has
polynomial degree at most \(j\) in scaled time by exact interpolation of the preceding
derivative term. Thus derivatives through \(s\) in physical time remain bounded, higher
polynomial derivatives vanish, and the other factors are smooth. Floating solves and the
Vandermonde construction do not inherit an exact invariant or a guaranteed error estimate.

## Relation to the graph

- Verdict 1 implements the known [X28 endpoint conditions](../X28/vacuum_reduction.md#L243)
  in the setting of `5b666e97`. Verdicts 3–6 are tool checks and limits, with no new equilibrium
  fact. The helix conclusion is consistent with `121e6f10`. The extra negative control supports
  the already certified nonclosure in `1c5c866f`.
- Verdict 2 adds independent numerical evidence for the geometry of `e9ddaa30`. It leaves the
  accepted exact roots, embedding and third-order verification unchanged. The printed decimals
  and the zeros inside X31's boxes are distinct. There is no conflict.
- Verdict 7 overlaps the closure differential already recorded under `4f93b5f8`
  ([X67 verdict 3](../X67/REVIEW.md#L105)) and the symmetric reduction in
  [M23 §8](../M23/theorem.md#L228). The power-map proof makes the branch assumption explicit.
  The finite Fourier minor at all three exact pressure controls is new evidence.

**Proposed graph text for `e9ddaa30`, geometry note.**

> **ACCEPTED, exact.** At each of the three X31 closed M23 roots with
> \(\rho=0,1/5,2/5\), \(P=\pi/\nu,\ L=3P\), the fixed-length spatial endpoint differential
> of the Frenet motion has rank six already on the six independent curvature and torsion
> variations with basis \(1,\cos(2\pi s/L),\sin(2\pi s/L)\) in each input. For \(P\)-periodic
> variations it has rank two, attained already by independent constant changes of curvature
> and torsion. These are geometric variations with no linearized pressure equations imposed.
> Evidence in `swarm/M178/REVIEW.md`, “Exact finite rank at the certified roots”,
> `swarm/M178/review/{transport.py,minor.py,minor.txt}`, using the X31 certified boxes.
> The numerical Frenet implementation `swarm/M178/closure.py` reproduces failure of both returns
> on \(P\), and both returns within numerical error on \(3P\)
> (`swarm/M178/review/replay.txt`). Its automatic verdicts are heuristic.

**Proposed clarification of the tool note at `4f93b5f8`.**

> **ACCEPTED, proof.** For smooth real positive curvature and signed torsion of common period
> \(P\), if the single-period Euclidean motion \(G\) satisfies \(G^q=1\), the differential of the
> \(qP\) endpoint under arbitrary \(P\)-periodic changes of both inputs at fixed length has rank
> two for \(G\ne1\) and six for \(G=1\). In the first case its image consists of rotation about
> and translation along the cell rotation line. These are also the respective local codimensions.
> Restricted variations can lower the ranks. See `swarm/M178/REVIEW.md`, “One cell, its powers
> and the differential”, extending `swarm/X67/endpoint_test.md`.

## What it answers

The brief correctly separates periodic intrinsic data, spatial closure, and embeddedness. It supplies
the geometry check for [S6 §8.1](../../rounds/R22/strategy/strategy.tex#L441) and leaves the pressure
rows to [X151](../X151/BRIEF.md). No exclusion or construction for Question 1 follows.
For `c94dfb8a` on X28's particular beta branch, \(I_0=0,\ B_0=\eta=1,\ \nu\ne0\),
`121e6f10` already gives constant torsion and tilt for constant curvature on an arc at level 5.
A globally constant real helix that closes must be a circle. The conditional Killing implication
for analytic full-profile elliptic tubes still requires the coverage hypotheses of `256043c4`.
Real varying-curvature solutions of the ten rows, periodic tilt and both returns remain to be tested.
M23's three closed controls pass level 4 and fail level 5. The separate nonclosing point passes
level 5 and fails level 6 (`1c5c866f`). Even a closed level-6 candidate would need embedding, further
orders and actual field existence. Homogeneous resonances, exceptional normalizations, degenerate
cores and smooth propagation beyond the covered analytic setting remain outside this test.

## Open questions

- On the real pressure branch above, can a nonconstant intrinsic periodic solution of the ten rows
  have zero drift and finite-order cell rotation, including identity with zero displacement, with
  all required coefficients periodic on the closing circuit?
- On any surviving family, what rank remains after restricting the closure differential to variations
  satisfying the linearized Riccati equation, pressure rows and periodicity, allowing length to vary?

## Tools and techniques

The reusable part is the general moving-frame evaluator with separate residuals, samples and basis
sensitivities, plus the independent rotating-normal and small-minor checks for these controls.
For Newton steps away from identity use a local signed angle and oriented axis. With
\(\delta M=[\varphi]_\times M\), one has
\(\delta\theta=a\cdot\varphi,\ (I-M)\delta a=\varphi\times a,\ \delta a\perp a\) and
\(\delta h=a\cdot\delta d+d\cdot\delta a\). Include the derivative of the length normalization.
The six rows returned by `closure_jacobian` require this further chain rule.

## Next steps

1. Before batch searches, enforce the cap before every allocation, separate convergence from acceptance,
   and add the peaked-input, near-translation and half-turn regressions. Require a documented input
   resolution scale, check both powered residuals and confirm on the specified full circuit.
2. Run the paired intrinsic and spatial solves of §8.1 with a separate identity branch. For a retained
   analytic candidate, enclose drift and angle on one cell, then check embedding and marking separately.
   The negative fourth-order control gives an inexpensive test of the sign and size of a drift enclosure.
