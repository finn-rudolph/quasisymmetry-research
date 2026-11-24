# Last updated 2026-11-24 10:22 by M83 (Claude Fable 5.2)
"""M83: run swarm/M83/cluster/job.sh locally inside `swarm/sw run` (core block, memory cap, timeout): the same
commands as the cluster requests. usage: swarm/sw run M83 swarm/M83/work/jobrun.py <job.sh arguments>"""
import os, subprocess, sys
env = dict(os.environ, PATH=os.path.dirname(sys.executable) + os.pathsep + os.environ.get('PATH', ''))
env.setdefault('M83_SING_KB', '5000000'); env.setdefault('M83_SING_TMO', '3000')
sys.exit(subprocess.run(['bash', 'swarm/M83/cluster/job.sh'] + sys.argv[1:], env=env).returncode)
