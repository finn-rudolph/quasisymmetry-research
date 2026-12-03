"""M132: the census table over all primes and both charts, read from the committed merge outputs (no computation).

For each complete census (all slices present) it prints: the Killing control, the non-Killing points after N_2..N_12
against the random model (p-1)^2 (8 unknowns, gam bet != 0, 6 conditions), how many pass N_14 and N_16 against the
model "each further even order is one condition mod p", and the survivors of all orders <= 30 (helical or not).
Run: python swarm/M132/lane/census_table.py  (from the repository root)."""
import ast
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SOURCES = [  # (p, chart, file); the first complete merge block in the file is read
    (13, 'k=1', 'swarm/M132/review/census/merge_p13.txt'),
    (13, 'twisted', 'swarm/M132/review/census/merge_p13.txt'),
    (17, 'k=1', 'swarm/M132/brief/census_p17_K12_H30.txt'),
    (17, 'twisted', 'swarm/M132/lane/census_out/census_p17_twisted.txt'),
    (29, 'k=1', 'rounds/R14/cluster_out/M132_C29/C29_31360497.txt'),
    (29, 'twisted', 'rounds/R14/cluster_out/M132_C29t/C29t_31361193.txt'),
    (37, 'k=1', 'rounds/R14/cluster_out/M132_C37/C37_31360501.txt'),
    (37, 'twisted', 'rounds/R14/cluster_out/M132_C37t/C37t_31361200.txt'),
    (41, 'k=1', 'rounds/R14/cluster_out/M132_C41/C41_31360498.txt'),
    (41, 'twisted', 'rounds/R15/cluster_out/M132_C41t/C41t_31361197.txt'),
    (53, 'k=1', 'rounds/R14/cluster_out/M132_C53/C53_31364211.txt'),
    (61, 'k=1', 'rounds/R15/cluster_out/M132_C61/C61_31364223.txt'),
]


def block(text, p, chart):
    """The complete merge block for (p, chart): from its 'p = ..' header to 'of which NOT helical'."""
    tw = chart == 'twisted'
    lines = text.splitlines()
    for i, ln in enumerate(lines):
        m = re.match(r'\s*p = (\d+)( TWISTED)?.*Killing grid points (\d+), all survive N_2..N_12: (\w+)', ln)
        if not m or int(m.group(1)) != p or bool(m.group(2)) != tw:
            continue
        prev = lines[i - 1] if i else ''
        if 'slices present' in prev and 'INCOMPLETE' in prev:
            continue
        out = {'killing': int(m.group(3)), 'control': m.group(4)}
        for ln2 in lines[i + 1:]:
            m2 = re.match(r'\s*after N12\s+survivors\s+\d+\s+Killing\s+\d+\s+non-Killing\s+(\d+)', ln2)
            if m2:
                out['n12'] = int(m2.group(1))
            m3 = re.search(r'first failing Hurwitz order.*?: (\{.*\})', ln2)
            if m3:
                out['fail'] = {str(k): v for k, v in ast.literal_eval(m3.group(1)).items()}
            m4 = re.match(r'NON-KILLING SURVIVORS OF ALL ORDERS <= 30: (\d+)', ln2.strip())
            if m4:
                out['surv'] = int(m4.group(1))
            m5 = re.match(r'of which NOT helical: (\d+)', ln2.strip())
            if m5:
                out['nothel'] = int(m5.group(1))
                return out
    return None


def block_brief17(text):
    """The brief's p = 17 run (k = 1) has its own format."""
    out = {'killing': 73984, 'control': 'True (brief: all 73,984 Killing points survive)'}
    out['n12'] = int(re.search(r'after N12: \d+ survivors, \d+ Killing, (\d+) non-Killing', text).group(1))
    out['fail'] = {str(k): v for k, v in ast.literal_eval(
        re.search(r'first failing order -> count (\{.*\})', text).group(1)).items()}
    out['surv'] = int(re.search(r'non-Killing survivors of ALL even orders up to 30: (\d+)', text).group(1))
    out['nothel'] = 0
    return out


def main():
    print('p   chart    control  nonK@N12 (model (p-1)^2)  pass N14 (model)  pass N16 random (model)  '
          'surv<=30 (not helical)  source')
    tot = {'n14': 0, 'm14': 0.0, 'n16': 0, 'm16': 0.0}
    for p, chart, f in SOURCES:
        text = (ROOT / f).read_text()
        b = block_brief17(text) if f.endswith('census_p17_K12_H30.txt') else block(text, p, chart)
        if b is None:
            print(p, chart, 'NO COMPLETE BLOCK in', f)
            sys.exit(3)
        fail, s = b['fail'], b['surv']
        n14 = b['n12'] - fail.get('14', 0)              # pass N_14 (incl. the helical survivors)
        n16 = n14 - fail.get('16', 0)                   # pass N_16 (incl. helical)
        r14, r16 = n14 - s, n16 - s                     # random ones (helical excluded)
        m14, m16 = b['n12'] / p, r14 / p
        tot['n14'] += r14; tot['m14'] += m14; tot['n16'] += r16; tot['m16'] += m16
        print('%-3d %-8s %-8s %8d (%6d)               %4d (%6.1f)       %3d (%5.2f)              %d (%d)    %s'
              % (p, chart, str(b['control'])[:5], b['n12'], (p - 1) ** 2, n14, m14, r16, m16, s, b['nothel'], f))
    print('totals over the complete runs: random points passing N_14: %d (model %.1f); random passing N_16: %d '
          '(model %.1f)' % (tot['n14'], tot['m14'], tot['n16'], tot['m16']))


if __name__ == '__main__':
    main()
