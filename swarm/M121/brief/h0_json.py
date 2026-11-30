"""M121 brief writer: the plane h0 = 0 of an M120-format Cauchy system (drop every term containing b = M119's h)."""
import json, re, sys
d = json.load(open(sys.argv[1]))
out = {}
for k, v in d['groups'].items():
    polys = []
    for p in v:
        q = ''.join(w for w in re.findall(r'[+-]?[^+-]+', p) if not re.search(r'(^|[*+-])b(\^|\*|$)', w)).lstrip('+')
        if q:
            polys.append(q)
    out[k] = polys
json.dump({'groups': out, 'names': [n for n in d['names'] if n != 'b']}, open(sys.argv[2], 'w'))
