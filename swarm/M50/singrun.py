"""M50: run Singular on a script under swarm/sw run (pinned cores, memory cap), output streamed to a file.
usage: singrun.py script.sing out.txt [timeout_s]"""
import sys, subprocess
scr, out = sys.argv[1], sys.argv[2]
to = int(sys.argv[3]) if len(sys.argv) > 3 else 600
with open(out, 'w') as fo:
    try:
        r = subprocess.run(['Singular', '-q', '--no-warn', scr], stdout=fo, stderr=subprocess.STDOUT, timeout=to)
        print('exit', r.returncode)
    except subprocess.TimeoutExpired:
        print('TIMEOUT', to)
