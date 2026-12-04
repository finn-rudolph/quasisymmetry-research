import subprocess, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
r = subprocess.run(['Singular', '-q', sys.argv[1]], stdin=subprocess.DEVNULL, capture_output=True, text=True)
print(r.stdout, r.stderr); sys.exit(r.returncode)
