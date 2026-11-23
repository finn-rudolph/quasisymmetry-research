# M79: E_T's kernel form in HomotopyContinuation.jl with the 36 entries of N as auxiliary unknowns (no expansion of
# N_ij w_j): unknowns e[1:5], w[1:4], g, s, n[1:36]; parameter h; equations EC9 (5), n_k - N_k(e, h, g, s) (36),
# sum_j n_ij w_j + vP n_i5 + vu n_i6 (6), v = (-2 e3_3, 2 e3_3 + g s).  Terms from terms.txt (export_terms.py).
using HomotopyContinuation, DelimitedFiles, LinearAlgebra
const MK = HomotopyContinuation.ModelKit

function build_system_aux(dir; only_base = false)
    D = readdlm(joinpath(dir, "terms.txt"), Int)
    @var e[1:5] w[1:4] g s h n[1:36]
    vars8 = [e; h; g; s]
    polys = Vector{Expression}(undef, 41)
    for k in 0:40
        rows = D[:, 1] .== k
        M = Matrix{Int}(D[rows, 2:9]')
        c = Float64.(D[rows, 10])
        polys[k+1] = MK.poly_from_exponents_coefficients(M, c, vars8)
        GC.gc(false)
    end
    only_base && return polys
    N(i, j) = n[6 * (i - 1) + j]
    vP = -2 * e[3]; vu = 2 * e[3] + g * s
    K = [sum(N(i, j) * w[j] for j in 1:4) + vP * N(i, 5) + vu * N(i, 6) for i in 1:6]
    A = [n[k] - polys[5 + k] for k in 1:36]
    return System([polys[1:5]; A; K]; variables = [e; w; g; s; n], parameters = [h])
end
