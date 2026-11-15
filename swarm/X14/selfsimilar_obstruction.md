# A restricted self-similar family is excluded already by Phi4

Consider the generic reflection-planar tower with t=1+s>0 and the exact data

    sigma=t^-1, kappa=k!=0, j1=j!=0, P1=P!=0,
    g2=g t^2, g4=h t^4,
    c2=c3=c4=c5=0, j3=j5=0,
    lambda2=lambda4=P3=0.

All symbols g,h,P,k,j are real constants. This is a restricted local
family, not a coordinate normalization of arbitrary S5 data. In particular
the g2 choice is a physical restriction beyond the local phase freedom.

For this family the derivative of Phi3 is

    d_s Phi3 = t sin(z) *
      [-4 P k^4 + 2 P k^2 + 12 g k^2 + 3 k^2 + 3]/(2 k^4).

Thus Phi3 requires

    g=(4 P k^4-2 P k^2-3 k^2-3)/(12 k^2).

On making this substitution, the next equation is exactly

    d_s Phi4 = sin(2z) *
       [-2 j^2(P^2 k^8+k^4-k^2-2)/k^2
        -3 P(k^2+1)t^2/k^2].

The functions 1 and t^2 are independent on an open t interval. Since
k is real nonzero, k^2+1>0, so vanishing forces P=0, contrary to the
hypothesis. Equivalently, at s=0 the first derivative of the sin(2z)
coefficient is -6P(k^2+1)/k^2, nonzero. Thus retaining the necessary
Phi3 coefficients and Phi4 through degree two already detects the
obstruction; no S5/K30 calculation is required in this particular family.

The formulas are obtained by finite exact Laurent/Fourier arithmetic in
Q(i)[t,t^-1,exp(iz),exp(-iz),g,h,P,k,k^-1,j]. The complete construction is
`selfsimilar_exact.py`: it reconstructs X2,...,X5, and checks E_z=0,
c=0 at each radial order >=2, J_n=0, and even mean force balance exactly.
`selfsimilar_eliminate.py` groups Fourier/time powers and eliminates g.
Artifacts: runs/selfsimilar_equations.json, selfsimilar_eliminate.txt,
selfsimilar_factored.txt. An independent comparison to the X1 modular
Taylor tower passed all general Phi2..Phi6 equations at K16/K30 over
both primes (runs/check_selfsimilar.txt). The broader interval-level
proof with arbitrary g2 is in circular_profile_obstruction.md.

This excludes no general planar S5 jet, no other sigma/kappa profile,
and no nonplanar stratum. The axis in this restricted test is a local
circle segment with nonconstant speed; no periodic closure was assumed.
