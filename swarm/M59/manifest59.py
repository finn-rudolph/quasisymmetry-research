# Last updated 2026-11-19 18:10 by M59
"""manifest59.py: runs/manifest.json for the bivariate certificates (not in git): file sha256, content sha256
(recomputed: sha256 of the lines from "D ..." to "END"), header data, term counts, max coefficient bits; and the exact
stripped denominators D (the "D" block) of each certificate written to runs/D_<order>.txt.xz (small, in git).
usage: manifest59.py CERT.txt [...]"""
import sys, os, json, hashlib, lzma
HERE = os.path.dirname(os.path.abspath(__file__))
sys.set_int_max_str_digits(0)
out = {}
for fn in sys.argv[1:]:
    fh = hashlib.sha256()
    ch = hashlib.sha256()
    hdr = None
    nD = nN = nU = 0
    mb = 0
    dlines = []
    mode = None
    with open(fn, 'rb') as f:
        for raw in f:
            fh.update(raw)
            if hdr is None:
                hdr = json.loads(raw[9:])
                continue
            ch.update(raw)
            t = raw.split()
            if t[0] == b'D':
                mode = 'D'
                dlines.append(raw)
                continue
            if t[0] == b'U':
                mode = 'U'
                nU += 1
                continue
            if t[0] == b'END':
                continue
            mb = max(mb, abs(int(t[2])).bit_length())
            if mode == 'D':
                nD += 1
                dlines.append(raw)
            else:
                nN += 1
    order = hdr['order']
    dfile = os.path.join(HERE, 'runs', 'D_%s.txt.xz' % order)
    with lzma.open(dfile, 'wb', preset=9) as z:
        z.write(('#M59CERT ' + json.dumps(dict(order=order, source=os.path.basename(fn), content_sha256=ch.hexdigest(),
                                                note='D block only; the full certificate is not in git')) + '\n').encode())
        z.writelines(dlines)
        z.write(b'END\n')
    out[order] = dict(file=os.path.basename(fn), file_sha256=fh.hexdigest(), bytes=os.path.getsize(fn),
                      content_sha256=ch.hexdigest(), struct=hdr['struct'], struct_sha256=hdr['struct_sha256'],
                      export_sha256=hdr.get('export_sha256'), top=hdr['top'], nprimes=len(hdr['primes']),
                      primes=[hdr['primes'][0], hdr['primes'][-1]], lam_bits=hdr.get('lam_bits'),
                      D_terms=nD, N_terms=nN, unknowns=nU, max_bits=mb)
mf = os.path.join(HERE, 'runs', 'manifest.json')
old = json.load(open(mf)) if os.path.exists(mf) else {}
old.update(out)
json.dump(old, open(mf, 'w'), indent=1)
print(json.dumps({k: (v['content_sha256'], v['D_terms'], v['N_terms'], v['unknowns'], v['max_bits']) for k, v in out.items()}, indent=1))
