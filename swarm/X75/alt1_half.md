# The parabolic pole with decay exponent one half

**Proposition (exact, internally checked).** The \(r=1/2\) residue in the [parabolic pole classification](alt1_zero.md) is impossible.

Its initial conditions are \(h_F=h_{FF}=h_{FFF}=h_{FFFF}=0\), \(x\sim X/\sqrt{k}\), \(\ell/x\to2\), \(X\ne0\), and \(\omega_F=4\). The radial profile relations give \(\ell_{FF}=-4\) and \(m_{FFF}=8\). For the remaining two initial profile relations, the trace at order \(k^{-1/2}\), in \(\beta=1\) units and writing \(L=2X\), gives \(2(L\omega_G+4X\ell_{FG}+4X\omega_F\omega_G-8X\omega_G)=0\). The initial mixed difference gives \(4\ell_{FG}\omega_F-10\ell_{FG}+m_{FFG}+2\omega_F^2\omega_G-8\omega_F\omega_G+6\omega_G=0\). Thus \(\ell_{FG}=-5\omega_G/2,\ m_{FFG}=9\omega_G\). These profile relations are homogeneous for spatial dilation. The initial form computation for \(R=\ell/x,\omega_F\) has rational Gröbner basis \([R-2,\omega_F-4]\). [Coefficient tables](alt1_zero_slow4.txt) and [residue check](alt1_zero_slow_cert.txt)

Write \(t=k^{-1/2},\ x=t u,\ \ell=t v\) and \(E=t\partial_t\), so \(D=-(tv/2)E\). Level two gives \(\beta z=u^2-v(u+Eu)/2\), with \(u(0)=X, v(0)=2X\). In particular \(z(0)=0\). These two functions \(u,v\) have series in integral powers of \(t\). To see this, start in the \(\beta=1\) units of the parabolic classification. The normalized \(\mathcal C_3/k^2,H_{03}\) in the \(K=1\) section have lowest possible \(t\)-exponent two after eliminating \(z\) and imposing the profile relations. At a hypothetical first noninteger order \(\lambda>0\) write the perturbations of \(u,v\) as \(A t^\lambda,B t^\lambda\). Their coefficients at \(t^{2+\lambda}\), respectively, are
\[
 -\tfrac X2[2A+(\lambda-1)B],\qquad
 -\tfrac X{24}[34A+(19\lambda-17)B].
\]
The determinant after removing the two row factors is \(4\lambda\ne0\). Earlier integral jets cannot supply forcing at a noninteger order. This excludes the first fractional exponent; \(z\) is integral as well. The [checker](alt1_half.py) verifies these indicial coefficients by substituting \(E_k=k\partial_k=-E/2\) into the raw polynomials. For example \(E_k^j(E_k\log x)\) varies at order \(\lambda\) by \((-\lambda/2)^{j+1}A/X\). The same formula uses \(B/(2X)\) for \(\ell\).

Now dilate by \(\lambda_0\) with \(\lambda_0^2X=1\), keeping the rescaled \(\beta\) as an arbitrary nonzero constant. This scaling is available over \(\mathbb C\) since \(x\sqrt k\) has spatial weight two. In the Frenet frame \(K=\bar K=t^{-1}\), write \(z=\beta t Z(t)\), \(u=1+u_1t+u_2t^2+\cdots\). Compute
\[
 v=\frac{2(u^2-\beta^2 tZ)}{u+Eu},\quad
 g=u+\beta t,\quad \bar g=u-\beta t,\quad
 Q_0,\bar Q_0=\tfrac t4\big(2u-v\ \pm\ \beta(t+Z)\big).
\]
All denominators in the series inverse are units with leading coefficient one. Each successive Bishop quadrupole jet applies \(D\pm \beta t(t-Z)\), raising nominal order by one. Use the paired raw rows \(H_{03},H_{30};\ H_{04},H_{40};\ W_{12},W_{21}\) and the individual \(\mathcal C_3,W_{11}\). Their sum and difference in each pair have definite parity in \(\beta\). The code checks parity, divides odd rows by the unit \(\beta\), and writes \(B=\beta^2\).

Through relative nominal order seven the rational constant-slope substitutions stated in the [transcript](alt1_half.txt) yield \(B=u_2\) from the cubic \(H\) row, and \(u_2=0\) from the mixed level-five \(W\) row. The explicit inverse equation for \(B\) then reduces to \(-1=0\). This excludes the pole. To reproduce both the indicial and final jet checks, run `swarm/sw run X75 swarm/X75/alt1_half.py`.

An exploratory order-thirteen run exceeded the local memory limit before producing equations. The proof uses only the completed order-seven run.
