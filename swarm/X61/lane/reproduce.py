"""Build, check or reproduce the numerical search in the current directory.

Usage: taskset -c 8-15 ~/Code/lanes/.venv/bin/python reproduce.py check
       taskset -c 8-15 ~/Code/lanes/.venv/bin/python reproduce.py all
       taskset -c 8-15 ~/Code/lanes/.venv/bin/python reproduce.py precision
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import subprocess
import sys

env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',
         MPLCONFIGDIR=str(Path('.plot_cache').resolve()))
cores=sorted(os.sched_getaffinity(0))
py=sys.executable
def run(cmd,core=None,out=None):
    cpu=','.join(map(str,cores)) if core is None else str(core)
    cmd=['taskset','-c',cpu,*map(str,cmd)]
    if out:
        with open(out,'w') as fp:subprocess.run(cmd,env=env,stdout=fp,check=True)
    else:subprocess.run(cmd,env=env,check=True)
def build():
    run([py,'make_poly.py'],cores[0])
    for name in ['flow','spatial','local','cusp']:
        run(['gcc','-std=c11','-O3','-fPIC','-shared',name+'.c','-o',name+'.so','-lm'],cores[0])
def stage(name,jobs):
    print(name,flush=True)
    # Run one queue per assigned core, so same-core tasks cannot overlap.
    queues=[[] for _ in cores]
    for j,job in enumerate(jobs):queues[j%len(cores)].append(job)
    def work(t):
        cpu,queue=t
        for job in queue:run([py,*job],cpu)
    with ThreadPoolExecutor(max_workers=len(cores)) as ex:list(ex.map(work,zip(cores,queues)))
def shards(script,n,*args):
    return [(script,*args,i,n) for i in range(n)]
def verify_data():
    run([py,'check_search.py'],cores[0])
    run([py,'cusp_jet_check.py'],cores[0])
    run([py,'summarize.py'],cores[0])
def precise():
    run([py,'precision.py'],cores[0],'runs/precision.json')
    run([py,'precision_b.py'],out='runs/precision_b.json')
    run([py,'point_checks.py'],cores[0],'runs/point_checks.jsonl')
    run([py,'cusp_precision.py'],cores[0],'runs/cusp_precision.jsonl')
    run([py,'spatial_check.py'],cores[0],'runs/spatial_check.jsonl')
    run([py,'profiles.py'],cores[0],'runs/profiles.jsonl')
    run(['/usr/bin/python3','plot_profiles.py'],cores[0])
def main():
    ap=argparse.ArgumentParser();ap.add_argument('mode',choices=['check','all','precision','summary'],default='check',nargs='?')
    args=ap.parse_args();Path('runs').mkdir(exist_ok=True)
    if args.mode=='summary':run([py,'summarize.py'],cores[0]);return
    build()
    if args.mode=='check':verify_data();return
    if args.mode=='all':
        stage('Basic shooting and full fits',
              shards('survey.py',1,'ac')+shards('survey.py',2,'br')+shards('survey.py',1,'ar')+
              shards('survey.py',2,'fa')+shards('survey.py',2,'fb'))
        stage('B moment fits and A screw continuation',shards('geometry_b.py',2,'regular')+
              shards('geometry_b.py',2,'stops')+shards('closure.py',4))
        stage('Targeted B shooting and A Fourier fits',shards('targeted.py',2)+shards('bclosure.py',2)+shards('geometry_a.py',4))
        stage('Square point filters',shards('filters.py',3,'A')+shards('filters.py',1,'Bs')+shards('filters.py',2,'B'))
        stage('Signed energy lifts and local compatibility',shards('polar_b.py',4)+
              [( 'local_search.py',case,0,1) for case in ['A','Bs','Bg0','B']])
        stage('Half maps and pure-d shape fits',shards('bifurcation.py',4)+shards('pure_d.py',4))
        stage('Branch switching and doubled B returns',shards('switch.py',4)+shards('doubles.py',4))
        stage('Asymmetric branches and closed spatial shapes',shards('asym.py',2)+
              shards('closed_shapes.py',2,'A')+shards('closed_shapes.py',2,'B'))
        stage('Asymmetric real-law fits and screw closure',shards('asym_search.py',4)+shards('general_closure.py',4))
        stage('Centered forcing continuation and forced A stops',shards('angle_search.py',4)+shards('stops_a.py',4))
        stage('Pure-d period maps from energy-law shapes',shards('geoshot.py',4))
        stage('Long periods and cusp shooting',shards('long_b.py',2)+shards('cusp_b.py',4)+shards('cusp_pair.py',4))
        stage('Cusp moment compatibility and one-circuit spatial fits',
              shards('cusp_local.py',4)+shards('identity_shapes.py',2,'A')+shards('identity_shapes.py',2,'B')+
              [('cusp_continue.py',)])
        run([py,'cusp_refine.py'],cores[0],'runs/cusp_refine.jsonl')
    print('Independent high-precision correction and Frenet checks',flush=True)
    precise()
    verify_data()
if __name__=='__main__':main()
