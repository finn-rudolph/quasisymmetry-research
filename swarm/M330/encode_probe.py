"""M330: write the probe files of the encoding experiment (encode_probe.txt) to lean-pressure/scratch/, from the
committed 19π evaluators with M330's header option removed (so the base is the file as it was without it).

  python3 swarm/M330/encode_probe.py          then, for each probe P,
  ( TIMEFORMAT='real %R user %U sys %S'; time swarm/sw lean-pressure M330 lake lean scratch/P.lean )

Probes of the full evaluator (`Defs`: the file without its 47 checks and `contract`):
  Imports   the header only                 Defs   the definitions, linters on      All   the whole file
  V1        Defs, linter.all and unusedVariables off      V1a, V1b, V1c   unusedVariables / linter.all /
  constructorNameAsVariable off alone       G1, G2, G3   groups of Mathlib's default linters off
  V2        Defs, tuples as `Prod.mk` applications
  V3        Defs, each polynomial a flat list of raw literals (zigzag coefficient, code, ...), read by `ofFlat`
  V4        Defs, each polynomial one packed literal, read by `unpack` (w-bit zigzag coefficients, 64-bit codes)
  V13, V14  V3, V4 with V1's options        AllV1, AllV4   the whole file as V1, V4
and of the half evaluator: HalfAll, HalfAllV1, HalfAllV4. A probe, not a proposal: nothing here is in QS/.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / 'lean-pressure'
OUT = ROOT / 'scratch'
OPT = ('-- Generated tables: the linters check nothing here and cost seconds on large files (M330).\n'
       'set_option linter.all false\n\n')
TERM = re.compile(r'\(Int\.(ofNat|negSucc) \(nat_lit (\d+)\), nat_lit (\d+)\)')
POLY = re.compile(r'\[((?:\(Int\.(?:ofNat|negSucc) \(nat_lit \d+\), nat_lit \d+\)(?:, )?)*)\]')
LINT = 'set_option linter.all false\nset_option linter.unusedVariables false\n\n'
ZIG = '''/-- Zigzag: 2k ↦ k, 2k + 1 ↦ −(k + 1). -/
def zig (n : ℕ) : ℤ :=
  bif Nat.beq (Nat.mod n 2) 0 then Int.ofNat (Nat.div n 2) else Int.negSucc (Nat.div n 2)
'''
FLAT = 'noncomputable section\n\n' + ZIG + '''
/-- Pairs up a flat list: coefficient (zigzag), code, coefficient, code, … -/
def ofFlat (l : List ℕ) : CPoly :=
  (List.rec (motive := fun _ => Option ℕ → CPoly) (fun _ => [])
    (fun n _ r o => Option.rec (motive := fun _ => CPoly) (r (some n)) (fun c => (zig c, n) :: r none) o) l) none
'''
PACK = 'noncomputable section\n\n' + ZIG + '''
/-- `k` terms, each a `w`-bit zigzag coefficient and a 64-bit code above it, the first term lowest. -/
def unpack (w k n : ℕ) : CPoly :=
  Nat.rec (motive := fun _ => ℕ → CPoly) (fun _ => [])
    (fun _ r n => (zig (Nat.mod n (Nat.pow 2 w)), Nat.mod (Nat.div n (Nat.pow 2 w)) (Nat.pow 2 64)) ::
      r (Nat.div n (Nat.pow 2 (Nat.add w 64)))) k n

'''


def zz(s, c):
    return 2 * int(c) if s == 'ofNat' else 2 * int(c) + 1


def flat(m):
    ts = TERM.findall(m.group(0))
    if not ts:
        return m.group(0)
    return '(ofFlat [' + ', '.join(f'nat_lit {z}' for s, c, k in ts for z in (zz(s, c), int(k))) + '])'


def pack(m):
    ts = TERM.findall(m.group(0))
    if not ts:
        return m.group(0)
    zs = [(zz(s, c), int(k)) for s, c, k in ts]
    assert all(k < 2 ** 64 for _, k in zs)
    w = max(max(z for z, _ in zs).bit_length(), 1)
    n = sum((z + (k << w)) << ((w + 64) * t) for t, (z, k) in enumerate(zs))
    return f'(unpack (nat_lit {w}) (nat_lit {len(zs)}) (nat_lit {n}))'


def opts(t, *names):
    return t.replace('noncomputable section\n', 'noncomputable section\n\n' + ''.join(
        f'set_option {o} false\n' for o in names), 1)


def base(name):
    t = (ROOT / f'QS/Data/ConicFifthSlots{name}.lean').read_text()
    assert t.count(OPT) == 1
    return t.replace(OPT, '')


def main():
    full, half = base('Full'), base('Half')
    defs = re.sub(r'^theorem \w+ : checkProducts .*\n  decide \+kernel\n', '', full, flags=re.M)
    assert full.count('decide +kernel') == 48 and 'decide' not in defs
    v3 = POLY.sub(flat, defs).replace('noncomputable section\n', FLAT, 1)
    v4 = POLY.sub(pack, defs).replace('noncomputable section\n\n', PACK, 1)
    probes = {
        'Imports': full[:full.index('noncomputable section\n') + 22] + '\nend\n\nend QS.ConicFifthSlots.Full\n',
        'Defs': defs, 'All': full,
        'V1': opts(defs, 'linter.all', 'linter.unusedVariables'),
        'V1a': opts(defs, 'linter.unusedVariables'), 'V1b': opts(defs, 'linter.all'),
        'V1c': opts(defs, 'linter.constructorNameAsVariable'),
        'G1': opts(defs, 'linter.internalConstructors'),
        'G2': opts(defs, 'linter.unusedTactic', 'linter.style.haveILetI'),
        'G3': opts(defs, 'linter.concreteInstances', 'linter.overlappingInstances', 'linter.style.nameCheck',
                   'linter.auxLemma', 'linter.dupNamespace', 'linter.style.docString.empty'),
        'V2': TERM.sub(lambda m: f'Prod.mk (Int.{m.group(1)} (nat_lit {m.group(2)})) (nat_lit {m.group(3)})', defs),
        'V3': v3, 'V4': v4,
        'V13': v3.replace('noncomputable section\n', 'noncomputable section\n\n' + LINT, 1),
        'V14': v4.replace('noncomputable section\n', 'noncomputable section\n\n' + LINT, 1),
        'AllV1': full.replace('noncomputable section\n\n', 'noncomputable section\n\n' + LINT, 1),
        'AllV4': POLY.sub(pack, full).replace('noncomputable section\n\n', PACK, 1),
        'HalfAll': half,
        'HalfAllV1': half.replace('noncomputable section\n\n', 'noncomputable section\n\n' + LINT, 1),
        'HalfAllV4': POLY.sub(pack, half).replace('noncomputable section\n\n', PACK, 1),
    }
    for k, t in probes.items():
        (OUT / f'M330Probe{k}.lean').write_text(t)
        print(f'M330Probe{k}.lean bytes {len(t.encode())}')


if __name__ == '__main__':
    main()
