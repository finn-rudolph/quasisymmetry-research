# MV of all 5-subsets (or listed subsets) of supports in a file (blocks separated by blank lines)
using HomotopyContinuation
const MS = HomotopyContinuation.MixedSubdivisions
function combs(m, k)
    out = Vector{Vector{Int}}()
    function rec(start, cur)
        if length(cur) == k
            push!(out, copy(cur)); return
        end
        for i in start:m
            push!(cur, i); rec(i + 1, cur); pop!(cur)
        end
    end
    rec(1, Int[])
    return out
end
txt = read(ARGS[1], String)
blocks = split(strip(txt), r"\n\s*\n")
sups = Matrix{Int32}[]
for b in blocks
    rows = [parse.(Int32, split(l)) for l in split(strip(b), "\n")]
    push!(sups, reduce(hcat, rows))
end
n = size(sups[1], 1)
subs = length(ARGS) > 1 ? [parse.(Int, split(s, ",")) for s in split(ARGS[2], ";")] : combs(length(sups), n)
for S in subs
    t = @elapsed m = MS.mixed_volume(sups[S])
    println(join(S, ","), " ", m, " ", round(t, digits=2))
    flush(stdout)
end
