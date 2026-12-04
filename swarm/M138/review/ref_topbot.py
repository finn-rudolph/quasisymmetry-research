"""M138 referee: per generator of a core60 pickle (Kummer weights), the top and bottom weighted-degree parts: number of
terms, number of pure-parameter terms among them, and an example of a mixed term.  usage: ref_topbot.py CORE.pkl"""
import sys, pickle
C = pickle.load(open(sys.argv[1], 'rb')); P = C['p']; names = list(C['names']); params = list(C['params'])
KW = {'s1v': 3, 'nr2': 2, 'nr3': 4, 'ni2': 3, 'ni3': 5}
w = [KW.get(x, 1) for x in names]; ui = [i for i, x in enumerate(names) if x not in params]
ntp = nbp = 0
for j, poly in enumerate(C['polys']):
    wd = {e: sum(x * y for x, y in zip(e, w)) for e, c in poly.items() if c % P}
    top, bot = max(wd.values()), min(wd.values())
    T = [e for e in wd if wd[e] == top]; B = [e for e in wd if wd[e] == bot]
    tp = sum(all(e[i] == 0 for i in ui) for e in T); bp = sum(all(e[i] == 0 for i in ui) for e in B)
    ntp += tp > 0; nbp += bp > 0
    mixT = next((e for e in T if any(e[i] for i in ui)), None); mixB = next((e for e in B if any(e[i] for i in ui)), None)
    if j < 6 or j == len(C['polys']) - 1:
        print('g%d top %d: %d terms, %d pure-parameter; mixed e.g. %s | bot %d: %d terms, %d pure-parameter; mixed e.g. %s' % (
            j, top, len(T), tp, mixT, bot, len(B), bp, mixB))
print('generators with a pure-parameter term in the top part: %d of %d; in the bottom part: %d of %d' % (ntp, len(C['polys']), nbp, len(C['polys'])))
print('names', names)
