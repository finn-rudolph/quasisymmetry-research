# A thirty-dimensional exceptional family inside the stage-10 tail manifold

Evidence: **LEMMA, written real analytic proof.** This is a finite-jet
statement. Its inputs are the proved X15 exact tail-family construction,
M18 Lemma 2's explicit transfer formula, and X17 translation.md
Proposition 4. No sampled rank or unproved genericity statement occurs
in the construction.

Notation: E_L is the full normalized vacuum witness equation map,
Z_L=E_L^{-1}(0), and J_L its Jacobian. A level j consists of
(chi_j,u_(j-1)); bilinear terms at equation level k pair levels i,j
with i+j=k+1. Set L=10. Let s_* be the inverse-Gaussian symmetric seed
of translation.md. Let N_10 be X15's exact manifold of stage-10 zeros
with symmetric stage-8 projection; dim N_10=44.

**Lemma.** Near s_* there is an embedded real analytic manifold
D subset N_10 of dimension 30, containing s_*, such that at every
z in D the kernel of J_10(z) contains a vector with nonzero
base-point strain. Consequently that vector lies outside T_z N_10.
The same conclusion holds near any point of the explicit exceptional
translation family for which the retained normalizations below are
regular; all are regular near s_*.

## 1. Base family and normalization of its extra linearized mode

By translation.md Proposition 4, the exceptional translation germs
form a locally embedded ten-dimensional analytic family A, already
embedded by stage 4. Each member s carries a smoothly selectable
analytic solution e_s of the full linearized equations with
nonzero base strain. Choose the normalization of the scalar c in
Proposition 1 so this strain stays nonzero near s_*.

The map from A to the stage-1 symmetric data is a submersion of
rank five. Indeed the stage-1 solution data are (B0,K0) subject only
to K0.B0=1, with K0 nonzero. They have five dimensions. In A, K0
is an arbitrary three-vector, and the complex q0 parametrizes both
components of B0 perpendicular to K0; its parallel component is
fixed by K0.B0=1. These are exactly five independent parameters.

Therefore a smoothly chosen tangent vector t_s to A has the same
level-1 component as e_s. Replace e_s by e_s-t_s. The result still
solves the full linearized equations, still has nonzero base strain
(all symmetric tangents have zero strain), and now satisfies

    (e_s)_1=0.                                         (1)

This normalization is essential: it makes the highest-level tails
invisible to the extra mode at stage 10.

## 2. Five extendable level-9 directions without a B component

Choose, analytically in s, the real normal form of M18 Lemma 2:

    B0=e_z,   u0=(a,0,1),   a!=0.

The U hypothesis gives H13!=0 in this normalization. The level-9
symbol kernel K_9 is the direct sum of three subspaces:

    stream: dim 10,
    A: dim 2,
    B: dim 2.

The notation A here is M18's two-dimensional symbol part, unrelated
to the exceptional base manifold A above. Explicitly, in these
normal coordinates and with D=a partial_x+partial_z,

    stream: chi=0, u=(psi_y,-psi_x,0), psi in P_9(x,y);
    A: chi=f harmonic homogeneous in (x,y),
       u=(a z f_xx,a z f_xy,-a f_x);
    B: chi=g(y,x-a z) harmonic homogeneous, u=0.

Let T_s:K_9 -> genuine level-10 conditions be the first transfer.
At zero base strain M18 proves that its image is exactly
P_6(x,y), of dimension seven. Its restriction to stream is onto,
and its A image also lies in P_6(x,y). Define

    H_s = ker(T_s) intersect (stream direct-sum A).       (2)

Then dim H_s=(10+2)-7=5. These spaces form an analytic vector
bundle near s_*, because the ranks in (2) are constant. Concretely,
three directions are the stream kernel and two are A directions
corrected by suitable stream elements. No B direction is included.

For each h in H_s, X15's exact tail construction supplies a
level-10 correction q_s(h), linear in h, such that for every
k in K_10,

    z(s,h,k)=s+h+q_s(h)+k                              (3)

is an exact stage-10 zero. The symbol kernel K_10 has dimension 15.
All these choices may be made analytically using constant-rank
right inverses. Equation (3) depends on the exceptional base's
stage-8 jet, the five coordinates of h, and the fifteen coordinates
of k. Successive projections through levels 8,9,10 recover those
parameters; thus its image is embedded and has dimension

    10+5+15=30.                                        (4)

It lies inside N_10 because its stage-8 projection is symmetric.
The symmetric stage-10 extension s in (3) is the unique member of
the chosen analytic exceptional germ family selected by its base
parameters; no arbitrary symmetric extension is being counted.

## 3. The extra linearized mode extends along the family

Fix s,h,k in (3), and start from the normalized mode e_s of (1).
Since J_10(s)e_s=0, the residual J_10(z)e_s is the polarization
between e_s and the background increment h+q_s(h)+k.

The level bookkeeping makes this exceptionally simple:

- h has level 9, and (e_s)_1=0; only h paired with (e_s)_2 can
  contribute through equation level 10.
- q_s(h) and k have level 10; their only possible retained pairing
  would be with (e_s)_1, so neither contributes.

Thus J_10(z)e_s vanishes through level 9 and has only a level-10
residual. The genuine obstruction of that residual is precisely

    (delta T_s[(e_s)_2]) h,                            (5)

because the symbol is fixed when the level-1 variation is zero.
Here T is affine in the second jet, so delta T is its ordinary
linear derivative. The level-2 witness equations are linear in
the second jet once level 1 is fixed, hence s_2+epsilon(e_s)_2
remains valid second-order data for every epsilon.

For every valid second jet with these fixed first-order data,
M18's explicit transfer formulas put BOTH the stream and A images
inside P_6(x,y), independently of the strain. Therefore their
derivatives also lie in this fixed space. Because h has no B
component, (5) belongs to P_6(x,y)=im T_s.

Choose r_9 in K_9 so that

    T_s r_9=-(delta T_s[(e_s)_2])h.                     (6)

Such a choice exists and is analytic, since the stream restriction
of T_s is onto. The variation e_s+r_9 still solves the linearized
equations through stage 9. At stage 10 its genuine obstruction is
zero by (6). The divergence syzygies also vanish, as they do for
every lower-stage linearized solution. Completeness of the
symbol compatibility map therefore supplies a level-10 correction
r_10 cancelling the full residual.

There are no hidden tail interactions in this step. Pairing r_9
or r_10 with the level-9 or level-10 background increments first
occurs above level 10. Thus J_10(z)r_j=J_10(s)r_j for the retained
equations, and the preceding calculation is exact, not merely
first order in the tail parameters h,k.

We have constructed

    e_z=e_s+r_9+r_10 in ker J_10(z).                    (7)

The corrections are confined to levels 9 and 10, so the base strain
of e_z is the nonzero base strain of e_s. Every tangent to N_10
has zero base strain, since its stage-8 projection is symmetric.
Hence e_z is transverse to T_z N_10. Equations (3)-(7) prove the
lemma.

## 4. Why the restriction to five tails matters

At a symmetric seed the full extendable level-9 space ker T_s has
dimension seven. The two omitted B directions have zero transfer
only because the seed strain is zero. M18 gives their exact
transfer under a strain perturbation (s,t): for
zeta=i x+sqrt(1+a²)y-i a z,

    T(zeta^9)=-4 i a *9*8*7
        [-(a²+2)s+2i sqrt(1+a²)t] zeta^6.

Modulo P_6(x,y), this map has real rank two for every nonzero real
strain. Consequently it cannot generally be cancelled by (6).
Adding all seven level-9 tails would therefore incorrectly claim
a 32-dimensional exceptional family. The exact construction uses
five, plus all fifteen top-symbol directions, giving thirty.

This file constructs only a locus where the extra linearized mode
exists. Nonlinear rigidity follows only after combining it with
the separately certified mixed and pure quadratic ranks and the
divided-equation implicit-function argument; those are not assumed
in this lemma.
