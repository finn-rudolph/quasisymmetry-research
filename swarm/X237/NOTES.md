STATUS 10:51 | now: checking final build | since last: h1_velocities and h1_chart have just standard axioms | next: full pressure check and report

I am working in lean-pressure on the dedicated X237 worktree branch, from 995330f.
The assigned velocity lemma is proved in d59317a. The six HorizonVelocity modules
prove the scaled pivot estimates and all tests in the original subring.
The kernel checks a bound on the k exponents after Shell.lower. Both k²Z and k²c²
are normal. The proof for the generators clears only u, retaining both signs at once.
The extra hypothesis on 1+4u is unused. The other two X213 targets are separate.
No GAP found.

The sandbox mounts the main Git index for this worktree read-only. Use Git with
named paths to commit, then swarm/sw sync X237 on a scratch copy of the updated index.
