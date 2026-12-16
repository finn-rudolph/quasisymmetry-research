STATUS 11:32 | now: implementing affine Laurent coefficients | since last: Q,C,M give elimination in both cases in scratch | next: verify with Lean and small Bézout certificates

Worktree X228 at d82601a. Use only lean-pressure with swarm/sw lean-pressure X228.
Read X151 I and L and reviews. For L take the signed scale λ=n/e so λ²=c, U=e y/c,
t=t₀/λ, i=I₂/λ, S=e²=5-2t-4U. Use M₁ as well as M₀ instead of invoking N₂.
The four profile-free polynomials from Q₁ (C₁ if b=0), C₋₁, M₀, M₁ have
no common root in (U,t,i), by scratch elimination (lean-pressure/scratch/try.py).
Plan direct integer Bézout combinations in place of resultants.
For both branches take Z=x or z and use the even k exponents in Q,C,M after
reducing Z². At a pole v(Z)=v(k)>1, so the even and odd coefficients separate.
No GAP identified. INBOX.md absent at launch.
