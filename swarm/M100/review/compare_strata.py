"""Referee of M100: R, r_c of every stratum log against the generic log of the same part (lane runs/, 65521)."""
import glob, re, os
D = 'swarm/M100/runs'
def parse(f):
    out = {}
    for line in open(f):
        m = re.match(r'\s*(\d+) \|\s*(\d+) \|\s*(\d+) \|.*?\|\s*(\d+) \|\s*(\d+) \|\s*(\d+) \(\+\d+\) \|\s*(\d+) \(\+\d+\) \|\s*(\d+) \(\+(\d+)\) \|\s*(\d+) \|\s*(\d+) \|\s*(\d+)', line)
        if m:
            L, nn, R, S, rc = map(int, m.group(1, 2, 3, 4, 5)); rP = int(m.group(8)); out[L] = (S, R, rc, rP)
    return out
for part in ('i', 'iia', 'chB', 'iib'):
    gen = parse(f'{D}/pr_{part}_gen_65521.txt')
    for f in sorted(glob.glob(f'{D}/pr_{part}_*_65521.txt')):
        st = os.path.basename(f)[len(f'pr_{part}_'):-len('_65521.txt')]
        if st.startswith('gen'): continue
        x = parse(f)
        diffs = [(L, gen[L][1] - x[L][1], gen[L][2] - x[L][2], gen[L][0] - x[L][0]) for L in sorted(x) if L in gen and (gen[L][1:3] != x[L][1:3])]
        marg11 = x[11][1] - x[11][3] if 11 in x else None
        print('%-4s %-10s  stage-11 margin R - r_P = %s;  (L, R_gen - R, rc_gen - rc, S_gen - S) where R or rc differ: %s' % (part, st, marg11, diffs[:4] or 'none'))
