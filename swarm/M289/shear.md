# One QS torus: what the torus itself fixes, and the shear identity

Elementary; **internally checked** (derivation below, sign check on a screw pinch in
[shear_check.py](shear_check.py), output [shear_check.txt](shear_check.txt)). The identity (S1) is the classical
relation between transform shear and local shear, written for one torus in Boozer angles. Its use here: it shows
what data decide $\iota'(s_0)$ on a QS torus, and that QS on the torus does not constrain it.

## 1. Notation

Collar of nested tori with Boozer coordinates $(\psi,\vartheta,\varphi)$, position $x(\psi,\vartheta,\varphi)$,
$e_\psi=x_\psi$ etc., $\sqrt g=e_\psi\cdot(e_\vartheta\times e_\varphi)>0$,
$$B=\frac{v}{\sqrt g},\quad v=e_\varphi+\iota e_\vartheta,\qquad
B^\flat=K\,d\psi+I\,d\vartheta+G\,d\varphi,\qquad \sqrt g=\frac{G+\iota I}{|B|^2}.$$
$D=\partial_\varphi+\iota\partial_\vartheta$, $Y=Ge_\vartheta-Ie_\varphi=-\sqrt g\,\nabla\psi\times B$,
$\partial_Y=G\partial_\vartheta-I\partial_\varphi$. $v\cdot Y=0$, $|v|^2=\sqrt g\,(G+\iota I)$,
$|Y|^2=\sqrt g\,(G+\iota I)|\nabla\psi|^2$, $e_\vartheta\cdot Y=|Y|^2/(G+\iota I)$. Force balance is
$$DK=G'+\iota I'+p'\sqrt g,\qquad J\cdot B=\frac{-\partial_YK+I'G-G'I}{\sqrt g}. \tag{0}$$
$\langle\cdot\rangle$ is the mean over $(\vartheta,\varphi)$. $n=\nabla\psi/|\nabla\psi|$, $b=B/|B|$,
$\mathrm{II}(X,Z)=n\cdot\partial_X\partial_Zx$, $\tau_g=\mathrm{II}(b,n\times b)$ (geodesic torsion of the field
lines on the torus).

## 2. The trace principle

**Lemma 1.** Let $S$ be a regular torus of a filling with irrational transform. Whether $S$ is QS, its helicity
and its profile $b$ depend only on the pair $(S,B|_S)$: the embedded torus and the tangent field on it.

*Proof.* Joint Boozer angles on $S$ are the normalised primitives of the two closed one-forms
$\beta=B^\flat|_S$ and $\mu=\iota_B\nu$, $\nu=dA/|\nabla\psi|$. $\beta$ is trace data. $\nu$ is a smooth area form
invariant under $B|_S$; for an irrational linearisable flow such a form is unique up to a constant. $\square$

On a rational torus $|\nabla\psi|$ is trace data only up to a factor constant on each closed line.

A **QS trace** is thus an embedding $x:T^2\to\mathbb R^3$ with constants $\iota,G,I$ and a profile $b$ such that
$$v\cdot Y=0,\qquad |v|^2=\frac{(G+\iota I)^2}{b(M\vartheta-N\varphi)^2}. \tag{T}$$
Two equations for three functions. (T) involves the induced metric only. A special family: if the induced metric
is $e^{2\sigma}(da^2+db^2)$ in conformal coordinates and $\sigma$ depends on one rational linear phase, every
constant direction in the $(a,b)$ plane gives a QS trace $X=e^{-2\sigma}\partial_{a'}$ with $|X|=e^{-\sigma}$ and
$|\nabla\psi|$ constant; the transform is the slope of the direction and is arbitrary. On a torus of revolution
this is the trace of a rotational field.

## 3. First normal order and the shear identity

Given the trace, $e_\psi$ on $S$ has three components. The normal one is $\sqrt g$. The one along $v$ is
$K\sqrt g$, with $K$ from (0). The one along $Y$, $c=e_\psi\cdot Y$, is fixed by differentiating $v\cdot Y=0$ in
$\psi$:
$$|Y|^2\,D\!\left(\frac{c}{|Y|^2}\right)=\frac{2\,\mathrm{II}(v,Y)}{|\nabla\psi|}-\sqrt g\,\partial_YK
-\iota'\frac{|Y|^2}{G+\iota I}-(G'I-I'G)\sqrt g . \tag{1}$$
(From $\partial_\psi(v\cdot Y)=De_\psi\cdot Y+v\cdot\partial_Ye_\psi+\iota'e_\vartheta\cdot Y+(G'I-I'G)\sqrt g$,
$DY=\partial_Yv$, $e_\psi=\frac{K}{G+\iota I}v+\frac{c}{|Y|^2}Y+\frac{\nabla\psi}{|\nabla\psi|^2}$.)

(1) is a magnetic differential equation on $S$. With $\mathrm{II}(v,Y)=-g|B|^2|\nabla\psi|\,\tau_g$ and (0), its
solvability on an irrational torus is

$$\boxed{\ \frac{\iota'(\psi_0)}{G+\iota I}=\Big\langle\frac{J\cdot B/|B|^2-2\tau_g}{|\nabla\psi|^2}\Big\rangle\ }
\tag{S1}$$

On a rational torus the same holds with the mean over each closed line separately: the line means of the right
side are equal on all lines (this contains the condition "$L+(p'/\iota')D$ constant" of
[07660800](../../knowledge/graph/07660800.md)).

**On a QS torus** (transverse, $\chi=M\vartheta-N\varphi$, $h=(G+\iota I)/b(\chi)^2$): (0) gives
$G'+\iota I'=-p'\langle h\rangle$, $K=K_0(\chi)$, $(M\iota-N)K_0'=p'(h-\langle h\rangle)$, hence
$$\frac{J\cdot B}{|B|^2}=I'+\frac{p'M\langle h\rangle}{M\iota-N}-\frac{p'(GM+IN)}{(M\iota-N)\,b^2},$$
$$\frac{\iota'}{G+\iota I}=\Big(I'+\frac{p'M\langle h\rangle}{M\iota-N}\Big)\Big\langle\frac1{|\nabla\psi|^2}\Big\rangle
-\frac{p'(GM+IN)}{M\iota-N}\Big\langle\frac1{b^2|\nabla\psi|^2}\Big\rangle
-2\Big\langle\frac{\tau_g}{|\nabla\psi|^2}\Big\rangle . \tag{S2}$$

- **Vacuum** ($I=0$, $p'=0$): $\iota'=-2G\langle\tau_g/|\nabla\psi|^2\rangle$. On an irrational torus the shear
  is a functional of the trace alone.
- **Force-free** ($p'=0$, $J=\lambda B$, $\lambda=I'$):
  $\iota'=(G+\iota I)\big(\lambda\langle|\nabla\psi|^{-2}\rangle-2\langle\tau_g|\nabla\psi|^{-2}\rangle\big)$. At
  a fixed trace the shear is an affine function of $\lambda(s_0)$ with nonzero slope: every real value of
  $\iota'(s_0)$ is compatible with a given irrational QS trace at first order.
- **Pressure**: at a fixed trace the shear is affine in the two numbers $(I',p')$.

**Consequence.** QS on $S$ restricts the trace through (T) and nothing else at first normal order; the shear is
then read off from (S1). No identity on $S$ forces $\iota'(s_0)=0$ or a sign. The same holds at every normal
order: an infinite jet of a sheared force-balanced field with an exact QS trace exists in the cases of
[0abde6c6](../../knowledge/graph/0abde6c6.md) and [7b714b57](../../knowledge/graph/7b714b57.md). Any obstruction
to shear must come from the equations at a positive distance from $S$.

## 4. Check

`swarm/sw run M289 swarm/M289/shear_check.py` verifies (S1) and (1) symbolically on a screw pinch
$B=B_\theta(r)e_\theta+B_z(r)e_z$ with arbitrary profiles (both residuals are identically zero). This fixes the
signs of the two terms; the weights are trivial there. sha256 of the script begins `9889a9e8`.

`swarm/sw run M289 swarm/M289/s1_torus.py` verifies (S1) numerically on a Solov'ev equilibrium
($\psi_p=R^4/8+z^2/2-R^2/4$, $p'=-1$, $F^2=4-2s$), where the weights $|\nabla\psi|^{-2}$ and the Boozer mean are
not trivial: on the surfaces $s=0.002,0.005,0.01,0.02$ the left side (Richardson difference of $\iota$ between
neighbouring surfaces) and the right side (contour integrals, $\tau_g$ from the Hessian of the label) agree to
$2\cdot10^{-13}$, while the current term and the torsion term are each between 6 and 60 and cancel to about 0.47.
Output [s1_torus.txt](s1_torus.txt).

Two further checks through the trace: on tori of revolution the vacuum value $-2(G+\iota I)\langle\tau_g/|\nabla
\psi|^2\rangle$ approaches the line-current law $\iota/\psi$ like $(r_0/2R_0)^2$
([trace_base.py](trace_base.py)); and the transform of field lines traced in the computed harmonic extension of a
trace varies with the flux label at the rate given by (S1) ([extend.py](extend.py), see [kam.md](kam.md) N2).
