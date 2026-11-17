# HomotopyContinuation.jl on the core of (AX)(i) at a rational parameter point.
# usage: julia -t 6 hc_i_slice.jl runs/core_i_1_6_1.jl
include(ARGS[1])
using LinearAlgebra
vars = [a2v, nr2, ni2, nr3, ni3]
s9 = [F[i] for i in eachindex(F) if stages[i] <= 9]
s10 = [F[i] for i in eachindex(F) if stages[i] == 10]
println("stage <= 9: ", length(s9), " polys; stage 10: ", length(s10))
sys9 = System(s9; variables = vars)
println("overdetermined stage-9 system: ", size(sys9))
t0 = time()
res = solve(sys9; show_progress = false)
println(res)
println("time ", time() - t0)
sols = solutions(res; only_nonsingular = false)
println("solutions: ", length(sols), "  real: ", length(real_solutions(res)))
ev10 = System(s10; variables = vars)
resid = [norm(ev10(s)) / (1 + norm(s))^4 for s in sols]
println("min / median scaled residual of the stage-10 conditions on the stage-9 solutions: ", minimum(resid), " / ", sort(resid)[div(length(resid) + 1, 2)])
nrm = sort([norm(s) for s in sols])
println("norms of the solutions: min ", nrm[1], " median ", nrm[div(end + 1, 2)], " max ", nrm[end])
