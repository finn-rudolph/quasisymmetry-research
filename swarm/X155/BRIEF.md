# X155 · Can rotation stop at a regular purely poloidal torus?

Astra Persistent in the repository, five hours, cores 4–7, 2 GB locally
(`SW_MEM_GB=2`), cluster available. Follow [LANE](../../rules/LANE.md)
and [COMMON](../../rules/COMMON.md).

## The regular transition in Question 1

Take [Question 1 with pressure](../../OPEN_QUESTIONS.md#L5). A smooth
nonvanishing Euclidean field $B$ satisfies $\operatorname{div}B=0$ and
$(\operatorname{curl}B)\times B=\nabla p$ on a solid torus filled by
regular embedded tori $S_s$ of a smooth first integral $s$ around one
closed magnetic axis. Take $p=P(s)$ with $P'\not\equiv0$ globally.
On **every** regular torus require $|B|=b_s(M\vartheta_B-N\varphi_B)$
with $b_s$ nonconstant and the same primitive pair throughout.

Suppose the primitive angular generator
$K=N\partial_{\vartheta_B}+M\partial_{\varphi_B}$ equals a single
Euclidean rotation $R$ of least period $2\pi$ on an actual open inner
shell. **Must $K=R$ continue through all regular tori outward?** At a
first possible frontier $s_0$ the pairing $A=B\cdot K$ vanishes, the
torus is rotational, $B$ runs around its meridians and $K-R$ is flat
there. Prove continuation on some collar beyond that frontier, or
construct an actual smooth departure. Allow arbitrary zero sets of $A$,
including flat zeros, intervals and accumulation. A local result with
either side known would suffice by an interval argument.

## What is available

The [angular equations](../../rounds/R22/strategy/strategy.tex#L55)
give $[K,B]=0$, $\operatorname{div}K=0$, $K|B|=0$ and
$B\times K=w\nabla s$, with $A,w$ smooth functions of $s$. At $A=0$,
$w\ne0$, so use $d\Psi=w\,ds$ locally even at constant pressure.
With $\alpha=B^\flat$ and Euclidean metric $g$,
$$
 (\mathcal L_Kg)(B,\cdot)=\mathcal L_K\alpha=-h\,d\Psi,
 \qquad Bh=0,\qquad \langle h\rangle_K=0 .
$$
Keep the possibility of nonzero $h$ on rational plateaus and of
constant pressure near the join. Toroidal flux need not be a regular
label here. The resonance $w=0$ is a different case.

[S6 Appendix A](../../rounds/R22/strategy/strategy.tex#L553),
[checked by Q5 §5c–d](../../rounds/R22/strategy/REVIEW.md#L122),
already propagates the same rotation on the connected regular interval
with $A\ne0$ containing a symmetric shell, even with angular defects.
It also gives interior analyticity of magnetic trajectories and first
variations in magnetic time. At $A=0$ the normalization divides by zero
and the field-line binormal is tangent wherever defined on the join.

[S6 §7.6](../../rounds/R22/strategy/strategy.tex#L416) suggests Fourier
analysis about a torus of revolution. The [pilot](brief/pilot.md)
offers a guarded simple-zero argument and a linear calculation with
the transported defect on a purely poloidal reference collar. Both are
internally checked claims. Choose your own approach.

## What a result changes

A positive answer would turn any actual rotational core neighborhood
into one rotation of **both the field and the given leaves** throughout
the solid torus. Remaining counterexamples would have to lack such
a neighborhood. X154 handles departure at the core separately.
If the general transition stays open, seek a nonlinear exclusion that
substantially narrows the remaining joins beyond the pilot, and state
the exact outstanding geometry or zero sets.

A negative result should check smooth matching, regular nesting,
embedding, force balance, angular strength and loss of field symmetry.
A local collar would still need a filling with nonconstant pressure
somewhere for Question 1. A supported mode of an enlarged system can
identify a missing constraint but cannot establish a departure.

Started 2026-12-13 03:01 workstation time. Finish by 2026-12-13 08:01.
