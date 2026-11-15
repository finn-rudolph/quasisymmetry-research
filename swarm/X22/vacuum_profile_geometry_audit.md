# Independent audit of the vacuum second-division curvature

Evidence: written analytic audit of `geometry.md`, conditional on its exact
rank inputs and the accepted X19 tail construction. The new analytic P2
first pair required for its incidence-family argument is proved separately
in `vacuum_profile_first_order.md`.

## 1. Why the projective mixed columns are H(t,e_i)

Let E be the original quadratic equation map, with J=DE(s0), H=D²E.
Choose independent rows defining the first manifold M and local coordinates
(s,a) on M with the symmetric-low manifold N={a=0}. The residual restricted
to M has form R(s,a)=A(s)a+Q_s(a,a)+O(a³). Its first blowup is

    F(s,r,eta)=R(s,r w(eta))/r
             =A(s)w(eta)+r Q_s(w(eta),w(eta))+O(r²).

At the exceptional seed A(s0)=0. After selecting independent first
derivatives of F, the resulting manifold P has a transverse-to-Dhat
coordinate h. Its h tangent has background component t and normal-vector
component e1; its first amplitude derivative r_h is zero, since the pure
Q column is independent of the mixed columns. The projective eta tangents
also have zero background and amplitude components at the base.

Differentiate F on P once in h and once in an eta direction representing
e_i modulo e. The leading normal-incidence derivative is H(t,e_i) in the
original equation target. Changes of normal frame contribute J times a
vector. Mixed changes of the background coordinates contribute H(e,t2)
with t2 in TN. A mixed change in the amplitude coordinate contributes
r_(h eta) Q. These terms disappear modulo

    im J+H(e,TN)+span{Q}.

There is no term H(e1,e_i) in this quotient computation. Such a term would
come from varying Q_s(w,w) in the expression r Q_s(w,w), and would have a
factor r_h or r_eta at the base; both vanish. The normal-frame derivative
e1 enters the second h derivative instead. Thus the projective derivative
classes of the second divided map are represented by H(t,e_i), as used
in `geometry.md`.

Because N is an actual zero manifold, H(t,t') lies in im J for t,t' in TN
(twice differentiate E|N=0). Therefore using all ker J rather than only
the two independent projective representatives in the quotient adds no
unwanted background columns; the e representative itself is already in A
because H(t,e) lies in im J by the first incidence equation.

## 2. Why the second curvature is R

Take an actual N-curve s(h)=s0+h t+h² s2+... and a normal representative
e(h)=e+h e1+h² e2+... . Along r=0 its normal incidence equation is
J(s(h))e(h)=0. Since E is quadratic, its h² coefficient is exactly

    J e2+H(t,e1)+H(s2,e).

Thus R=H(t,e1)+H(s2,e) is the correct curvature class. It is independent
of the choice of e1 modulo H(t,ker J), and of the actual N-curve's second
coefficient modulo H(e,TN). Amplitude-coordinate changes in P add the
already included pure column Q. These are exactly the correction spaces
used in the rank sequence A,C,C+Q,C+Q+R.

## 3. The computed s2 does not need a separate Cauchy theorem

The computation chooses s2 by

    J s2=-H(t,t)/2, delta u(s2)=0.

Although an arbitrary solution of the first equation need not be the
second coefficient of an N-curve, this stronger choice suffices for the
quotient. Since t is tangent to the embedded analytic N, an actual
N-curve with derivative t exists; let s2true be its second coefficient.
Both solve the same J equation. On N the low witness is Killing, so its
low strain vanishes identically; therefore s2true has zero low strain.
The computed s2 has all witness components zero and also has zero low
strain. Their difference lies in ker J with zero low strain. At the
present seed the accepted dimension/rank calculation identifies this
intersection with TN. Hence s2-s2true lies in TN and their R columns
have the same quotient class. No claim that the selected high-tail
representative itself integrates is necessary.

## 4. Persistence and scope

The second-division dimension argument requires an embedded 27-dimensional
family of G-zeros, not only the nonzero curvature column at one point.
The dual-number tail construction in `geometry.md` supplies it provided an
actual analytic first-order background/mode pair exists. That pair is X19's
screw-pitch formula for log, and Section 1 of `vacuum_profile_first_order.md`
for P2. The latter lifts to the full normalized witness equations through
f1=-phi h1; h1 is harmonic exactly. Its background direction is transverse
to the six-parameter exceptional family: |B|²|K|²=1+k² has derivative 2
at k=1, whereas it is identically 2 on that family.

These arguments justify cone exclusion at log and P2, conditional on the
listed exact rank certificates. They do not themselves exclude the
remaining zero-base-strain finite-stage direction. X19's recentering
argument does exclude that direction for jointly analytic parameter
families, or formal parameter series with analytic spatial coefficients
on a common neighborhood. It does not automatically yield a full finite
stage neighborhood theorem Z_L=N_L, nor an unrestricted theorem for wholly
formal spatial coefficients. Those distinctions must be retained.
