"""From a Singular 'lift' script written by ax0_cert.py: a smaller script that uses only the first n generators (sorted by
length), n minimal such that the ideal mod p already contains the targets (tested with Singular in characteristic p).
usage: cert_subset.py stem [p]   (writes stem_sub.sing with ideal I restricted; prints the chosen indices)"""
import sys, subprocess, re
stem = sys.argv[1]; p = int(sys.argv[2]) if len(sys.argv) > 2 else 32003
txt = open(stem + '.sing').read()
ring = re.search(r'ring r=0,\((.*?)\),dp;', txt).group(1)
I = re.search(r'ideal I=(.*?);\nideal J=', txt, re.S).group(1).split(',\n')
J = re.search(r'ideal J=(.*?);\nmatrix', txt, re.S).group(1)
order = sorted(range(len(I)), key=lambda i: len(I[i]))
def test(idx):
    sc = 'ring r=%d,(%s),dp;\nideal I=%s;\nideal J=%s;\nideal G=std(I);\nprint(size(reduce(J,G)));\nquit;\n' % (
        p, ring, ',\n'.join(I[i] for i in idx), J)
    out = subprocess.run(['Singular', '-q'], input=sc, capture_output=True, text=True, timeout=300).stdout.strip().split('\n')[-1]
    return out == '0'
lo = None
for n in range(1, len(order) + 1):
    if test(order[:n]):
        lo = n; break
assert lo, 'targets not in the ideal mod p'
idx = order[:lo]
# try to drop generators greedily
for i in list(idx):
    trial = [x for x in idx if x != i]
    if trial and test(trial):
        idx = trial
idx = sorted(idx)
print('generators used (0-based, of %d):' % len(I), idx)
open(stem + '_sub.idx', 'w').write(' '.join(map(str, idx)))
sub = txt.replace(re.search(r'ideal I=(.*?);\nideal J=', txt, re.S).group(1), ',\n'.join(I[i] for i in idx))
open(stem + '_sub.sing', 'w').write(sub)
