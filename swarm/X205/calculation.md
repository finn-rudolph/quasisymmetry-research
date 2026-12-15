# Direct slice calculation for X157 §§2–3

The Lean proof starts at [SliceDriftClose](../../lean-pressure/QS/Proofs/SliceDriftClose.lean).
It uses the residuals of the travelling wave to avoid constructing the motion
of a reference curve. Work in the original chart (l,x,t), with D, T denoting l
and t derivatives. Write

    b=H_x, u=H_t, h=H_xx, F=(1+x)², λ=-tΛ, ∂=∂x-λD,
    V=DX, Q=DV, P=∂X, B=TX, W=gV-uP+bB, g=q-λu,
    w=B², n=1/w, z=n Dw/2, τ=n B·DQ, y=τ-I, s=n B·P.

Here B denotes a coordinate vector and W the magnetic field divided by F.
Area ensures w>0. I=Λ(0), P₀=p_H(0). Exact chart identities include

    ∂V=DP, ∂B=TP+(Tλ)V, [∂,D]=0, TV=DB,
    F W²=1, F det(P,B,V)=1, F W·V=a, F W·P=λ(1-a)+ρb, F W·B=xΛ+ρu,
    ag=1-Λxb+λ(1-a)u.

Read equalities initially modulo errors on x=0 that, together with their T
derivative, are O(δ), including any fixed number of D derivatives. Here
δ²=H²+b²+u²+(Tb)²+(Tu)². Thus x=H=b=u=0, a=g=1, ∂g=0, a_H=-2I-P₀,
2Λ+tΛ_t=2I by force. These rules are implemented by the two ideals in
[SliceDriftIdeal](../../lean-pressure/QS/Proofs/SliceDriftIdeal.lean).
Multiplication by any smooth chart function preserves the estimates by
compactness on a period. The D-stable part is the intersection of all
finite prolongations by D. We retain one T derivative by taking one more
prolongation by T. No derivatives in x may be taken after reduction.
We have W=V, V²=1, V·P=V·B=0, det(P,B,V)=1. The ∂ derivative of the norm
gives V·DP=-1, hence Q·P=1. Also Q·B=0. Thus Q=B×V and B=V×Q,

    P=nQ+sB, Q²=w, DQ=-wV+zQ+τB, DB=-τQ+zB.

Subtract the T derivative of F W·P from the ∂ derivative of F W·B. This gives
∂W·B-TW·P=Λ-Tλ=2I. Substitution yields

    Ds+h-2s Tb+(s²+n²)Tu+2ny=0.                       (1)

From now on work modulo O(δ) with any fixed number of D derivatives, dropping
Tb,Tu. At this level ρ also vanishes. Only the order-zero relative bound is
needed, since qDρ=uρ_x−bρ_t by transport and q−1 already belongs to the
D-stable ideal. The terms in ρ in (1) canceled or had a factor of b or u.
Apply T to the stronger identities above. Write

    p=-Dτ-2zτ, q₁=Dz+z²-τ²,
    TQ=D²B=wτV+pQ+q₁B, TB=-zwV-q₁Q+pB.
    Tw=2pw, Tz=Dp, Ty=Dq₁+wz.

From P·Q=1 and V·P=0 get TP·Q=-p-swq₁, TP·V=-α with α=DB·P=-τ+swz.
Differentiate the area by ∂ to get Q·∂P+n TP·B-s TP·Q=-1. Therefore

    Ts=-1-Q·∂P-2sp-(s²w+n)q₁.

Put C=∂W=DP+hB=-V-(zn+sτ)Q+((2I-τ)n+sz)B. Differentiating the covariant P,
norm and ag equations gives V·∂P=-C·P, V·∂²W=3-C², ∂²g=(2I+P₀-2Λ)h.
But V·∂²W=∂²g-D(C·P)-Q·∂P+2h(-α+Tλ). Hence

    Q·∂P=C²-3-D(C·P)+h(P₀-2I)-2hα,
    C·P=-zn-2sy+s²wz, C²=1+(z²+(I-y)²)n+4sIz+s²w(z²+τ²).

Substitute Ds=-h-2ny to obtain Ts=1-hP₀+n(4yτ-2Dz). Together with T of (1)
this gives the required row

    w(Th-2s T²b+(s²+n²)T²u)+4 DE=0, E=z²+y²+w/4.    (2)

## Propagation by the wave residuals

For v from the travelling wave let A=v+2I, M=T+AD,

    R=Dz+(v-2y)y+w/4, S=Dy-(v-2y)z, DE=2zR+2yS.

Both R,S vanish on the axis. Since p=-S-Az and q₁=R+E-w/2-Ay-I²,
Mz=-DS, My=DR+DE, Mw=-2wS modulo O(δ). Thus

    MR=-D²S+(v-4y)(DR+2zR+2yS)-wS/2,
    MS=D²R+4zDR+v DS+2Dz R+2Dy S+2z(2zR+2yS).

For e=w(R²+S²) and j=w(-2R DS+2S DR+(v-4y)R²+v S²+4z R S)-A e,
Te-Dj has no derivatives of R,S by Dw=2zw. It is bounded by C(e+δ²), using
the two O(δ) errors multiplied by R,S and compactness on a period. See
[Wave.balance](../../lean-pressure/QS/Proofs/SliceDriftBalance.lean).

Take Z=∫(e+δ²) dl over a period of length L and a=(Th,T²b,T²u). Periodicity of
j and Young's inequality give |Z'|≤CZ+2L‖a‖². The square of (2) bounds the integral
of the squared linear combination of a by CZ. Its lower bound m‖a‖² with m>0
follows from independence at t=0, continuity and compactness on a unit sphere.
Thus |Z'|≤C'Z. The initial wave, critical point, diagonal and L condition yield
Z(0)=0. Gronwall on both sides gives Z=0 and hence LH²≤Z=0. See
[propagate](../../lean-pressure/QS/Proofs/SliceDriftIntegral.lean).
