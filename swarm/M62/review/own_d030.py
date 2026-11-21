"""Referee of M62: in an e50 .sing dump (ideal RAW, intvec ST), which rows equal (8h0 - g0) * RAW[1], h0 * RAW[1] or
RAW[1] exactly?  Singular does the identities (no flint); prints the sha256 of the file and 'DONE'.
Used on M50's own-pivot export (prior/harm_sym.py --own --dump, = swarm/M50/runs/line_sym.sing.out after its header):
raw row 9 = D[0,3,0] = (8h0 - g0) * D[0,0,1], so the content 8h0 - g0 that M50's elim_line.py divides out at load
leaves a duplicate of D[0,0,1] (M62 REVIEW, verdict 6).

usage: own_d030.py <dump .sing> <workdir>
"""
import sys, os, re, subprocess, hashlib

dump, wd = sys.argv[1], sys.argv[2]
os.makedirs(wd, exist_ok=True)
print('dump %s sha256 %s' % (dump, hashlib.sha256(open(dump, 'rb').read()).hexdigest()))
txt = open(dump).read()
m = re.search(r'ideal RAW =\n(.*);\nintvec ST = ([0-9,]+);', txt, re.S)
jets = sorted(set(re.findall(r'[A-Za-z_][A-Za-z_0-9]*', m.group(1))) - {'h0', 'g0', 's0'})
S = 'ring R = 0, (%s, h0, g0, s0), dp;\nshort = 0;\n< "%s";\nint i;\n' % (','.join(jets), os.path.abspath(dump))
S += r'''for (i = 1; i <= ncols(RAW); i++)
{
  if (RAW[i] - (8*h0 - g0) * RAW[1] == 0) { "ROW " + string(i) + " stage " + string(ST[i]) + " = (8h0 - g0) * RAW[1]"; }
  if (RAW[i] + (8*h0 - g0) * RAW[1] == 0) { "ROW " + string(i) + " stage " + string(ST[i]) + " = -(8h0 - g0) * RAW[1]"; }
  if (RAW[i] - h0 * RAW[1] == 0) { "ROW " + string(i) + " stage " + string(ST[i]) + " = h0 * RAW[1]"; }
  if (i > 1) { if (RAW[i] - RAW[1] == 0) { "ROW " + string(i) + " stage " + string(ST[i]) + " = RAW[1]"; } }
}
"NROWS " + string(ncols(RAW)) + " NST " + string(size(ST));
"DONE";
quit;
'''
sf = os.path.join(wd, 'own_d030.sing')
open(sf, 'w').write(S)
out = subprocess.run(['Singular', '-q', '--no-warn', '--no-rc', sf], stdout=subprocess.PIPE,
                     stderr=subprocess.STDOUT).stdout.decode()
print(out.strip())
errs = [l for l in out.splitlines() if '? ' in l or 'error' in l.lower()]
print('error lines: %d; DONE: %s' % (len(errs), 'DONE' in out.splitlines()))
