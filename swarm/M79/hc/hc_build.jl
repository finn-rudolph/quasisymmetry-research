# M79: build E_T's kernel form (11 x 11, parameter h) in HomotopyContinuation.jl from terms.txt (export_terms.py)
using HomotopyContinuation, DelimitedFiles, LinearAlgebra
const MK = HomotopyContinuation.ModelKit

function build_system(dir)
    D = readdlm(joinpath(dir, "terms.txt"), Int)
    @var e[1:5] w[1:4] g s h
    vars8 = [e; h; g; s]
    polys = Vector{Expression}(undef, 41)
    for k in 0:40
        rows = D[:, 1] .== k
        M = Matrix{Int}(D[rows, 2:9]')
        c = Float64.(D[rows, 10])
        polys[k+1] = MK.poly_from_exponents_coefficients(M, c, vars8)
    end
    N(i, j) = polys[5 + 6 * (i - 1) + j]
    vP = -2 * e[3]; vu = 2 * e[3] + g * s
    K = [sum(N(i, j) * w[j] for j in 1:4) + vP * N(i, 5) + vu * N(i, 6) for i in 1:6]
    F = System([polys[1:5]; K]; variables = [e; w; g; s], parameters = [h])
    return F
end
