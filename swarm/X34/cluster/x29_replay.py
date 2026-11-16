"""Run an exported sorted-lift manifest, using a memfd (no oversized file).
On local workstation invoke only via swarm/sw run X34 with <=4GB and timeout.
On cluster parent orchestrator owns scheduling and memory allocation.
"""
import argparse,hashlib,json,os,resource,subprocess,time
from pathlib import Path
ap=argparse.ArgumentParser();ap.add_argument('manifest');ap.add_argument('--seconds',type=int,default=7200)
a=ap.parse_args();assert 1<=a.seconds<=10800
m=json.loads(Path(a.manifest).read_text());body=b''.join(Path(p).read_bytes() for p in m['source_parts'])
assert hashlib.sha256(body).hexdigest()==m['source_sha256']
fd=os.memfd_create('X34_cluster_lift');os.write(fd,body);os.lseek(fd,0,0)
stem=m['stem'];t=time.time()
def limits():
 resource.setrlimit(resource.RLIMIT_CORE,(0,0));resource.setrlimit(resource.RLIMIT_FSIZE,(1900000,1900000))
with open(stem+'.solver.txt','w') as log:
 try:rc=subprocess.run(['Singular','-q',f'/proc/self/fd/{fd}'],stdout=log,stderr=subprocess.STDOUT,pass_fds=(fd,),timeout=a.seconds,preexec_fn=limits).returncode
 except subprocess.TimeoutExpired:rc=124
os.close(fd)
r=dict(returncode=rc,seconds=time.time()-t,manifest=a.manifest,certificate_verified=False)
Path(stem+'.status.json').write_text(json.dumps(r,indent=2));print(json.dumps(r),flush=True)
