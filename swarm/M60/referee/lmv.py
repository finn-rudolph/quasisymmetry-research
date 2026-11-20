"""vdim of a large msolve -g 2 output, streaming: first term of each element (one element per line), coefficient dropped."""
import sys, re
from qslib.msolve import vdim
vars_ = None; lms = []
with open(sys.argv[1]) as fh:
    for line in fh:
        if line.startswith('#variable order:'):
            vars_ = [v.strip() for v in line.split(':', 1)[1].split(',')]
            continue
        if line.startswith('#') or not line.strip():
            continue
        s = line.strip().lstrip('[')
        first = re.split(r'(?<=.)[+-]', s, maxsplit=1)[0].rstrip(',]:')
        parts = first.split('*')
        assert re.fullmatch(r'\d+', parts[0]), first[:50]
        lms.append('*'.join(parts[1:]) or '1')
print('elements', len(lms), 'vars', vars_)
print('vdim', vdim(lms, vars_))
