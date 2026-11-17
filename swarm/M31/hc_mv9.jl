# mixed volume of the pure stage-9 square system of (AX)(i) and of the sub-systems on coordinate hyperplanes
include(ARGS[1])
sys = System(S9; variables = vars)
println("stage 9: ", length(S9), " polys in ", length(vars), " unknowns; degrees ", [HomotopyContinuation.ModelKit.degree(f) for f in S9])
println("mixed volume (torus): ", mixed_volume(sys))
# supports
sup = [Set(collect(eachcol(support_coefficients(System([f]; variables = vars))[1][1]))) for f in S9]
println("support sizes: ", [length(s) for s in sup], "; constant term present: ", [zeros(Int32, length(vars)) in s || zeros(Int, length(vars)) in s for s in sup])
