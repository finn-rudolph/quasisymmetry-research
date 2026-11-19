"""Write a Singular script: lift at a point mod p, print the support of each cofactor."""
import sys, subprocess
S='/tmp/claude-1000/-home-d92-Code-mhd/541ae3de-4ea1-49a1-82a5-fd0bbacd32c2/scratchpad/prior_M53/'
p, h, g, out = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
txt = subprocess.run(['/home/d92/Code/mhd/.venv/bin/python', S+'mksing.py', 'point', p, h, g, 'all', 'lift'], capture_output=True, text=True).stdout
lines = txt.split('\n')
k = [i for i, l in enumerate(lines) if l.startswith('matrix T')][0]
body = '\n'.join(lines[:k+1])
body += '\nint i; int j; for (i=1;i<=nrows(T);i++){ for(j=1;j<=size(T[i,1]);j++){ print("SUPP " + string(i) + " " + string(leadexp(T[i,1][j]))); } }\nquit;\n'
open(out, 'w').write(body)
