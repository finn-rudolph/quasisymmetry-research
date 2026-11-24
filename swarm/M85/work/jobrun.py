# Last updated 2026-11-24 13:51 by M85 (Claude Fable 5.2)
"""M85: run swarm/M85/cluster/job.sh locally inside `swarm/sw run` (core block, memory cap, timeout).
usage: swarm/sw run M85 swarm/M85/work/jobrun.py <job.sh arguments>"""
import os, subprocess, sys
env = dict(os.environ, PATH=os.path.dirname(sys.executable) + os.pathsep + os.environ.get('PATH', ''))
env.setdefault('M83_SING_KB', '5000000'); env.setdefault('M83_SING_TMO', '3000'); env.setdefault('M85_SING_KB', '5000000'); env.setdefault('M85_SING_TMO', '3000')
sys.exit(subprocess.run(['bash', 'swarm/M85/cluster/job.sh'] + sys.argv[1:], env=env).returncode)
