# Last updated 2026-11-23 18:24 by M84 (Claude Opus 5.5)
# M84 task 4: Groebner.jl trace learn/apply on msolve inputs (Groebner.jl 0.10.11, default Julia 1.12 environment).
# Usage (from the repository root):
#   julia -t <threads> swarm/M84/gb_trace.jl <mode> <learn.ms> <apply.ms> [<apply.ms> ...]
#   mode: plain (groebner on each file), trace (learn on the first file, apply twice on each further one), all (both,
#   with basis comparisons; for small tests)
# Every .ms file must be in the strict format of qslib.msolve (lint it first) and declare the same variables.
# Steps, each with wall time and Sys.maxrss() (peak RSS of the process so far):
#   (0) warm-up on a tiny system of the same element types (JIT compilation; not timed as work);
#   (1) groebner at the learn prime: a plain F4 run, the analogue of msolve -g 2;
#   (2) groebner_learn at the learn prime; trace statistics: F4 iterations, rows of the lower (S-pair) part built in
#       learn and kept for apply (the rows that did not reduce to zero), rows of the upper (reducer) part;
#   (3) for each apply input: groebner_apply! (flag, basis) and then groebner (a plain run) on the same input;
#       the two bases are compared.
# The answer printed is UNIT when the reduced basis is {1}. Ordering: DegRevLex in the order of the variables on
# line 1 (msolve's DRL, first variable largest). Linear algebra: Groebner.jl's default (:auto) for groebner; learn and
# apply use their own deterministic-structure linear algebra.
using Groebner

function parse_ms(path)
    lines = readlines(path)
    vars = String.(strip.(split(lines[1], ',')))
    p = parse(Int, strip(lines[2]))
    idx = Dict(v => i for (i, v) in enumerate(vars))
    n = length(vars)
    monoms = Vector{Vector{Vector{UInt32}}}()
    coeffs = Vector{Vector{UInt64}}()
    for s in split(join(lines[3:end]), ',')
        s = strip(s)
        isempty(s) && continue
        terms = String[]
        cur = IOBuffer()
        for (k, ch) in enumerate(s)
            if (ch == '+' || ch == '-') && k > 1
                push!(terms, String(take!(cur)))
            end
            write(cur, ch)
        end
        push!(terms, String(take!(cur)))
        d = Dict{Vector{UInt32}, Int}()
        for t0 in terms
            t = t0
            sgn = 1
            if t[1] == '+'
                t = t[2:end]
            elseif t[1] == '-'
                sgn = -1
                t = t[2:end]
            end
            c = BigInt(1)
            e = zeros(UInt32, n)
            for f in split(t, '*')
                if all(isdigit, f)
                    c = mod(c * parse(BigInt, f), p)
                elseif occursin('^', f)
                    v, x = split(f, '^')
                    e[idx[v]] += parse(UInt32, x)
                else
                    e[idx[f]] += 1
                end
            end
            d[e] = Int(mod(get(d, e, 0) + sgn * c, p))
        end
        ms = [e for (e, c) in d if c != 0]
        sort!(ms)                                   # canonical term order (lexicographic on exponent vectors)
        push!(monoms, ms)
        push!(coeffs, [UInt64(d[e]) for e in ms])
    end
    return vars, p, monoms, coeffs
end

isunit(gbm) = length(gbm) == 1 && length(gbm[1]) == 1 && all(iszero, gbm[1][1])
answer(gbm) = isunit(gbm) ? "UNIT" : "BASIS($(length(gbm)) elements)"
gb(x) = round(x / 2^30, digits = 2)

function trace_stats(wt)
    tr = first(values(wt.recorded_traces))
    infos = tr.matrix_infos
    nlow = sum(i.nlow for i in infos)
    kept = sum(length, tr.matrix_nonzeroed_rows)
    nup = sum(i.nup for i in infos)
    maxcols = maximum(i.ncols for i in infos)
    return "F4 iterations $(length(infos)); lower rows built in learn $nlow, kept for apply $kept " *
           "($(round(100 * (1 - kept / max(nlow, 1)), digits = 1)) % dropped: reduced to zero); upper rows $nup; " *
           "max columns $maxcols"
end

pr(xs...) = (println(xs...); flush(stdout))

function warmup(n, p)
    r = Groebner.PolyRing(n, Groebner.DegRevLex(), p)
    z = zeros(UInt32, n); a = copy(z); a[1] = 1; b = copy(z); b[n] = 1
    wm = [[a, z], [b, z]]; wc = [UInt64[1, 1], UInt64[1, 2]]
    Groebner.groebner(r, wm, wc)
    t, _, _ = Groebner.groebner_learn(r, wm, wc)
    Groebner.groebner_apply!(t, r, wm, wc)
end

function plain(f)
    vars, p, m, c = parse_ms(f)
    ring = Groebner.PolyRing(length(vars), Groebner.DegRevLex(), p)
    t = @elapsed (gm, gc) = Groebner.groebner(ring, m, c)
    pr("STEP groebner $(basename(f)) p=$p: $(round(t, digits = 1)) s, $(answer(gm)), maxrss $(gb(Sys.maxrss())) GB")
    return gm, gc
end

# modes: plain (a plain groebner run on each file), trace (learn on the first file, apply twice on each further
# file), all (plain, learn and apply on everything, with basis comparisons; for small tests)
function main(args)
    mode = args[1]
    files = args[2:end]
    pr("Groebner.jl $(pkgversion(Groebner)), Julia $(VERSION), threads $(Threads.nthreads()), mode $mode")
    vars, p1, m1, c1 = parse_ms(files[1])
    pr("input $(basename(files[1])): $(length(vars)) variables, $(length(m1)) polynomials, $(sum(length, m1)) terms")
    warmup(length(vars), p1)
    pr("after warm-up: maxrss $(gb(Sys.maxrss())) GB")
    if mode == "plain"
        foreach(plain, files)
        return
    end
    g1 = mode == "all" ? plain(files[1]) : nothing
    ring1 = Groebner.PolyRing(length(vars), Groebner.DegRevLex(), p1)
    # low-level interface: learn returns (trace, gb_monoms, gb_coeffs); apply returns (flag, gb_coeffs), the monomials
    # of the applied basis being the learned support trace.gb_support
    t = @elapsed begin
        trace, glm, glc = Groebner.groebner_learn(ring1, m1, c1)
    end
    pr("STEP learn p=$p1: $(round(t, digits = 1)) s, $(answer(glm)), maxrss $(gb(Sys.maxrss())) GB")
    g1 === nothing || pr("COMPARE learn basis == plain basis at p=$p1: $(Set(zip(glm, glc)) == Set(zip(g1...)))")
    pr("TRACE $(trace_stats(trace)); trace size $(gb(Base.summarysize(trace))) GB")
    for f in files[2:end]
        v2, p2, m2, c2 = parse_ms(f)
        @assert v2 == vars "variables differ"
        pr("apply input $(basename(f)): p = $p2, same support as the learn input: $(m2 == m1)")
        ring2 = Groebner.PolyRing(length(vars), Groebner.DegRevLex(), p2)
        local flag, gac
        for k in 1:2
            t = @elapsed begin
                flag, gac = Groebner.groebner_apply!(trace, ring2, m2, c2)
            end
            pr("STEP apply#$k p=$p2: $(round(t, digits = 1)) s, flag $flag, $(answer(trace.gb_support)), " *
               "maxrss $(gb(Sys.maxrss())) GB")
        end
        if mode == "all"
            g2 = plain(f)
            pr("COMPARE apply basis == plain basis at p=$p2: $(Set(zip(trace.gb_support, gac)) == Set(zip(g2...)))")
        end
    end
end

main(ARGS)
