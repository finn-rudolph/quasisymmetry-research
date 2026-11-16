import subprocess
r=subprocess.run(['Singular','-q','swarm/X35/runs/rank2_debug.sing'],capture_output=True,text=True,timeout=5);print(r.stdout);print(r.stderr)
