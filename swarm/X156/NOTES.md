STATUS 04:00 | now: candidate circularity proof with arbitrary means | since last: absorbed both current terms in X62 affine chart and found square-root obstruction even at pole cancellation | next: write self-contained proof and exact checks
# X156 lane notes

Start 2026-12-13 03:57 EST. Finish by 08:57 EST. No cluster requests. Use SW_MEM_GB=2 via swarm/sw run X156. Work only here. Initial branch check was made before reading the lane rules. All syncs use swarm/sw.

The goal is circularity in [BRIEF.md](BRIEF.md). Use the sign and shear in [brief/pilot.md](brief/pilot.md). [Q5](../../rounds/R22/strategy/REVIEW.md) supplies the smooth reduction and first moment. Adapt [X62](../X62/lane/result.md#algebraic-dimension-of-the-fixed-moment-equations) to the second moment including current and both means. No sign or profile restriction appears needed.

## Candidate proof outline, CLAIM

Use the pilot's notation. Set P(t)=3/A0 times (b+3ct+3dt²+et³), α,β the two subtractions after scaling. With a=S', Φ=a'=w P'(m)/3+p3/w−α and Ξ=T'+mΦ=wP(m)+P''(m)/(6w)−β−αm. For nonconstant P of degree n=1,2,3 the leading m coefficient of Ξ is nonzero as a function of variable w. As in X62, first force the state to transcendence degree ≤2 by solving for h', differentiating, and comparing the same two terms at m infinity. Current only shifts the lower h coefficients, leaving degree five against degree 2n.

Use X62's r, ζ=m−i/w, horizontal momentum Y=2wy and N=w'. A=−iNr Yddot, J=16(G−C Y/2−i a)=K+A+Ydot(Y−rYdot)+σ(Y−rYdot)+μ rYdot, K=32E²−8λ²E, σ=−4λ−8C, μ=−8C. The dot equations in X62 (9) retain the subtractions −β−αζ. At ζ infinity over C(r), Y~D ζ^ℓ. Leading shapes unchanged.

* For D constant or ∝r set q=Y+μE+σr. Then J+μ(E−r)Ydot = K−σμE+A+qdot(q−r qdot). Its adjusted derivative after division by w adds only μ Yddot/4, strictly below the decisive degree since Yddot=iA/(Nr). Factor q=U+Vr with UV=−(K−σμE), including zero product by using the large factor only. X62's B comparison works.
* For D ∝√r, work in original Y, Z=Y/√r, B=Z Zdot. The linear term in J is (σ+μ)Y/2+(μ−σ) r^(3/2)B/Z. The Euler operator bounds deg B by max(0,n−1−ℓ). If the Y term occurs the derivative of √r/w has a double pole at r=E against a regular right side. Otherwise ℓ≥n and X62's B0 still holds. J0(E) can now vanish but then (J0/w)'=2/7, incompatible with 2 plus zero or a nonconstant affine function divided by √r.
* On the resulting algebraic arc all pole orders in X62's meromorphic step look unchanged. At higher poles of the time form with w→∞, the subtractions on dividing by w are smaller than the decisive order after boundedness of m and j>2. Hence S constant. Can use Q5's closing argument, or show no mixed arc by (m−a)^2+(ν−d)^2=R² from Φ=0 versus m'=ν(h+cν) at constant h, giving an impossible polynomial. Constant P is the already covered Q5 case.

Need to finish checking details from the frame forward and write the full argument. No assertion of independent review.
