"""Assemble a lane's chunked msolve input from its manifest (key "stream": parts with sha256, total bytes and sha256),
checking every hash. Usage: python assemble_stream.py <manifest.json> <out.ms>"""
import hashlib, json, os, sys

man, out = sys.argv[1], sys.argv[2]
m = json.load(open(man))
d = os.path.dirname(os.path.abspath(man))
h = hashlib.sha256(); n = 0
with open(out, 'wb') as f:
    for r in m['stream']['parts']:
        b = open(os.path.join(d, r['file']), 'rb').read()
        assert hashlib.sha256(b).hexdigest() == r['sha256'], ('part hash mismatch', r['file'])
        f.write(b); h.update(b); n += len(b)
assert n == m['stream']['bytes'] and h.hexdigest() == m['stream']['sha256'], 'stream mismatch'
print('ASSEMBLED', out, n, h.hexdigest())
