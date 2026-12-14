# Arbitrary pressure waveforms at the fourth-root scale

**CLAIM for review.** In [pair.md](pair.md), assume additionally
$$
              \|U-R(t)y,Z\|_{C^{2000}}=O(\sigma^{1/4}) .           \tag{1}
$$
Smooth convergence as in that file is still understood, with
no assumption of any expansion or of a rate for $\kappa$ or the
profile. No hypothesis on either waveform, including after division
by its amplitude, is needed. The derivative count in (1) is
deliberately generous.

Then with **any** two helicities, actual rotation follows except
possibly with
$$
       \boxed{\ \text{inner }D_3=(-3,1),\qquad
                    \text{outer }D_1=(-1,1).\ }                     \tag{2}
$$
As throughout, these mean the primitive reductions of
$(3,4m),(1,2m)$ in the linking marking. The limiting inner
radius must be positive, with Robin zeros of $D_1$ there and
$D_3$ at one. Moreover in terms of the two time-one sizes
$s_1,s_3$ defined below,
$$
                   \sigma\le C s_1^2 s_3 .                         \tag{3}
$$
Thus **all pairs force rotation** if the size in (1) is
$o(\sigma^{1/3})$. At $O(\sigma^{1/3})$ the exception (2)
requires, in addition, inner limiting radius below $e^{-4}$,
an intermediate $D_3$ Robin zero and both first mode sizes
comparable to $\sigma^{1/3}$. In particular the higher-frequency
escape from [wave.md](wave.md) cannot produce *any other ordering*
at the larger size (1). The proof exploits both traces to control
the inner high frequencies, and uses a separate calculation at
the outer boundary where a high waveform could remain large.

## 1. Scales and gauges

Suppose we have a sequence of asymmetric pairs as specified,
writing $\eta=\sigma^{1/4}$. By pair.md and [lattice.md](lattice.md)
the inner line is a fixed $D_p$ after subsequences and the outer
line is different and can also be taken fixed. Indeed (2) of
lattice.md and the size bound give a uniform upper bound on
the time generator, and the index bound there now bounds the
angular generator. The limiting inner radius $R$ is positive by
[inner.md](inner.md) and [tiny.md](tiny.md).

Use pressure (3) on the outer unit disk. First remove its stationary
physical translation $d$ by the similarity of tiny §2 with scale
one, and then absorb the constant mean of the boundary graph $q$
into $\epsilon$ by multiplying it by $1+\bar q$ and dividing
$U,Z$ by that factor and its square respectively. Transform the
other parameters and profile as in pressure §5. These constant
changes tend to the identity and preserve the translation anchor
and the smooth sizes. The new $\sigma$ has ratio tending to one
to the old one. Use the new parameters and $\eta$ from here on.
Thus $U=R(t)(y+Y)$, $\Pi Y=y\mathcal H q$, $\bar q=\Pi Z=0$
where the harmonic extension uses the new boundary graph.
The nonconstant part of the stationary strength at the boundary
has derivative in the mean input $q$ equal to the identity at
zero bending, for every small $\kappa$, since the seed with a
stationary relabeling has $S=|y+y\mathcal H q|^2/2$.
The linear terms in all nonzero time modes have zero mean.
Consequently $q=O(\eta^2)$ smoothly through the orders needed
here, by the actual constant boundary value. The means of the
geometry differ from their radial seeds by $O(\eta^2)$, as do
the true-angle coordinate map and the normalized label map
from pressure §4, with time shift $O(\kappa\eta^2)$.

We use ordinary smooth norms in the estimates. To indicate the
derivative margins, the first projections below may be bounded
through $C^{200}$ on each disk by the $K=200$ one-circle estimate
with at most 410 data derivatives and three more on the inputs.
Regauging and comparing true-coordinate maps needs fewer than
twenty extra derivatives for the finite variations used here.
The next use of that estimate can be at $K=60$ with data
order 130 and the final one at $K=16$ with data order 42.
The projection arguments for lattice.md and the weighted
arguments in §6 below use only smooth convergence at higher
orders, without the rate (1) at those orders.

Denote the two integer lines by $\mathcal L_o,\mathcal L_i$
(outer, inner). A fixed frequency always refers to a pair
$(j,n)$ in the rotation action of the labels and cell time.
Use $Y,Z$ as unknowns and $G$ for the oscillatory stress scalar
$$
                G=Q\left(\frac{F-S}{h(1+2\kappa S)}\right)
$$
in true angles. At either angular level $G$ is still supported
on its line. Removing the time mean there just subtracts a
constant since the line has nonzero time component. Such
a constant contributes nothing to stress by Gauss' theorem
on the divergence-free test fields. The same estimates below
apply to the oscillatory signal $QF$ in the true angles.

For $i=1,2,3$ define
$$
        s_i=|[y\cdot Y]_{-i,1}|_{r=1}
                              +|[A]_{-i,1}|
$$
using the outer true waveform $A$ of pressure §1. Thus $s_i=O(\eta)$.
Using only the endpoint displacement could lose a nonzero regular
mode if its displacement, rather than its strength, vanishes
at one.

## 2. Estimates through second order on the two disks

We detail the frequency controls used for the fourth-order
errors. All $O,o$ estimates on functions hold through fixed
smooth orders as described in §1, in particular in $C^1$
on a closed positive annulus containing both limiting radii
from the inside. Mean-zero time frequencies of the unknowns
are considered in their rotating frame.

* On the whole disk the part outside $\mathcal L_o$ and the
  six indices $\pm D_i$ is $O(\eta^2)$, including all its
  frequency tails. Linearize at the unbent seed with the
  **current** profile and $\kappa$ and constant target. This
  differential preserves every index. The nonlinear errors,
  including the angle composition error of the actual small
  waveform, are $O(\eta^2)$, and bending is $O(\eta^4)$.
  The linear target input drops out off the line. All anchors
  in this projection vanish, so [estimate.md](estimate.md)
  with the changes of pair §1 proves the bound. The same
  holds on the inner disk outside $\mathcal L_i$ and the
  six indices, by the constant rescaling and regauging of
  pressure §5. In the latter estimate the additional translation
  removed by the inner gauge is $O(\eta^2)$, as follows also
  from the whole-disk bound on the actual $(1,1)$ mode. If
  that mode lies on the outer line use its fixed-mode bulk
  estimate with zero anchor in pressure §6, with quadratic
  errors. The inner coordinate comparison consists of a
  stationary relabeling of size $O(\eta^2)$ apart from dilation,
  since the section is a level of $S$, the mean gauge correction
  is $O(\eta^2)$ and $\Pi Z=0$ throughout. The translation
  anchor on the restricted disk is therefore $O(\eta^2)$.
  The two estimates pass to common true coordinates by §1.
  As the lines meet only at zero, on the inner disk the **entire**
  oscillating variation except the six modes is $O(\eta^2)$.
  The true-coordinate signals inherit the corresponding estimates
  by Taylor expansion. In particular they have no linear mean
  contribution.

* On the full disk **each fixed** oscillatory index other than
  the six is $O(\eta^2)$, even on the outer line. Indeed add
  its actual outer strength to the bound when applying the
  linear one-circle estimate there. If its magnitude divided
  by $\eta^2$ were unbounded, divide instead by that magnitude
  to obtain a nonzero homogeneous limiting seed solution,
  with zero inner trace since this index lies off the inner
  line. This contradicts [stress §1](stress.md) and the
  translation normalization. The estimates here also apply
  to $j=0$ where the homogeneous signal is constant in space.

* The limits after division by $\eta$ have only the six
  frequencies. This holds on the entire disk by compactness
  in lower norms and the fixed-index bounds. At fixed indices
  outside the six, the oscillatory limits after division by
  $\eta^2$ are supported only on sums of two of the six.
  To check, the fixed-index equations with this division
  have just the quadratic sources of the first limit.
  On an ungenerated index at least one of the traces is zero,
  and coordinate changes make no contribution there since
  the maps of §1 differ from identity by $O(\eta^2)$ and
  the seed strength is stationary. The same seed argument
  therefore excludes it. On the inner disk this last limit
  assertion holds for the **whole** oscillatory remainder
  after removing the six modes, by the preceding uniform
  $O(\eta^2)$ estimate and compactness. It holds likewise
  off the outer line on the whole disk. The true-angle
  stationary geometry at degree two uses just the mean
  products of the first modes. For example, the mean
  displacement in a nonzero angular index is fixed by
  radial $S$ and radial area density as in cubic §1.
  In the original gauge the same support property follows
  from the mean boundary equation and harmonic extension.
  All these limits are statements on converging subsequences
  and apply also to smooth expressions of the fields using
  the corresponding frequency shifts.


## 3. Three sharper fixed-index bounds

The following bounds do not require a rate for convergence of the
profile or of $\kappa$. In a formula $O(s_i)+o(\eta^2)$ means
a bound by $C s_i+e_\eta\eta^2$ for some $e_\eta\to0$.
Use subsequences for normalized limits.

1. The $D_i$ variation and signal are $O(s_i)+o(\eta^2)$.
   Whenever $s_i\gtrsim\eta^2$, their limits after division by
   $s_i$ give a nonzero regular linear solution and its signal.
   Indeed in the fixed positive time-one equation the quadratic
   errors are now $o(\eta^2)$ since products of the first limits
   have time frequencies $0,\pm2$. Use the one-mode estimate
   with the endpoint displacement and strength, as in §2.
   Their normalized absolute values sum to one. This also
   proves the claim for any needed first-mode geometry.

2. On the whole disk if $2D_1\notin\mathcal L_o$, or on the
   inner disk if $2D_1\notin\mathcal L_i$, its variation and
   signal are
   $$
                        O(s_1^2)+o(\eta^3).                        \tag{4}
   $$
   At $s_1^2\gtrsim\eta^3$ the divided limits, using divisor
   $s_1^2$, solve the pure-square problem of [mixed §1](mixed.md)
   with zero trace at the circle used in this assertion.
   To verify the precision, take the actual fixed index
   $(-2,2)$ in the Taylor expansion about the current unbent
   seed. The linear term stays on the left. In the quadratic
   terms the two $D_1$ factors give the only sum of two of
   the six indices. A factor at one of the six paired with a
   different index beyond the six costs $o(\eta^3)$, because the
   latter is fixed and has odd time and thus is $o(\eta^2)$
   by §2. On the inner disk products of two remainders are
   $O(\eta^4)$. On the full disk a product of two outer-line
   frequencies cannot contribute to this off-line index.
   At least one remainder is therefore $O(\eta^2)$ and the
   other is $o(\eta)$ in smooth norms by compactness, giving
   $o(\eta^3)$ there too. All cubic terms at this frequency
   are $o(\eta^3)$ by parity of the limiting time-one terms.
   Higher terms are $O(\eta^4)$. These product tests apply
   to the boundary conversion too. One may use the true
   oscillatory signal in the boundary equation, whose
   differential in this index at the stationary seed is
   exactly that of the label signal. The estimates in §1
   justify this in ordinary smooth norms. The linear estimate
   with the forbidden trace now gives (4). For the inner
   chart the same argument uses its own exact zero trace,
   and changes back by the stationary regauging of §2.
   This changes a second time harmonic of order $O(\eta^2)$
   only by $O(\eta^4)$ apart from the constant normalization
   of radii and lengths, which is undone. The square of
   $O(s_1)+o(\eta^2)$ has error $o(\eta^3)$ relative to its
   $O(s_1^2)$ bound as used here.

3. The nonradial mean geometry in index $(2,0)=D_1-D_3$
   and its conjugate is
   $$
                        O(s_1s_3)+o(\eta^3).                       \tag{5}
   $$
   This refers to the true-angle displacement in the rotating
   frame and the corresponding geometric terms of the stress
   test after removing the frame shift. The bound holds
   throughout the disk. The quadratic terms in this index
   come only from $D_1,-D_3$, by the same product test as in
   item 2. The index is off the outer line, and the fixed
   partners of other first modes are again odd in time.
   The mean in the original gauge is determined by $q$.
   Its boundary equation has identity derivative there, so
   the same argument bounds the nonradial mean before
   conversion too. Thus (5) follows by shift equivariance of
   the conversion and the stress map. At $s_1s_3\gtrsim\eta^3$
   the limit using divisor $s_1s_3$ is the actual quadratic
   mean of cubic §1, including the pressure spacing and angle
   adjustment. One can equivalently compute it by requiring
   radial $S$ and radial $\mu$ in the true coordinates.
   All terms with a coefficient vanishing at $\kappa=0$
   in these estimates multiply the indicated products, or
   enter the small errors already bounded.

## 4. What the inner stress forces

Use the horizontal and vertical tests of [cubic §1](cubic.md).
In true coordinates, apart from $O(\epsilon)=o(\eta^4)$
smooth errors in the test vector or explicit frame corrections,
combine their section factors as a complex vector whose
leading expression is $\partial_\theta U^+$. Take the real
component for the vertical test up to sign, imaginary for the
horizontal test. At zero explicit bending the whole expression
has one frequency shift $B_+$ in front of a two-shift equivariant
map of the unknowns, also at nonzero $\kappa$. Indeed the planar
part of $X_\theta\times V$ in the moving frame has one planar
vector factor and otherwise scalars. In the coordinates of
stress §2, the complex combination simply uses the two components
of $L U_\theta-\kappa Z_\theta D$ with the corresponding phase
change, since the action derivative of a relabeling drops out
of the cross product. Here the original vector and scalar
are evaluated at the changed time. At zero bending $L=1+\kappa TZ$
and $D=TU$. Terms correcting the limit carry $\kappa$.
The zero-order section factor is $ir e^{i(\theta+t_B)}$.
Omit its product with $G_{-B_+}$ wherever testing a non-QA
torus. This product vanishes there. The remaining average
will be denoted by $P_{\rm act}$, a complex number depending
on radius. The stress identities require
$$
               a(S)^2 P_{\rm act}=i\sigma (J(r)+o(1))
                         +o(\eta^4)                                \tag{6}
$$
at each such selected radius, using $J(r)=\int_0^r z\rho(z)\,dz$
as in stress §2. Here and for differences of the identities,
the error in replacing the volume and the explicit geometric
corrections is small in $C^1$ on compact positive radius intervals.
This follows by the scaled volume Jacobian and differentiation
of the radial integral in the true coordinates.

On the inner disk split both $G$ and the geometry after removal
of the frame shift and seed into the six modes and the remainders
of §2. The remainders are $O(\eta^2)$ and their divided limits
have only even time frequencies. This includes the stationary
geometric terms. Thus the product of two remainders contributes
$o(\eta^4)$ to the average requiring an odd total time $-1$.
Two of the six modes cannot contribute either. For a single one
of the six, the other index must be that difference from $-B_+$.
An ungenerated fixed second mode here needs the sharper error
$o(\eta^3)$, not merely $o(\eta^2)$. It follows exactly as in
§3 items 2,3 on the inner disk whenever its trace is forbidden
there. For a second **scalar** mode whose trace is allowed
there, use the outer disk for item 2 or the same argument in
that fixed off-outer index. These statements use that an even
nonzero time has no exceptional kernel and all fixed odd
partners outside the six are $o(\eta^2)$.

Explicitly, the only possible sums of three of the six making
$-B_+$ have two negative times and one positive, with
$i+j+1=k$ for $i,j,k\in\{1,2,3\}$. Thus the modes must be
$-D_1,-D_1,D_3$. The scalar possibilities are $D_3,-D_1,-2D_1$,
since $G$ has no time mean. The matching geometric modes are
$-2D_1,D_3-D_1,D_3$. In the first case $p=3$ and we use
(4) on the inner disk. In the other two $p=1$, and for
$-2D_1$ use (4) on the outer disk. All other scalar indices
among these three are **exactly zero** on the selected torus
if not on its line, so their matching geometry is not needed.
Using §3 we obtain
$$
              |P_{\rm act}|\le C s_1^2s_3+o(\eta^4)
$$
and $P_{\rm act}=o(\eta^4)$ if $p=2$. Since the inner radius
has a positive limit, (6) proves $p\in\{1,3\}$ and (3).
In particular $s_1^2\gtrsim\eta^3$ and $s_3\gtrsim\eta^2$.
Both first modes now have nonzero divided limits. If $p=3$
and the outer line is not $D_1$, both first and doubled
$D_1$ traces vanish at both radii. By (4) on the whole disk
this is impossible, exactly as in pair §4. This proves (2)
in the case $p=3$. The rest rules out $p=1$.


## 5. The outer stress for $p=1$

In this section the outer line $\mathcal L_o$ is neither QA
nor parallel to any $B_++D_j$ for $1\le j\le3$. It cannot
be parallel to $B_+-D_j$, whose time index is zero.
Thus the coset of $-B_+$ relative to the outer line contains
none of the six modes and is nonzero. It may contain a
translation, but its anchor is zero. We first record a bound
on the whole disk for the part of the geometry in this coset,
always before the frame shift:
$$
   O(\eta^2)\ \text{in total},\qquad
   O(\eta^3)\ \text{outside the fixed sums of two of the six}.      \tag{7}
$$

The first assertion follows from §2. For the second, expand
the equations and the geometric map through quadratic terms
at the current stationary seed, with the oscillatory outer
waveform as a separate input. The map respects cosets at
zero bending. In the required coset a product of two
outer-line factors is impossible. A product with one such
factor uses the same desired coset in the other, so costs
$O(\eta^3)$ by the first bound. Among two off-line factors
we again have that bound unless both belong to the six
indices, by §2. The linear one-circle estimate on the
remaining projection proves (7) for the unknowns, hence also
for the geometric map. The projection removes just finitely
many exact indices within the coset, preserving uniformity.
Bending is smaller than the stated errors. The identical
argument applies to the signal in this coset.

At the outer level $G$ lies on $\mathcal L_o$. Its part there
outside the six modes is $o(\eta)$ by §2. Pairing it with
the tail in (7) therefore costs $o(\eta^4)$. For fixed sums
in (7) the partners have odd time frequency, hence cost
$o(\eta^2)$ outside the six by §2. This again gives
$o(\eta^4)$. For a scalar among the six, its partner in (7)
obeys the more precise bounds in §3 or the corresponding
$o(\eta^3)$ for ungenerated even indices, since the whole
coset is off the outer line. As in §4 the only possible
leading scalar among the six is $D_3$ or $-D_1$.
The latter is excluded since the outer line differs from
the inner one. Thus the outer stress requires
$\mathcal L_o$ to be $D_3$.

Now $p=1$ and the outer line is $D_3$. To compare the two
values even for merging radii, make the same stress expansion
on the whole positive interval, deleting the scalar $-B_+$
times the seed geometry as before. The pairs involving one
outer-line index are covered by (7), also when geometry is
on the outer line and the scalar is in the indicated coset.
If the removed seed leaves a small constant-index correction,
it is $O(\eta^2)$ and pairs with the fixed odd scalar at
$-B_+$ of size $o(\eta^2)$. If both indices are off the
outer line use the $O(\eta^2)$ estimates for the remainders
there and their even-time limits as in §4. Thus apart from
$o(\eta^4)$ errors in $C^1$, only the three pairings of
§4 occur. The sharp bounds (4),(5) on the whole disk apply
since $2D_1$ is outside the outer line. In particular their
normalized limits apply, as $s_1^2,s_1s_3\gtrsim\eta^3$
by (3) and $s_i=O(\eta)$.

Divide by $s_1^2s_3$. We obtain precisely the expression
in [cubic (1)](cubic.md) times the complex factor there,
with the two first modes normalized by $s_1,s_3$. Indeed
their pure double and mean are the limiting ones of §3,
and the unbent $\kappa$ corrections tend to zero in each
normalized term by the same product tests. The volume term
has constant multiplier $\lim\sigma/(s_1^2s_3)$ after
subsequences. Hence cubic §§1–4, including the difference
quotient if necessary, give a contradiction.

## 6. The exceptional outer lines and the cubic scale

For $p=1$ the remaining slopes $a/b$ in the notation
$\mathcal L_o\parallel(-a,b)$ are $-1$ (QA) and
$(j-1)/2=0,1/2,1$. The last one equals the inner line.
Take primitive generators. For $0,1/2$ the three integer
weights $w_i=bi-a$ are respectively $(1,2,3)$ and
$(1,3,5)$. Use the induction of pair §3 up to twice the
maximum weight, with bending cost $a+b$ and anchor
costs $w_i$. The least surviving cost has to be that of
$D_1$ by the doubled test and inner line. Thus the parameter
$u$ there has $u\asymp\delta_1^{1/w_1}=O(\eta)$.
In particular $\delta_3=O(\eta^3)$, impossible since
$s_3=\delta_3\gtrsim\eta^2$ off the outer line.

For QA the weights are $(2,3,4)$ and bending is retained.
The same proof gives $u^2\asymp\delta_1=O(\eta)$.
Consequently $\delta_3\gtrsim u^4$ and the third mode
survives at its own weight. In divided positive weights
through eight in the induction of pair §3, every surviving
coefficient must be generated from $D_1,D_2,D_3$ by sums
of **positive** weights. Indeed an input of opposite sign
would cost extra, the zero-weight background has the
stationary seed as its limit, and an ungenerated coefficient
would solve the homogeneous zero-trace problem with no
anchor. This induction is valid also for the true signal.
In actual frequency $D_3$ no nonlinear sum is possible by
time index. At $2D_3$ the only product is its pure square
by the two positive times and the extreme angular index.
The two forbidden traces at each order contradict wide.md.
This finishes the fourth-root assertion.

Finally at size $O(\sigma^{1/3})$ put $\eta=\sigma^{1/3}$
in §§1–2. The positive inner radius and fixed lines are
already known. The estimates in §2 still hold since bending
is $o(\eta^2)$. By (3), both $s_1,s_3$ are comparable to
this new $\eta$. The remaining outer line is $D_1$.
In its comparison with the inner $D_3$ the coset in (7)
can now contain a first mode, so we explain the change.
After removing the six, the high outer-line part of either
factor is $o(\eta)$ and its off-line partner outside the
six is $O(\eta^2)$. Partners in the six require only fixed
indices. The product of two off-line remainders costs
$O(\eta^4)$. These estimates apply throughout the interval,
so all non-fixed tails cost $o(\eta^3)$. For a fixed second
mode the global $O(\eta^2)$ limits of §2 suffice. The pure
$D_1$ square is fixed by the forbidden inner trace, and the
mean by the radial pressure spacing. Thus precisely the
same three cubic terms remain after division by $s_1^2s_3$,
with $C^1$ convergence. The comparison in cubic §§1–3,5
gives the additional zero and the radius bound stated above.


**Update.** The final $O(\sigma^{1/3})$ alternative here is
excluded by the mixed test in [reverse §7](reverse.md).

