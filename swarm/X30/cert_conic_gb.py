"""Exact Groebner computation on degree-reduced equivalent system."""
import argparse,pathlib,json,subprocess,resource,os,time
ap=argparse.ArgumentParser();ap.add_argument('--seconds',type=int,default=120);ap.add_argument('--prime',type=int,default=0);ap.add_argument('--algorithm',choices=['slimgb','std'],default='slimgb');ap.add_argument('--lift',action='store_true');a=ap.parse_args();b=pathlib.Path('swarm/X30/runs');stem=b/('cert_conic_'+a.algorithm+'_p'+str(a.prime));src=(b/'cert_conic.sing').read_text().replace('ring r=0,','ring r='+str(a.prime)+',')
src+='option(prot);\noption(redSB);\nideal G='+a.algorithm+'(I);\nprint("BASIS_DONE");\nsize(G);\nG;\n'
if a.lift:src+='matrix T=lift(I,G);\nprint("LIFT_DONE");\nint j;for(j=1;j<=nrows(T);j++){write("'+str(stem)+'_m"+string(j)+".txt",string(T[j,1]));}\n'
src+='quit;\n';pathlib.Path(str(stem)+'.sing').write_text(src);os.environ['TMPDIR']=str(b.resolve());ts=time.time()
def limits():resource.setrlimit(resource.RLIMIT_FSIZE,(1900000,1900000))
with open(str(stem)+'.txt','w') as out:
 try:rc=subprocess.run(['Singular','-q',str(stem)+'.sing'],stdout=out,stderr=subprocess.STDOUT,timeout=a.seconds,preexec_fn=limits).returncode
 except subprocess.TimeoutExpired:rc=124
status={'rc':rc,'seconds':time.time()-ts,'prime':a.prime,'algorithm':a.algorithm};pathlib.Path(str(stem)+'_status.json').write_text(json.dumps(status,indent=2));print(status)
