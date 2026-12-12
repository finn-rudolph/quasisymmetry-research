# Resonance in the force and in the trace

**CLAIM.** The boxed value condition in [BRIEF_NOTES.md](BRIEF_NOTES.md) is automatic for the proposed first-order solution. This is structural and applies to general radial pressure and pitch. The relevant test in that branch is regularity between the axis and the crossing. This file gives the reason, including how the quadratic change of angles enters.

## Exact identity in a cell

Use the Lagrangian variables of [X144](../X144/bending-series.md), with $D=\partial_t+b(r)\partial_\theta$, $H=J_X/f$, $V=DX$,
\[
 B=V/H,\qquad Z=B\cdot X_r,\quad U=B\cdot X_\theta,\quad W=B\cdot V.
\]
Thus $W/H=|B|^2$. Here $H$ is a volume factor, unrelated to the desired strength function in the brief. With $p=p(r)$, evaluate $\iota_B dB^\flat-dp$ against $X_\theta,X_r$, respectively. The two components multiplied by $H$ are
\[
 DU-\partial_\theta W,\qquad
 DZ-W'+b'U-p'H .
\]
The extra $b'U$ is from differentiating $V$ with respect to $r$. These formulas hold in the curved metric too. For the mode $e^{i(j\theta+nt)}$ with $j\ne0$ put $k=-n/j$, $\lambda=b-k$. After solving the first equation on the interval, the second reduces mode by mode to
\[
 W_{jn}=\lambda U_{jn},\qquad
 \lambda(ij Z_{jn}-U_{jn}')=p'H_{jn}.                        \tag{1}
\]
In particular, at $b=k$, $p'\ne0$ forces $H_{jn}=0$ independently of shear. There is no small-divisor estimate in this assertion.

Assume the tangential equation. The tangential covector is closed, so write it
$I\,d\theta+g\,dt+d_{\rm tan}F$ using periods and a zero-mean primitive. Set $A=g+bI$ so $W=A+DF$ and $A>0$. The Boozer coordinates with the given marking in a cell are
\[
 (\theta_B,t_B)=(\theta,t)+(b,1)F/A .
\]
Their Jacobian is $W/A>0$, and they preserve $d\theta-b\,dt$ tangentially. Put $L=1/|B|^2$ as a function of these new angles. By change of variables at $b=k$ the Fourier coefficients satisfy
\[
              A\widehat L_{jn}=H_{jn},                         \tag{2}
\]
since the resonant character is unchanged and the Jacobian cancels $W$. For any transverse QS trace the left side vanishes for all such nonconstant modes. Thus in equilibrium at active pressure **the resonant rows of the reciprocal squared strength in Boozer angles are already zero**, as is also seen from the standard Boozer magnetic differential equation. At constant pressure the radial value equation degenerates identically at a crossing.

## Applying the identity to the proposed test

At order one let the only modes besides means be the bend $(1,0)$ and the wave $(1,-1)$ and their conjugates. Suppose the bend trace vanishes at $a$, with $b(a)=1/2$. Solve the tangential equation through order two on a neighborhood by eliminating the new tangential displacement, leaving the second-order radial displacement arbitrary. All equations here are identities of Taylor coefficients and require no nonlinear family. In particular (2) holds through this order for the resonant pair $(2,-1)$. A shift of the radius or the pitch at order one cannot affect this comparison since the resonant mode is absent at orders zero and one.

For clarity write $S=|B|^2/2$ in Lagrangian angles and $S^B$ in Boozer angles, with subscripts $0,1,2$ for Taylor degrees. Then
\[
 S_1^B=S_1,\qquad S_2^B=S_2-(F_1/A_0)D S_1 .
\]
The term subtracted here contains the bend primitive times the wave derivative. The square of $S_1^B$ has no mixed mode on the design circle because the bend trace vanishes. Since $S_0>0$, the vanishing of $\widehat L_{2,-1}$ through order two is precisely the vanishing of the mixed coefficient in $S_2^B$. Thus the trace determines the missing $H_{2,-1}$ to be zero, and then (1) gives the radial equation at $a$ with **any** pressure gradient. More generally, for a Fourier trace equation expressed in reciprocal squared strength there is no such square to check.

To compare exactly with the box, take $E$ to be the pulled-back force covector used by X144. At this order only the residual in the new mode is needed, so multiplication by $H$ multiplies it by $H_0=1/f$. With (1) imposed tangentially, the mixed radial residual at $a$ is therefore $-f p'$ times the new mixed $H$ coefficient. Equation (2) says this latter coefficient is $-A_0/(2S_0^2)$ times the difference from the required Lagrangian trace. The ratio between the radial residual and trace residual is
\[
 \frac{f p'A_0}{2S_0^2}=\frac{2p'}{1+r^2 b^2}=\frac{V_{\rm cyl}}{h^2}
 \quad (r=a),
\]
where $h=bf$, $S_0=f^2(1+r^2 b^2)/2$, $A_0=2S_0/f$ and $V_{\rm cyl}$ is the potential of X144's scalar operator evaluated at the crossing. The notation $V_{\rm cyl}$ avoids confusion with $DX$. The two residuals in the notation of the brief are $-V_{\rm cyl}y+E_{r,e}-e_r$ and $-h^2 y+P_e-T$. Their proportionality gives the proposed equality. No radial ODE has been solved by this identity. In particular, the tangential equation must hold on an interval to differentiate it in (1).

## Scope

This removes a local test at the selected crossing. The two independent smoothness requirements are still that the forced bulk solution be smooth through the singular radius and reach a regular axis. At $p'=0$ the trace can also impose a value after solving the bulk system. For an off-design crossing (1) does not remove a trace equation posed at a different radius. Neither identity provides an existence theorem.
