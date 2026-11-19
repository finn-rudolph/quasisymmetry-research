import sys, time
sys.argv = ['x'] + sys.argv[1:]
exec(open('ana.py').read().split("mode = sys.argv[1]")[0])
P, ctx, F = load(sys.argv[1]); G, _ = strip(F, ctx, P)
t = time.time(); f = G.factor(); print(sys.argv[1], 'irreducible factors (total degree, mult):', [(x.total_degree(), e) for x, e in f[1]], '%.1f s' % (time.time()-t), flush=True)
