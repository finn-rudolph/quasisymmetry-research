# Last updated 2026-11-19 15:29 by M57
"""Write runs/manifest.json: for each certificate (not in git) its file sha256, content sha256 (recalculated from D and
N), statistics and primes, so that a rerun can be compared.  usage: manifest.py CERT.json [...]"""
import sys, os, json, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
out = {}
for fn in sys.argv[1:]:
    raw = open(fn, 'rb').read()
    c = json.loads(raw)
    content = hashlib.sha256(json.dumps([c['D'], c['N']], separators=(',', ':')).encode()).hexdigest()
    assert content == c['content_sha256'], fn
    out[c['order']] = dict(file=os.path.basename(fn), file_sha256=hashlib.sha256(raw).hexdigest(), bytes=len(raw),
                           content_sha256=content, struct=c['struct'], struct_sha256=c['struct_sha256'],
                           plane_sha256=c['plane_sha256'], top=c['top'], stats=c['stats'], nprimes=len(c['primes']),
                           primes=[c['primes'][0], c['primes'][-1]])
json.dump(out, open(os.path.join(HERE, 'runs', 'manifest.json'), 'w'), indent=1)
print(json.dumps({k: (v['content_sha256'], v['file_sha256'], v['bytes']) for k, v in out.items()}, indent=1))
