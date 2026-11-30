"""M121 brief writer: generator degrees and kappa spreads of an M120-format system on a line (M120's weights)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'M120/lane'))
import maccert
maccert.RAW = Path(sys.argv[1])
names, w, odd, gens = maccert.line_generators(sys.argv[2])
k = names.index('k')
degs = [sum(a * b for a, b in zip(w, next(iter(g)))) for g in gens]
spreads = [max(m[k] for m in g) - min(m[k] for m in g) for g in gens]
print(Path(sys.argv[1]).name, 'unknowns', [(n, x) for n, x in zip(names, w) if n not in ('s', 'k')])
print(' degrees', degs); print(' kappa spreads', spreads); print(' terms', sum(len(g) for g in gens))
