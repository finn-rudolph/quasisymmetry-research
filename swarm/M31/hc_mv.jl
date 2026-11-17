# mixed volumes of the square subsystems of the stage <= 9 core of (AX)(i) at a rational parameter point
include(ARGS[1])
function combinations(v, k)
    out = Vector{Vector{Int}}()
    n = length(v)
    function rec(start, cur)
        if length(cur) == k
            push!(out, copy(cur)); return
        end
        for i in start:n
            push!(cur, v[i]); rec(i + 1, cur); pop!(cur)
        end
    end
    rec(1, Int[])
    out
end
vars = [a2v, nr2, ni2, nr3, ni3]
idx9 = [i for i in eachindex(F) if stages[i] <= 9]
println("stage <= 9 polys: ", idx9, "  stages ", stages[idx9])
for c in combinations(idx9, 5)
    sys = System(F[c]; variables = vars)
    mv = try mixed_volume(sys) catch e; -1 end
    println("subset ", c, ": mixed volume ", mv, "   degrees ", [HomotopyContinuation.ModelKit.degree(f) for f in F[c]])
    flush(stdout)
end
