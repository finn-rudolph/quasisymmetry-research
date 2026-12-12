# Reproduction and evidence

All checks are internal. From the repository root run each command to completion, one at a time.

~~~sh
SW_MEM_GB=2 swarm/sw run X148 swarm/X148/pressure_check.py
SW_MEM_GB=2 swarm/sw run X148 swarm/X148/profile_check.py
SW_MEM_GB=2 swarm/sw run X148 swarm/X148/braid_check.py
SW_MEM_GB=2 swarm/sw run X148 swarm/X148/sheet_check.py
~~~

Saved outputs are [pressure_check.txt](pressure_check.txt), [profile_check.txt](profile_check.txt), [braid_check.txt](braid_check.txt) and [sheet_check.txt](sheet_check.txt). These tests check algebra and the selection of the limiting spectral profile. The exact nonlinear solutions are given by existence proofs with a converging iteration. There is no closed-form candidate field or finite-precision discretization offered as an exact equilibrium.

* [pressure_check.py](pressure_check.py) verifies the modal reduction for arbitrary radial symbolic inputs, the expansion of the physical covector and strength, the force contraction and angle identities, and the first variations and radial evolution identities at an off-shell polynomial immersion jet, in exact arithmetic. Its last shooting result for the QA limiting parameters at $d=e^{-40}$ is an indicative floating-point value only (numerical, roughly $10^{-8}$, with no interval guarantee). The variational proof does not use this value.
* [braid_check.py](braid_check.py) verifies the jet computation and the final negative-harmonic coefficient from [braids.md](braids.md) in exact arithmetic. The convergence argument giving the projection factor is analytic.
* [sheet_check.py](sheet_check.py) checks the auxiliary-slope Schur coefficient through the required power for [one-sheet.md](one-sheet.md), and the boundary transfer coefficient of [helical.md](helical.md), exactly.
* [profile_check.py](profile_check.py) gives an **exact interval** alternative to the selection of the QH profile in helical.md §3. It uses Arb balls via python-flint. Details follow.

## Explicit QH profile

One may choose $d=2^{-10}$. At $(j,n)=(-p,1)$ with $p=1,2,3$ take $C=p(p+2)$, $D=r\partial_r$. The regular radial solution of
\[
        (D^2+\lambda D-p^2+C\lambda)H=0,\qquad
        \lambda=\gamma r^2/(d^2+r^2)
\]
is $H=r^p U(z)$ with $z=-r^2/d^2$. Direct substitution gives
\[
 z(1-z)U''+[p+1-(p+1+\gamma/2)z]U'
                            -\gamma(p+C)U/4=0 .
\]
Thus $U={}_2F_1(a,\bar a;p+1;z)$, with $a=(p+\gamma/2+i k)/2$, $k=\sqrt{C\gamma-p^2-\gamma^2/4}$. This follows from the defining power series at zero continued along the negative real axis. Use $U'=a\bar a\,{}_2F_1(a+1,\bar a+1;p+2;z)/(p+1)$ for the Robin determinant $W_p=(D+C)H(1)$.

The certificate in profile_check.txt brackets a zero of $W_3$ between two displayed rational endpoints with
\[
       \gamma_*\in[0.624102020301986035\ \pm\ 6.78\,10^{-19}].
\]
The determinants $W_1,W_2$ stay strictly positive on the enclosing ball, with $H_3(1)>0$. Here $H_3$ denotes the regular solution with leading coefficient one at zero, before the unit boundary normalization. The remaining frequencies obey §3 of helical.md.

To check strict positivity of $H_3$ up to the first boundary, put $x=\log r$, $L=\log(1024)$, $v=a(r^2/2)H_3$ with $a$ here the positive action profile. Then
\[
 v''=(9-15\lambda+\lambda^2/4+\lambda'/2)v ,
\]
where the prime here is in $x$. The potential is positive on $x\le-L$ by $\lambda\le\gamma/2$ and is bounded below by $-k^2$ everywhere. Thus $v,v'>0$ at $-L$. The lifted angle $\varphi=\arg(v'+ikv)$ starts in $(0,\pi/2)$ there. Differentiation gives $\varphi'\le k$, with positive derivative at any zero of $v$. At a Robin endpoint after at least one zero one would therefore have
\[
       \varphi(0)\ \ge\ 2\pi-\arctan\frac{k}{15-\gamma/2}.
\]
But the certificate verifies $\pi/2+kL$ is smaller. Hence $H_3>0$, the sign proof of transversality applies, and this is a usable simple kernel. Direct integration of (9) of helical.md gives
\[
 A_*=\frac{1+d^2-d^2\left(d^2/(1+d^2)\right)^{\gamma_*/2}}{4(2+\gamma_*)}
           \in [0.095270775805305\ \pm\ 2.49\,10^{-16}].
\]
These bounds concern the limiting problem. The nonlinear construction adjusts the two scalars.

