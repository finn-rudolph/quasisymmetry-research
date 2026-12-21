# M297 · One comparison for divergent full-speed spin in 21, 25 and 28

**Round R25** ([aim](../../rounds/R25/aim.md)): a conceptually simpler proof of `QS.PressureRigidity` and a lighter
Lean build. This is X312's priority 4 ([map](../X312/math_cost_map.md#fresh-proof-lanes-in-order-of-expected-payoff)).

## The problem

At a curvature pole $k=\infty$ with divergent full-speed spin, $Y=\tau-I_2+n/k^2\sim t_0k$ and
$D\log k/(Jn)\to-1$, $J^2=-1$, the same resonance appears at three interfaces:

| Companion | Setting | Where the full-speed divergent end is handled now |
|---|---|---|
| 21 [`ParticularPlaces`](../../lean-pressure/statements/ParticularPlaces.md) (8760daf8) | particular P5 data, algebraic over $\mathbb C(k)$ | X151 J ([spin.md](../X151/spin.md)): noninteger resonances at $t^2=-1,-1/4$, the 224 at $6/5$, the $5/2$ test, then a globally regular function, a quadratic in one sinusoid and its rejection; X151 L ([algebraic_rigidity.md](../X151/algebraic_rigidity.md)) for pure fast and pure linear |
| 25 [`ClockCurveExclusion`](../../lean-pressure/statements/ClockCurveExclusion.md) (aaa773f7) | $k$ algebraic over the clock, first pair active | X152 J ([global.md](../X152/global.md)), then K ([sinusoid.md](../X152/sinusoid.md)), L ([mixed.md](../X152/mixed.md)), M ([firstplaces.md](../X152/firstplaces.md)), N ([ordinaryfirst.md](../X152/ordinaryfirst.md)), O ([regular.md](../X152/regular.md)), P ([branch.md](../X152/branch.md)), Q ([exception.md](../X152/exception.md)) |
| 28 [`IndependentClockExclusion`](../../lean-pressure/statements/IndependentClockExclusion.md) (f7336e11, dd58d814) | $k$ independent of the clock $\xi$ | X165 [endpoint.md](../X165/endpoint.md) and [REVIEW_1](../X165/REVIEW_1.md), X250 [§4](../X250/REVIEW.md#4-the-endpoint-in-28): first determinant leaves $g=t^2=-1,1/2$ |

**Question.** Is there one argument, a regular function whose two possible principal parts fix the lift, or one
local projection, that decides the divergent full-speed end at all three interfaces **before** the ordinary
profile quadratics (M, N), the mixed-pole profile solves (L, N) and the separate resonance tests? Write it as a
statement with hypotheses that the three companions can each supply cheaply, prove it, and say exactly which
parts of 21, 25 and 28 it replaces.

## What is known

- **X313's route does not remove these parts.** It keeps 21 and 28 unchanged and retains, in 25, "M and N's two
  possible ordinary partners and residue tests, P including $t^2=-1,B_2=0$, Q at $d_0=33/16,3$ and O in both real
  and nonreal cases … the costly part which mere removal of general P6 cannot save"
  ([route.md lines 95–96](../X313/route.md#L95), [REVIEW line 52](../X313/REVIEW.md#L52)). Under P5 the high cubic
  at divergent full speed is tied to the quadratic, $F=2tB_2/3$ (route line 95). Work against X313's P5 version of
  25: anything you replace must hold with P5 inputs only.
- **Accepted pieces from X312** ([REVIEW lines 152–168](../X312/REVIEW.md#L152)):
  - [sheets.md](../X312/sheets.md) §1: on a compact normalization with reality involution, regular
    $K,F,A,\delta K,\delta A$ at ordinary places, $2KF=K^2+A^2+1$, $V=K-F+JA$, a common $v_0$ over zero and at
    most two affine principal parts at infinity, $V$ is a polynomial in the clock. This replaces the exceptional
    part of X152 P at $g_*=-1$. Its inputs still come from M, N (regular $K,F,A,Kp,KY$) and the order-two
    quadratic in $L$ (§3).
  - the projection $\mathcal L=(127\mathcal Q-56T\mathcal C+2\mathcal M+15\mathcal N)/15$ gives that common
    quadratic in 25 P and reads the logarithmic coefficient in 28 ([shared.txt](../X312/shared.txt),
    [onephase.md](../X312/onephase.md): one growing polarization already fails at 28's endpoint).
  - [mixedends.md](../X312/mixedends.md): field traces of derivatives cut L and N at order four, but still need
    the ordinary comparisons that supply the profiles.
  - [nonreal.md](../X312/nonreal.md), [clock.md](../X312/clock.md) lines 74–119: shorter O, conditional on K's
    sinusoidal product.
- **Exploratory, CLAIM only:** X312's "common treatment of all divergent ends" ([REVIEW line 204](../X312/REVIEW.md#L204)).
- **A structural difference.** 21 and 25 live on a compact curve over $\mathbb C$, where a global product argument
  makes sense. In 28 the field is finite over $\mathbb C(k,\xi)$ with $k,\xi$ independent: there is no compact
  curve over $\mathbb C$, and a regular product would be an element of the base, not a constant. Decide early
  whether the common argument is local (a projection), global on a curve over the base field, or two arguments.

## What is wanted

1. The common statement, its proof, and the exact interface each of 21, 25 (P5 version) and 28 must supply.
   Exact arithmetic for any coefficient it needs.
2. For each of 21, 25 and 28: which steps (letters J–Q, X151 J/L, X165 endpoint) and which Lean modules it would
   remove or shorten, with seconds from [M273 modules.tsv](../M273/modules.tsv) (overlapping home times, say
   so), against X313's ledger ([price.txt](../X313/price.txt)).

**If it works:** the theorem is already proved, so the question is what of the old case tree stays: the bounded
branch, the ordinary places away from the end, Q's exceptional $d_0$ and whatever hypothesis the new statement
assumes. Name them. **If it fails:** say which input (ordinary regularity, the count of principal parts, the
missing curve in 28) cannot be had without the profile calculations, with the computation or example that
shows it.

## Setup

Repository (main checkout), Opus xhigh, cores 2-3, 3 GB, 4 h. The lane has the cluster.

Running beside you: M296 (disk-metric invariants, X312 priority 2), M298 (regular continuation, priority 5),
M279 (X313's ending in Lean), M293 (touches X151's ratio $-1$ divergent-spin chart; read its notes, do not
edit), M292, M294.

## Reading

[sheets.md](../X312/sheets.md), [mixedends.md](../X312/mixedends.md), [onephase.md](../X312/onephase.md),
X313 [route.md lines 88–138](../X313/route.md#L88), the three statement files above, and X151 J and X152 J–P as
needed.
