# mixed volume of supports given in a text file: one block per polynomial, lines "e1 e2 ... en", blocks separated by blank lines
using HomotopyContinuation
const MS = HomotopyContinuation.MixedSubdivisions
txt = read(ARGS[1], String)
blocks = split(strip(txt), r"\n\s*\n")
sups = Matrix{Int32}[]
for b in blocks
    rows = [parse.(Int32, split(l)) for l in split(strip(b), "\n")]
    n = length(rows[1])
    push!(sups, reduce(hcat, rows))
end
println("n = ", size(sups[1], 1), ", supports ", [size(s, 2) for s in sups])
println("MV ", MS.mixed_volume(sups))
