# Last updated 2026-11-22 20:28 by X41 (Codex), structural assistant
"""Invertible weighted candidate offsets on the separately reduced ORIGINAL guard lines."""
import argparse,gzip,json,time,subprocess,resource,hashlib
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent
ratios={'g_m16':-16,'g_m8':-8,'g_2':2,'g_8':8}
weights={'s1v':2,'nr2':1,'nr3':3,'ni2':2,'s2v':4,'ni3':4}
def one(line):
    start=time.time();source=H/'runs'/('guard_affine_'+line+'.json.gz')
    d=json.loads(gzip.decompress(source.read_bytes()));oldnames=d['names'];old=fmpq_mpoly_ctx.get(oldnames,ordering=Ordering.lex)
    normal_names=[n[2:] for n in oldnames if n.startswith('u_') and n in d['active_variables']]
    n=len(normal_names);names=['e'+str(i) for i in range(n)]+['A','B','z'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
    gens=c.gens();A,B,z=gens[-3:];zero=c.constant(0);one=c.constant(1);ratio=ratios[line]
    maps=json.loads((H/'runs/candidate_regular.json').read_text());mnames=maps['names'];mc=fmpq_mpoly_ctx.get(mnames,ordering=Ordering.lex)
    images=[]
    for j,nm in enumerate(normal_names):
        mapping=maps['normal_maps'][nm];num=parse(mapping['numerator'],mc,mnames);den=parse(mapping['denominator'],mc,mnames)
        assert len(den)==1
        dm,dc=next(iter(den.to_dict().items()));assert not any(dm[2:]);denwt=dm[0]+dm[1]
        terms={}
        for m,co in num.to_dict().items():
            assert m[4]==0
            diff=weights[nm]-(m[0]+m[1]+3*m[2]+5*m[3]-denwt);assert diff>=0 and diff%2==0
            ex=(0,)*n+(m[2],m[3],diff//2)
            value=co*ratio**m[1]/(dc*ratio**dm[1]);terms[ex]=terms.get(ex,0)+value
        phi=c.from_dict(terms);images.append(gens[j]+phi)
    ni={oldnames.index('u_'+nm):j for j,nm in enumerate(normal_names)};xi=oldnames.index('a2v');yi=oldnames.index('a3v')
    allowed={0,xi,yi}|set(ni);records=[]
    for idx,row in enumerate(d['rows']):
        f=parse(row['polynomial'],old,oldnames)
        assert all(not any(m[k] for k in range(len(m)) if k not in allowed) for m in f.to_dict())
        def weight(m):return m[0]+3*m[xi]+5*m[yi]+sum(weights[normal_names[j]]*m[k] for k,j in ni.items())
        W=max(weight(m) for m in f.to_dict());grouped={}
        for m,co in f.to_dict().items():
            diff=W-weight(m);assert diff>=0 and diff%2==0
            ex=tuple(m[oldnames.index('u_'+nm)] for nm in normal_names)
            key=(0,)*n+(m[xi],m[yi],diff//2);terms=grouped.setdefault(ex,{})
            terms[key]=terms.get(key,0)+co
        raw=zero
        for ex,terms in grouped.items():
            term=c.from_dict(terms)
            for image,k in zip(images,ex):term*=image**k
            raw+=term
        if raw:
            power=min(m[-1] for m in raw.to_dict());unit=z**power
            normalized=raw/unit;unit*=normalized.leading_coefficient();normalized=raw/unit
            assert unit*normalized==raw
            deg=max(sum(m[:n]) for m in normalized.to_dict())
            constant=c.from_dict({m:co for m,co in normalized.to_dict().items() if not any(m[:n])})
        else:unit=one;normalized=zero;deg=-1;constant=zero
        records.append({'index':idx,'labels':row['labels'],'source_weight':int(W),'removed_unit':str(unit),
                        'polynomial':str(normalized),'offset_degree':int(deg),'constant_terms':len(constant)})
        print(line,'ROW',idx,'degree',deg,'terms',len(normalized),'constant',len(constant),flush=True)
        if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000:raise RuntimeError('Light RSS bound, no conclusion from stop')
    output={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),
            'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'line':line,'ratio':ratio,'names':names,
            'normal_names':normal_names,'normal_weights':[weights[nm] for nm in normal_names],
            'normal_images':list(map(str,images)),'guard':'tau!=0, equivalently z!=0; ratio fixed and nonzero',
            'rows':records,'scope':'Invertible offsets of the separately reduced original guard-line equations, with only rational/z units removed.'}
    payload=gzip.compress((json.dumps(output,separators=(',',':'),default=int)+'\n').encode(),mtime=0);assert len(payload)<2000000
    (H/'runs'/('guard_offsets_'+line+'.json.gz')).write_bytes(payload)
    print('DONE',line,'normals',normal_names,'zero_constant_quadratics',sum(x['offset_degree']<=2 and not x['constant_terms'] for x in records),
          'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'bytes',len(payload),flush=True)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--line',choices=['all']+list(ratios),default='all');args=ap.parse_args()
    for line in ratios if args.line=='all' else [args.line]:one(line)
