import pathlib,subprocess,os,sympy as s,json,time
b=pathlib.Path('swarm/X30/runs');prime=1000000007;files=[];start=time.time();env=dict(os.environ,SW_TIMEOUT='15',SW_MEM_GB='4')
for i in range(16):
 if i:prime=int(s.nextprime(prime))
 log=b/('cert_homog_msolve_p'+str(prime)+'_driver.txt')
 with log.open('w') as out:rc=subprocess.run(['swarm/sw','run','X30','swarm/X30/cert_homog_msolve.py','--seconds','10','--prime',str(prime)],stdout=out,stderr=subprocess.STDOUT,env=env).returncode
 status=b/('cert_conic_homog_p'+str(prime)+'_status.json');d=json.loads(status.read_text());assert rc==0 and d['rc']==0,d
 files.append(str(status));print(i,prime,d['seconds'],flush=True)
(b/'cert_homog_prime_manifest.json').write_text(json.dumps(files,indent=2));print('COLLECTED',len(files),'seconds',time.time()-start)
