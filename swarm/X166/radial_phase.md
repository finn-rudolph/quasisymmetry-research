# Same symmetry and local radial drift at every radius, different mirror shifts

**X166 CLAIM.** This is a counterexample in the space of smooth angular strength and transform **data** for the [specified model](orbit.md#equations-and-internal-checks). I do not claim either spectrum comes from a Euclidean vacuum equilibrium. In particular, realizing the projected spectrum itself on a smooth volume would be a separate and restrictive problem. This example establishes an information difference between objectives on their inputs.

Choose $N=0,\ t=\theta,\ w>2$ constant, $0<h<1/2$, $s_0$ interior to an annulus, $x=s-s_0$ and $D>0$ constant. In fixed vacuum longitude, let
$$
 B_\epsilon=1-h\cos t+\epsilon\Re\{g(x)e^{i\phi}\},
 \qquad
 g_C(x)=x(1+D^2x^2),\qquad g_T(x)=x(1+iDx)^2.
$$
Use a compact nontrivial band of fractional turning heights interior to $(0,1)$. Choose the common width parameter $\eta>0$ small enough that the projected orbits stay in the annulus. Small $|\epsilon|$ suffices for regular wells.

At each $s$, $g_T/g_C=(1+iDx)/(1-iDx)$ by continuation at zero. It has modulus one. The strengths differ only by a constant toroidal translation **on that surface**. Consequently both data sets have exactly the same following quantities at every radius.

* Every Fourier magnitude of $B$, $1/B$ and the two-term RMS $E$.
* The full distribution over uniform phase of any local strength waveform along a frozen line, including the action and its line-label derivative at fixed turning field. In particular the direct local **radial** drift and the [coherent linear response](response.md) have identical angular statistics. Any radial integrals of these per-surface norms agree as well.

They need not have equal **radial derivatives** of the waveform in one common origin. Applying a different shift on each surface would spoil the gauge $\mathbf B=G\nabla\phi$ in [the orbit equations](orbit.md). No angular gauge change is used between those equations for the two data sets. The distinction is specifically about changing input fields with the same surface-wise scores.

## Exact first variation

Let $B_0=1-h\cos t$, $y=1-h+2hq$, $d=\arccos(1-2q)$. The unperturbed angle starts at $t=-d$ and goes to $d$ and back, with $\phi=(t+d)/w$ for initial $\phi=0$. Indeed $B_{0,s}=0$ and $\dot t=w\dot\phi$. Conservation of momentum gives
$$
 x=\frac{\eta\xi}{w B_0}=\pm r(t),\qquad
 r(t)=\frac{\eta\sqrt{1-B_0/y}}{w B_0}.
$$
The plus sign holds on the first leg, and the longitude advance over a full bounce vanishes. Set
$$
 A=1/B_0-1/(2y),\quad
 p(t)=\frac{A}{B_0^2}\cos(t/w),\quad
 (U,W,V)=\int_{-d}^{d}p(t)(1,r(t),r(t)^2)\,dt,\quad
 C=\frac{i\eta^2 e^{id/w}}{2w^3}.
$$
All three moments are strictly positive since $w>2$. Substitute the positive-frequency coefficient $g(x)/2$ in [tip (1)](tip.md#1-formula-and-proof). On the first leg use $d\tau=dt/(w\xi B_0)$ so the factor $x$ cancels $\xi$. Odd integrands in $t$ drop out. On the return leg the limits reverse and $r$ changes sign. Thus the first-half and full coefficients obey
$$
 \begin{array}{c|cc}
 & a_1 & b_1\\ \hline
 C\text{ data} & C(U+D^2V) & 0 \\
 T\text{ data} & C(U-D^2V+2iDW) & 4iCDW .
 \end{array}
$$
In particular the first data set has **zero** full-bounce response at every pitch yet moves the opposite mirror at first order. The second accumulates over repeated returns.

Let $Q_n$ be the mean-square coefficient at one pitch, averaging over uniform phase and $2n$ subsequent tips. Since $z=1$, the varying terms for the second data set at successive mirrors are $2iDW$ times the integers $1,\ldots,2n$ inside the brackets after division by $C$. The real $U-D^2V$ occurs at every opposite mirror. Parseval gives
$$
 \begin{aligned}
 Q_n(C)&=|C|^2(U+D^2V)^2,\\
 Q_n(T)&=|C|^2\left[(U-D^2V)^2+
        4D^2 W^2\,\frac{(2n+1)(4n+1)}{3}\right].
 \end{aligned}
$$
The first is constant in $n$ while the second grows quadratically, uniformly on the band up to positive comparison constants. Given any prescribed finite factor, take a sufficiently large **fixed** $n$, then sufficiently small positive $\epsilon$. By [tip (2)](tip.md#1-formula-and-proof), the actual RMS ratio in this model exceeds that factor. This conclusion uses limits in that order. The projected advance is identically zero, so the *simple* resonance hypothesis in [horizon](horizon.md) does not hold. This example cannot be used to infer unbounded actual excursions over time at fixed perturbation.

## Numerical check

**Numerical CLAIM.** In [radial_phase.py](radial_phase.py) use $h=.04,\ w=\sqrt5,\ s_0=.5,\ \eta=.4,\ D=12$, with uniform fractional height on $[.15,.85]$. Integrate the moment formulas with a sine substitution, and separately use the general [mirror operator](mirror.py) with seven radial nodes. See [first](radial_phase.txt) and [refined](radial_phase_fine.txt) results. The RMS ratio $T/C$ was 1.63056 at one bounce and 34.41462 at 32. The squared scores from the two methods agreed to relative discrepancy below $10^{-11}$ on both grids.

For a sign and phase check integrate the unprojected equations directly for four bounces at three pitches and six launch phases. Compare the vector of all signed shifts divided by $\epsilon$ to the predicted first variation, using relative Euclidean norm. Decreasing $\epsilon$ from .001 to .000125 decreased the discrepancy from .0071085 to .00088855 in $C$, and from .0012444 to .00015554 in $T$. This includes the opposite mirrors. It does not test a small relative error on the individually vanishing return coefficients.

~~~sh
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/radial_phase.py
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/radial_phase.py --fine
~~~
