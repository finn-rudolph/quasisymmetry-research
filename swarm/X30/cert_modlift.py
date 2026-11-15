"""Modularly reconstruct actual Bezout multipliers, with exact final check."""
import argparse,pathlib,subprocess,time,json,resource,gzip,os
ap=argparse.ArgumentParser();ap.add_argument('--seconds',type=int,default=180);ap.add_argument('--prime',type=int,default=0);ap.add_argument('--conic',action='store_true');a=ap.parse_args()
base=pathlib.Path('swarm/X30/runs');src=pathlib.Path('swarm/X28/runs/circular_parametric_linear_reduced.sing').read_text();body=src.split('ideal I=',1)[1].split(';',1)[0].replace('sat','s0')
prefix=base/('cert_modlift_'+('conic_' if a.conic else '')+str(a.prime));ring='ring r='+str(a.prime)+',(s0,h,P,x,w),dp;\nideal I='+body+';\n'
if a.conic: ring=pathlib.Path('swarm/X30/runs/cert_conic.sing').read_text().replace('ring r=0,','ring r='+str(a.prime)+',')
script='system("--cpus",1);\nLIB "modular.lib";\n'+ring
script+='''proc solveLift(ideal A){matrix T=lift(A,ideal(1));print("PRIME_LIFT_DONE");return(T);}
proc always(alias list A){return(1);}
proc noUnlucky(alias list A){list L;return(L);}
proc primeOK(int p,alias list A){return(1);}
proc testP(string cmd,alias list A,alias def T,int p){return(1);}
proc testQ(string cmd,alias list A,def T){matrix V=matrix(A[1])*T;print("EXACT_TEST");return(V[1,1]==1);}
'''
script+=('matrix T=solveLift(I);\n' if a.prime else 'matrix T=modular("solveLift",list(I),primeOK,noUnlucky,testP,testQ);\n')
script+='print("ALL_DONE");\nmatrix V=matrix(I)*T;\nV;\nint j;for(j=1;j<=nrows(T);j++){write("'+str(prefix)+'_m"+string(j)+".txt",string(T[j,1]));}\nquit;\n'
pathlib.Path(str(prefix)+'.sing').write_text(script)
ts=time.time()
os.environ["TMPDIR"]=str(base.resolve())
def limits():resource.setrlimit(resource.RLIMIT_FSIZE,(1900000,1900000))
with open(str(prefix)+'.txt','w') as out:
 try:rc=subprocess.run(['Singular','-q',str(prefix)+'.sing'],stdout=out,stderr=subprocess.STDOUT,timeout=a.seconds,preexec_fn=limits).returncode
 except subprocess.TimeoutExpired:rc=124
status=dict(rc=rc,seconds=time.time()-ts,prime=a.prime)
pathlib.Path(str(prefix)+'_status.json').write_text(json.dumps(status,indent=2));print(status)
