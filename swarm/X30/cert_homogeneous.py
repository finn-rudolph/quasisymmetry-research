"""Prepare/run exact homogeneous modular-standard-basis certificate."""
import argparse, pathlib, subprocess, time, json, resource, os
ap=argparse.ArgumentParser();ap.add_argument('--seconds',type=int,default=240);ap.add_argument('--method',default='modStd');a=ap.parse_args()
base=pathlib.Path('swarm/X30/runs');src=pathlib.Path('swarm/X28/runs/circular_parametric_linear_reduced.sing').read_text()
body=src.split('ideal I=',1)[1].split(';',1)[0].replace('sat','s0')
prefix=base/'cert_homogeneous'
script='system("--cpus",1);\nLIB "modstd.lib";\nring r=0,(s0,h,P,x,w,t),dp;\nideal I='+body+';\nI=homog(I,t);\noption(redSB);\nideal G=modStd(I);\nprint("BASIS_DONE");\nsize(G);\nint j;for(j=1;j<=size(G);j++){write("'+str(prefix)+'_g"+string(j)+".txt",string(G[j]));}\nwrite("'+str(prefix)+'_count.txt",string(size(G)));\nprint("CHECK_INPUT");\nreduce(I,G);\nprint("CHECK_POWER");\nint k;for(k=1;k<=100;k++){if(reduce(t^k,G)==0){print(k);break;}}\nquit;\n'
pathlib.Path(str(prefix)+'.sing').write_text(script)
ts=time.time()
os.environ["TMPDIR"]=str(base.resolve())
with open(str(prefix)+'.txt','w') as out:
 try:rc=subprocess.run(['Singular','-q',str(prefix)+'.sing'],stdout=out,stderr=subprocess.STDOUT,timeout=a.seconds).returncode
 except subprocess.TimeoutExpired:rc=124
status=dict(rc=rc,seconds=time.time()-ts,method=a.method)
pathlib.Path(str(prefix)+'_status.json').write_text(json.dumps(status,indent=2));print(status)
