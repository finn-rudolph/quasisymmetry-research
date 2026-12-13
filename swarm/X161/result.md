# X161 · First transport on the dimension-two surface

**CLAIM, exact internal checks. The stipulated pole is impossible.
The same proof excludes every real first-pair germ in the brief,
irrespective of the tilt at clock infinity.** See the
[theorem and proof chain](theorem.md). Referee review is pending.

## Scope

Use the real forced disk and common clock of the [brief](BRIEF.md).
At a nonzero first pair the accepted [X152 S](../X152/REVIEW.md#L68)
and [X160](../X160/REVIEW.md#L7) supply algebraic independence of
$k,\xi$ and algebraicity of $x,p,Y$ over $\mathbb C(k,\xi)$
through level six. **After** this field input, Riccati and just
$$
                Q_2=C_{32}=Q_3=C_{43}=0
$$
as identities of Taylor series suffice. The profile values are shared
and real. There is no restriction on the pressure derivative, no
assumption of reflection symmetry or of a flux profile for the
parallel current, and no removal of a permitted transported phase.
In particular neither degree-four pair affects these four rows.
The proof does not require any result on bounded tilt, any conclusion
of the pilot or a comparison with another ordinary or logarithmic
place. It uses a fast-branch calculation due to X158, checked again
here.

The conclusion concerns first activation under the stated disk
hypotheses. It does not by itself treat a different first nonzero
degree, a different speed regime, or global reconstruction of a
field or its tori.

## Proof and evidence

Each step below has a written argument and exact internal calculations.

| Step | Result | Evidence |
|---|---|---|
| Reconstruction | Four differential combinations, maximal free jet order five. Changes to the earlier shapes are included. | [Rows](rows.md), [multiplier check](rows.txt), [second disk engine](compare_disk.txt) |
| Curvature infinity over a generic clock | A pole of $D\log k$ is excluded. The steep and both linear cases use the transcendental initial harmonic. | [Growth list](slopes.md), [slope tests](slopes.txt), [lifts](growing.md), [coefficients](growing.txt) |
| Bounded logarithmic speed | $x$ and $Y/k$ are bounded. The residue has four possible endpoint speeds. | [Limits](slow.md), [fixed points and unit ideal](slow.txt) |
| Relative clock and curvature scales | All speeds except 1 fail. The remaining spin square is $-1$ or $1/2$. There is a formal trajectory with free inverse-curvature coefficient. | [Two-variable proof](matrix.md), [linear tests](matrix.txt), [direct spin check](corner.txt) |
| Full speed | The positive spin square forces an impossible constant second amplitude. The negative one forces a quadratic with leading coefficient $31/30$ in a transcendental amplitude. | [Trajectory](diagonal.md), [quadratic](diagonal.txt) |
| Separate resonance audit | The complex disk with its norm equation reproduces the entire quadratic. A third-order obstruction with cubic coefficient $5/32$ also suffices. | [Audit](audit.md), [indicial data](raw_rate.txt), [raw equations](raw_check.txt) |

Version a05946a contains the four-row computation. The earlier
five-row proof at 6fbead5 also suffices for the original task.
The change removes $Q_4$ at the steep and bounded-spin linear
growth tests. It leaves the two-variable argument and the final
resonance unchanged.

## Structural interpretation

The key point is to change the projection. Algebraic independence
supplies a curvature pole with generic clock without specifying
where the tilt of the brief diverges. If logarithmic speed grows,
the initial phase is free. If speed is bounded, the induced clock
derivative remains active on the residue curve. Near a clock endpoint,
$Z=(1/k)/t^R$ keeps track of both scales. At full speed, solving
a formal characteristic through a free value $Z(0)=w_0$ changes the
growing amplitudes by $w_0^m$ while every profile stays fixed.
Consequently an equation compatible at one fixed leading curvature
coefficient can be impossible on the entire surface. All of these
uses of freedom are formal. There is no continuation of a physical
axis out to the poles.

## Failed or unnecessary routes

* I did not pursue the initial split by $p/x$ over generic curvature.
  It would require separate treatments of cancellation, including
  $p\sim x$, and of a possible larger speed. This work makes no
  separate assertion about the pilot beyond the exclusion under the
  full hypotheses.
* I tried classifying entire residue curves at bounded speed.
  The leading limits alone leave three exceptional speeds and a
  full-speed family. This test alone cannot conclude a Taylor lift
  exists. The next forced coefficient gives the missing comparison.
* A trial keeping $c_{21}$ free while assigning weight four to $M$
  at linear tilt broke that bound. Its weight-five coefficient
  first gives $\Pi=0$. The fast branch instead retains this profile
  until the order-three reality condition. At zero spin the
  zero-rate linear system also has a kernel. The nonlinear
  $t$-constant equations in [Lemma 3](matrix.md) are needed.
* The full-speed $3/5$ indicial root does not imply a Puiseux
  solution. It cannot affect the main second-order test. In the
  raw audit its attempted lift fails at exponent $16/5$.

## Reproduction and next work

Run from the repository root.

    bash swarm/X161/check.sh

This uses the lane wrapper sequentially with one thread per run
and the default 3 GB limit. It compares each output with its
committed transcript. The checks take minutes on the workstation.
All eleven transcripts matched byte for byte in the final
[replay](check.txt). There are no unfinished runs or pending
cluster requests. No cluster jobs were requested.

The next useful step is independent review of the formal change of
variables, especially the zero-spin kernel and substitution at free
$w_0$, and of the two generic-clock eliminations that dropped $Q_4$.
I estimate a few hours of referee time and one local core, with no
cluster requirement. I did not try to minimize the four rows further.
Dropping $C_{43}$ would require an alternative to the $N$ equation
at the steep pole, intermediate rates and the residue endpoint.
