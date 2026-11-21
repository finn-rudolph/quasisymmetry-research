"""M62 Part B: for each qexp export behind an exact (AX) fact: harmonised e50 export (harm_gen.py), a fresh qexp dump
(qexp_dump.py, qexp's own QEng.dump) compared byte for byte with the stored file, then both checkers (chk_flint.py a1,
chk_sing.py a1) on e50 against the STORED file (B1 has no stored raw file: its certificate checkers call qexp at p0
themselves, so the fresh dump is what they read).

usage: run_partB.py <scratch dir m62> [names...]       (default: all, in the order of the brief)
"""
import sys, os, subprocess, time, hashlib, filecmp
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
S = sys.argv[1]
B = os.path.join(S, 'partB')
os.makedirs(B, exist_ok=True)
py = sys.executable
R = lambda *p: os.path.join(ROOT, *p)
SPECS = [  # name, (L, h0, g0, s0, n2zero), stored file (None: the certificate checkers call qexp themselves)
    ('b1_p0', (10, '1', '-2', '3/2', 0), None),
    ('b2_iib_L9', (9, 'sym', 'sym', '0', 1), R('swarm', 'M31', 'cert', 'iib_L9.json')),
    ('b2_iib_h0_L9', (9, '0', 'sym', '0', 1), R('swarm', 'M31', 'cert', 'iib_h0_L9.json')),
    ('b2_iib_A_L9', (9, 'sym', '*-16', '0', 1), R('swarm', 'M31', 'cert', 'iib_A_L9.json')),
    ('b3_iib_A_L10', (10, 'sym', '*-16', '0', 1), R('swarm', 'M54', 'runs', 'iib_A_L10.json')),
    ('b4_iia_L10', (10, 'sym', 'sym', '0', 0), R('swarm', 'M31', 'runs', 'iia_L10.json')),
]
want = sys.argv[2:] or [s[0] for s in SPECS]


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def run(tag, args, keys=('A1 ', 'qexp QEng', 'e50:', 'wrote', 'Traceback', 'Error', 'pivot rows')):
    t0 = time.time()
    r = subprocess.run([py] + args, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, cwd=ROOT)
    out = r.stdout.decode()
    open(os.path.join(B, tag + '.txt'), 'w').write(out)
    v = [l[:400] for l in out.splitlines() if l.startswith(keys) or 'Traceback' in l or 'Error' in l]
    print('%-26s exit %d %6.1fs' % (tag, r.returncode, time.time() - t0), flush=True)
    for l in v:
        print('    ' + l, flush=True)
    return out


for name, (L, h0, g0, s0, n2), stored in SPECS:
    if name not in want:
        continue
    print('== %s: QEng(%d, %s, %s, %s, n2zero=%d); stored %s' % (name, L, h0, g0, s0, n2,
                                                              os.path.relpath(stored, ROOT) if stored else None), flush=True)
    e50f, qf = os.path.join(B, name + '_e50.sing'), os.path.join(B, name + '_qexp_fresh.json')
    run(name + '_harm_gen', [os.path.join(HERE, 'harm_gen.py'), str(L), h0, g0, s0, str(n2), e50f])
    run(name + '_qexp_dump', [os.path.join(HERE, 'qexp_dump.py'), str(L), h0, g0, s0, str(n2), qf])
    if stored:
        print('    stored %s sha256 %s; fresh qexp dump sha256 %s; byte-identical: %s' % (
            os.path.relpath(stored, ROOT), sha(stored), sha(qf), filecmp.cmp(stored, qf, shallow=False)), flush=True)
    target = stored or qf
    w = os.path.join(B, 'w_' + name)
    os.makedirs(w, exist_ok=True)
    run(name + '_flint', [os.path.join(HERE, 'chk_flint.py'), 'a1', e50f, target])
    run(name + '_sing', [os.path.join(HERE, 'chk_sing.py'), 'a1', e50f, target, w])
