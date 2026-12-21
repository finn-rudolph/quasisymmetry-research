"""Referee check: the FROZEN lean-pressure/QS/Defs/ConicFifthValues.lean equals the raw tests of the
X313 referee's independent engine swarm/X313/review/disk.py, symbolically in all constants (b03 = 0).

The slot reading follows the frozen QS/Defs/PressureFifthSlots.lean:
  K^10 F = p(K) + η q(K), η = -b, so [K^j] = p.coeff(10+j) and [K^j b] = -q.coeff(10+j);
  H = Q5.p8, L = Q5.p10 - 2ω C52.p10 + 4/3 Aω C52.p11 + 4Aω C53.q10 + 8/3(3A²+1)ω C52.p12,
  B = C52.p12 - (5A²+1) C52.p14.
usage: swarm/sw run X324 -u swarm/X324/review/values_check.py
"""
import re, sys, traceback, hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'swarm' / 'X313' / 'review'))
import disk  # noqa: E402
from flint import fmpq as Q  # noqa: E402

ORDER = 'A Ai om omi I2 V U I4 pp pp2 j2 b20 b11 b02 c30 c21 c12 e40 e31 e22 e13 e04'.split()
V = disk.var


def parse_int(tok):
    m = re.fullmatch(r'Int\.ofNat \(nat_lit (\d+)\)', tok.strip())
    if m:
        return int(m[1])
    m = re.fullmatch(r'Int\.negSucc \(nat_lit (\d+)\)', tok.strip())
    assert m, tok
    return -int(m[1]) - 1


def lean_values(text):
    point = re.findall(r'^  \| (\d+) => (.*)$', text, re.M)
    names = {'A': 'A', 'A⁻¹': 'Ai', 'ω': 'om', 'ω⁻¹': 'omi', 'r.I₂': 'I2', 'V': 'V', 'U': 'U', 'r.I₄': 'I4',
             'r.pp': 'pp', 'r.pp2': 'pp2', 'r.j₂': 'j2'}
    got = []
    for i, z in point:
        z = z.strip()
        if z.startswith('r.b '):
            _, i1, j1 = z.split()
            z = 'bce'[int(i1) + int(j1) - 2] + i1 + j1  # disk.py letters for degrees 2, 3, 4
        else:
            z = names[z]
        got.append(z)
    assert got == ORDER, got
    out = {}
    for key in 'HLB':
        body = re.search(rf'^def coeff{key} : List \(ℤ × ℕ\) :=\n  \[(.*?)\]$', text, re.M | re.S)[1]
        den = int(re.search(rf'value \(point r A ω U V\) coeff{key} / (\d+)$', text, re.M)[1])
        terms = re.findall(r'\((Int\.(?:ofNat|negSucc) \(nat_lit \d+\)), nat_lit (\d+)\)', body)
        assert len(terms) == body.count('nat_lit') // 2
        f = disk.zero
        codes = set()
        for c, code in terms:
            code = int(code)
            assert code not in codes
            codes.add(code)
            mono = disk.one * Q(parse_int(c))
            i = 0
            while code:
                ex = code % 256
                code //= 256
                if ex:
                    mono *= V[ORDER[i]] ** ex
                i += 1
            assert i <= len(ORDER)
            f += mono
        out[key] = (disk.normal(f * Q(1, den)), len(terms), den)
    return out


def main():
    if not __debug__:
        raise RuntimeError('Assertions required')
    path = ROOT / 'lean-pressure' / 'QS' / 'Defs' / 'ConicFifthValues.lean'
    text = path.read_text()
    print(path.relative_to(ROOT), 'sha256', hashlib.sha256(text.encode()).hexdigest())
    lean = lean_values(text)
    bad = 0
    for a in (1, 2):
        tests = disk.Frenet(a).raw()
        for key, z in tests.items():
            f, n, den = lean[key]
            ok = disk.normal(f - z) == 0
            bad += not ok
            print(f'  type {a} {key}: Lean {n} terms / {den}, disk.py {len(z)} terms:', 'equal' if ok else 'DIFFER')
    if bad:
        print('FAIL')
        sys.exit(1)
    print('PASS. Frozen FifthValues H, L, B equal disk.py raw tests in all constants.')


if __name__ == '__main__':
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
