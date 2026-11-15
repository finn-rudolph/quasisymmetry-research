"""Exact degree-truncated GB/Hilbert audit of the conic certificate.

The reconstructed rational candidate is untrusted. Verify homogeneity,
independent-prime coefficient agreement, input containment, selected exact
Buchberger S-pairs through degree15, and t^15 membership. Pair selection
uses only the product and chain criteria, with a recorded elementary graph
proof in audit_certificate.md. No full source GB is recomputed over Q.
"""
import argparse,gzip,json,hashlib,itertools,os,re,resource,subprocess,time
from collections import defaultdict
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly

ap=argparse.ArgumentParser()
ap.add_argument('--candidate',default='swarm/X30/runs/cert_homog_candidate.json')
ap.add_argument('--modular',default='swarm/X30/runs/cert_conic_homog_p32003_status.json')
ap.add_argument('--degree',type=int,default=15)
ap.add_argument('--seconds',type=int,default=180)
ap.add_argument('--prepare-only',action='store_true')
args=ap.parse_args();start=time.time()
meta=json.load(open(args.candidate));model=json.load(open(meta['source_model']))
names=meta['variables'];assert names==model['variables']
C=fmpq_mpoly_ctx.get(names,ordering='degrevlex')
texts=[]
for path in meta['basis_chunks']:texts.extend(json.load(gzip.open(path,'rt')))
polys=[fmpq_mpoly(v,C) for v in texts]
keep=[i for i,g in enumerate(polys) if g.total_degree()<=args.degree]
polys=[polys[i] for i in keep];texts=[texts[i] for i in keep]
lm=[tuple(g.monoms()[0]) for g in polys]
assert len(set(lm))==len(lm)
for g,lead in zip(polys,lm):
    assert g.leading_coefficient()==1
    assert all(sum(m)==sum(lead) for m in g.monoms())

# Independent check that the saved source is exactly generator-wise
# homogenization of the independently audited conic model.
conic=json.load(open('swarm/X30/runs/cert_conic.json'))
assert names==conic['variables']+['t']
assert len(model['equations'])==len(conic['equations'])
source=[]
for old,new in zip(conic['equations'],model['equations']):
    f=fmpq_mpoly(old,C);h=fmpq_mpoly(new,C);deg=int(f.total_degree())
    expected=C.from_dict({m[:-1]+(deg-sum(m[:-1]),):c for m,c in zip(f.monoms(),f.coeffs())})
    assert h==expected and all(sum(m)==deg for m in h.monoms())
    if deg<=args.degree:source.append(str(h))

groups=defaultdict(list)
for i in range(len(lm)):
    for j in range(i):
        L=tuple(max(a,b) for a,b in zip(lm[i],lm[j]))
        if sum(L)<=args.degree:groups[L].append((j,i))
selected=[];product_count=0;chain_count=0
cost=[len(f) for f in polys]
for L,edges in sorted(groups.items(),key=lambda q:(sum(q[0]),q[0])):
    nodes=[i for i,m in enumerate(lm) if all(a<=b for a,b in zip(m,L))]
    parent={i:i for i in nodes}
    def root(i):
        while parent[i]!=i:
            parent[i]=parent[parent[i]];i=parent[i]
        return i
    def union(i,j):
        ri,rj=root(i),root(j)
        if ri==rj:return False
        parent[rj]=ri;return True
    # If both leading monomials are below L in one coordinate, their LCM
    # properly divides L and the earlier degree group has resolved them.
    for v,lv in enumerate(L):
        below=[i for i in nodes if lm[i][v]<lv]
        if below:
            for j in below[1:]:union(below[0],j)
    pending=[]
    for i,j in edges:
        if all(min(a,b)==0 for a,b in zip(lm[i],lm[j])):
            product_count+=1;union(i,j)
        else:pending.append((i,j))
    for i,j in sorted(pending,key=lambda ij:cost[ij[0]]+cost[ij[1]]):
        if union(i,j):selected.append((i,j,L))
        else:chain_count+=1
    assert len({root(i) for i in nodes})==1
pairdata={'degree':args.degree,'basis_count':len(polys),
          'eligible_pairs':sum(map(len,groups.values())),
          'selected_pairs':len(selected),'product_pairs':product_count,'chain_pairs':chain_count,
          'pairs':[[i,j,list(L)] for i,j,L in selected]}
pairblob=gzip.compress(json.dumps(pairdata).encode(),mtime=0)
assert len(pairblob)<1900000,'Pair certificate must be split before writing'
Path('swarm/X30/runs/audit_homogeneous_pairs.json.gz').write_bytes(pairblob)
Path('swarm/X30/runs/audit_homogeneous_pairs.json').write_text(json.dumps({k:v for k,v in pairdata.items() if k!='pairs'},indent=2)+'\n')
print('PAIRS', {k:v for k,v in pairdata.items() if k!='pairs'},'seconds',time.time()-start,flush=True)
if args.prepare_only:raise SystemExit
assert meta['failed']==0,'Candidate contains failed rational reconstructions'

modmeta=json.load(open(args.modular));assert modmeta['rc']==0
modtext=b''.join(gzip.decompress(Path(p).read_bytes()) for p in modmeta['chunks']).decode()
prime=int(re.search(r'field characteristic:\s*(\d+)',modtext)[1])
assert prime==modmeta['prime']
modinput=Path(args.modular.replace('_status.json','.ms')).read_text().splitlines()
assert modinput[0]==','.join(names) and int(modinput[1])==prime
inputparts='\n'.join(modinput[2:]).split(',')
assert len(inputparts)==len(model['equations'])
for f,g in zip(inputparts,model['equations']):
    assert '(' not in f and ')' not in f,'msolve input must be fully expanded'
    assert fmpq_mpoly(f.strip(),C)==fmpq_mpoly(g,C)
block=modtext[modtext.index('[')+1:modtext.index(']:')]
modpolys=[fmpq_mpoly(f.strip(),C) for f in block.split(',') if f.strip()]
modgb={tuple(f.monoms()[0]):{tuple(m):int(c)%prime for m,c in zip(f.monoms(),f.coeffs())}
       for f in modpolys if f.total_degree()<=args.degree}
assert set(lm)==set(modgb),'Initial ideals differ'
for f,lead in zip(polys,lm):
    reduced={}
    for m,c in zip(f.monoms(),f.coeffs()):
        aa,bb=int(c.numerator),int(c.denominator)
        assert bb%prime,'Candidate coefficient denominator not a unit at test prime'
        val=aa*pow(bb,-1,prime)%prime
        if val:reduced[tuple(m)]=val
    assert reduced==modgb[lead],'Candidate disagrees with independent test prime'
print('PASS candidate homogeneity, monic leading terms, independent-prime full coefficient agreement',flush=True)

def monomial(ex):
    factors=[v if e==1 else v+'^'+str(e) for v,e in zip(names,ex) if e]
    return '*'.join(factors) or '1'
script='system("--cpus",1);\nring r=0,('+','.join(names)+'),dp;\n'
script+='ideal I='+',\n'.join(source)+';\nideal G='+',\n'.join(texts)+';\n'
script+='attrib(G,"isSB",1);\n'
script+='if(size(reduce(I,G))!=0){print("FAIL_INPUT");quit;}\nprint("INPUT_PASS");\npoly audit_sp;\n'
for k,(i,j,L) in enumerate(selected):
    mi=monomial(tuple(a-b for a,b in zip(L,lm[i])))
    mj=monomial(tuple(a-b for a,b in zip(L,lm[j])))
    script+='audit_sp=('+mi+')*G['+str(i+1)+']-('+mj+')*G['+str(j+1)+'];\n'
    script+='if(reduce(audit_sp,G)!=0){print("FAIL_PAIR_'+str(i)+'_'+str(j)+'");quit;}\n'
    if (k+1)%100==0:script+='print("PAIR_PROGRESS_'+str(k+1)+'");\n'
script+='print("TRUNCATED_GB_PASS");\n'
script+='if(reduce(t^'+str(args.degree)+',G)!=0){print("FAIL_POWER");quit;}\n'
script+='print("POWER_PASS");\nprint("EXACT_CERTIFICATE_PASS");\nquit;\n'
# Keep the large generated verification source in a memory file; all
# durable model/basis artifacts are already split below the protocol cap.
fd=os.memfd_create('X30_audit_homogeneous')
with os.fdopen(os.dup(fd),'wb') as memsource:memsource.write(script.encode())
os.lseek(fd,0,0)
cmd=['Singular','-q','/proc/self/fd/'+str(fd)]
def limits():
    resource.setrlimit(resource.RLIMIT_FSIZE,(1900000,1900000))
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
logpath=Path('swarm/X30/runs/audit_homogeneous_singular.txt');ts=time.time()
with logpath.open('w') as log:
    try:rc=subprocess.run(cmd,stdout=log,stderr=subprocess.STDOUT,timeout=args.seconds,pass_fds=(fd,),preexec_fn=limits).returncode
    except subprocess.TimeoutExpired:rc=124
os.close(fd)
log=logpath.read_text()
verified=rc==0 and 'EXACT_CERTIFICATE_PASS' in log and '?' not in log and 'FAIL_' not in log
result={'verified':verified,'returncode':rc,'degree':args.degree,'prime':prime,
        'basis_count':len(polys),'selected_pairs':len(selected),'script_sha256':hashlib.sha256(script.encode()).hexdigest(),
        'candidate':args.candidate,'source_model':meta['source_model'],
        'elapsed_seconds':time.time()-start,'Singular_seconds':time.time()-ts,
        'proof':'homogeneous truncated Buchberger criterion + degreewise modular Hilbert rank comparison'}
Path('swarm/X30/runs/audit_homogeneous.json').write_text(json.dumps(result,indent=2)+'\n')
print(result,flush=True)
assert verified,log[-2000:]
