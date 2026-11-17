"""Read a table produced by cross.py and print, for each coefficient used in the pressure Lemma F, which parameters
occur; then the linear algebra of the induction step."""
import sys, pickle, os
from flint import fmpq_mpoly_ctx, fmpq, Ordering
HERE = os.path.dirname(os.path.abspath(__file__))
fn = sys.argv[1]
d = pickle.load(open(os.path.join(HERE, 'runs', fn), 'rb'))
rn = d['rn']
R = fmpq_mpoly_ctx.get(rn, Ordering.degrevlex)
res = {nm: {k: R.from_dict(v) for k, v in tab.items()} for nm, tab in d['res'].items()}
used = {'E4_re21': [-1, 0], 'E6_re32': [-3, -2, -1], 'E6_re41': [-3, -2, -1], 'E6_im41': [-3, -2, -1]}
core = set(['j', 'h0', 'g0', 'p0', 'l0'])
for nm, exs in used.items():
    for ex in exs:
        row = {k: v for k, v in res[nm].items() if k[0] == ex and not v.is_zero()}
        extra = set()
        for k, v in row.items():
            for i, dg in enumerate(v.degrees()):
                if dg and rn[i] not in core:
                    extra.add((k[1], k[2], rn[i]))
        print('%s X^(j%+d): unknowns %s; passive parameters occurring: %s' % (nm, ex, sorted((k[1], k[2]) for k in row), sorted(extra) if extra else 'none'))
