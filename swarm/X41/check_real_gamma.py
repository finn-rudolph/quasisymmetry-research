# Last updated 2026-11-22 21:47 by X41 (Codex), independent assistant
"""Independent Fraction interval replay of real four-core contraction boxes.
No floats, root finding, flint interval arithmetic or GB in the certificate.
"""
import gzip,itertools,json,resource,subprocess,sys,time
from fractions import Fraction as F
from pathlib import Path
from parameter_inputs import parse_terms
import affine_gb as files
HERE=Path(__file__).resolve().parent
sys.set_int_max_str_digits(0)

def polynomial(text,names):
    d={}
    for c,m in parse_terms(text):
        assert set(m)<=set(names);e=tuple(m.get(v,0) for v in names);d[e]=d.get(e,F(0))+F(c)
    return {e:c for e,c in d.items() if c}
def add(x,y):return x[0]+y[0],x[1]+y[1]
def neg(x):return -x[1],-x[0]
def mul(x,y):
    values=[a*b for a in x for b in y];return min(values),max(values)
def power(x,k):
    if not k:return F(1),F(1)
    if k%2:return x[0]**k,x[1]**k
    values=[x[0]**k,x[1]**k]
    return (F(0) if x[0]<=0<=x[1] else min(values)),max(values)
def magnitude(x):return max(abs(x[0]),abs(x[1]))
def evaluate(poly,box):
    limits=[max((e[j] for e in poly),default=0) for j in range(4)]
    powers=[[power(box[j],k) for k in range(n+1)] for j,n in enumerate(limits)]
    acc=F(0),F(0)
    for e,c in poly.items():
        term=c,c
        for j,k in enumerate(e):
            if k:term=mul(term,powers[j][k])
        acc=add(acc,term)
    return acc
def determinant(matrix):
    ans=F(0)
    for p in itertools.permutations(range(4)):
        term=F((-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4)))
        for i,j in enumerate(p):term*=matrix[i][j]
        ans+=term
    return ans
def strength(x):
    assert 0<=x<1
    if not x:return '0'
    k=0
    while x<F(1,10**(k+1)):k+=1
    return '1/'+str(10**k)

def main():
    start=time.monotonic();paths=[HERE/'runs'/s for s in ('real_gamma_interval.json','scaled_conditional.json','candidate_presentation.json','candidate_forward_reduce.json','candidate_compare.json','check_exceptional_sources.json','scaled_offset_short.json.gz')]
    cert,model,candidate,forward,comparison,prior=[json.loads(path.read_text()) for path in paths[:-1]]
    kdata=json.loads(gzip.decompress(paths[-1].read_bytes()))
    assert cert['source_sha256']==files.sha(paths[1]) and cert['K_source_sha256']==files.sha(paths[-1])
    assert model['source_sha256']==files.sha(paths[2]) and cert['coordinate_order']==model['names']==['A','B','r','z']
    assert cert['source_rows']==[0,1,6,12] and prior['passed']
    for path in (paths[2],paths[3],paths[4]):assert prior['sources'][files.ref(path)]==files.sha(path),'previous source replay no longer matches'
    bylabel={(r['stage'],r['label']):r['poly'] for r in candidate['residual']}
    polys=[];inverse_images=[]
    for i in cert['source_rows']:
        row=model['rows'][i];poly=polynomial(row['poly'],model['names']);polys.append(poly);back={}
        for (a,b,r,z),c in poly.items():
            h=row['weight_max']-3*a-5*b-r-2*z;assert h>=0;e=(h,r,a,b);assert e not in back;back[e]=c
        for label in row['labels']:assert back==polynomial(bylabel[tuple(label)],('h0','g0','a2v','a3v'))
        inverse_images.append(back)
    # The first two old rows are the actual forward F,G, up to scalar units.
    scales=[]
    for actual,text in zip(inverse_images[:2],(forward['F'],forward['G'])):
        expected=polynomial(text,('h0','g0','a2v','a3v'));assert actual.keys()==expected.keys()
        scale=actual[next(iter(actual))]/expected[next(iter(actual))];assert scale
        assert all(actual[e]==scale*c for e,c in expected.items());scales.append(str(scale))
    labels=('D[0,0,7]','D[6,0,1]')
    for actual,label in zip(inverse_images[2:],labels):
        rec=next(r for r in comparison['comparisons'] if r['label']==label)
        assert actual==polynomial(rec['old'],('h0','g0','a2v','a3v'))
        assert polynomial(rec['new_multiplier'],('h0','g0','a2v','a3v'))=={(2,2,0,0):F(1,960)}
        assert rec['new']==next(r['H'] for r in forward['nonzero_remainders'] if r['label']==label)
    K=polynomial(kdata['K'],model['names'])
    jac=[]
    for f in polys:
        row=[]
        for j in range(4):
            derivative={}
            for e,c in f.items():
                if e[j]:n=list(e);n[j]-=1;derivative[tuple(n)]=c*e[j]
            row.append(derivative)
        jac.append(row)
    records=[];boxes=[]
    for index,data in enumerate(cert['boxes']):
        center=list(map(F,data['center']));radii=list(map(F,data['radii']));C=[list(map(F,row)) for row in data['inverse_approximation']]
        assert len(center)==len(radii)==len(C)==4 and all(r>0 for r in radii) and all(len(row)==4 for row in C)
        box=[(x-r,x+r) for x,r in zip(center,radii)];boxes.append(box);det=determinant(C);assert det
        Fcenter=[evaluate(poly,[(x,x) for x in center]) for poly in polys];assert all(a==b for a,b in Fcenter)
        Jbox=[[evaluate(poly,box) for poly in row] for row in jac];ratios=[];images=[]
        for i in range(4):
            correction=sum((C[i][k]*Fcenter[k][0] for k in range(4)),F(0));bound=F(0)
            for j in range(4):
                interval=(F(int(i==j)),F(int(i==j)))
                for k in range(4):interval=add(interval,neg(mul((C[i][k],C[i][k]),Jbox[k][j])))
                bound+=magnitude(interval)*radii[j]
            ratio=bound/radii[i];image=(abs(correction)+bound)/radii[i];assert ratio<1 and image<1
            assert ratio<=F(data['contraction_row_bounds'][i]) and image<=F(data['self_map_row_bounds'][i])
            ratios.append(ratio);images.append(image)
        r,z=box[2],box[3];assert z[0]>0
        guard=[r]+[add(r,(F(k),F(k))) for k in (8,16,-2,-8)];assert all(a*b>0 for a,b in guard)
        elliptic=mul(r,add(r,(F(-4),F(-4))));assert elliptic[0]>0 or elliptic[1]<0
        assert data['elliptic']==(elliptic[0]>0)
        kval=evaluate(K,box);assert kval[0]*kval[1]>0
        stored=tuple(map(F,data['K_interval']));assert stored[0]<=kval[0]<=kval[1]<=stored[1]
        records.append({'index':index,'contraction_strict_upper_bound':strength(max(ratios)),
          'self_map_strict_upper_bound':strength(max(images)),'inverse_matrix_determinant_nonzero':True,
          'z_positive':True,'original_guard_nonzero':True,'K_nonzero':True,'elliptic':elliptic[0]>0})
        print('INDEPENDENT_EXACT_BOX',index,'CONTRACTION_LT',strength(max(ratios)),'SELF_MAP_LT',strength(max(images)),'ELLIPTIC',elliptic[0]>0,flush=True)
        assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss<200000
    separations=[]
    for i,j in itertools.combinations(range(len(boxes)),2):
        coordinate=next((k for k in (2,3) if boxes[i][k][1]<boxes[j][k][0] or boxes[j][k][1]<boxes[i][k][0]),None)
        assert coordinate is not None,'background boxes do not yet certify distinct parameter pairs'
        separations.append([i,j,model['names'][coordinate]])
    assert len(records)==5 and sum(r['elliptic'] for r in records)==2
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','passed':True,'sources':{files.ref(path):files.sha(path) for path in paths},
      'arithmetic':'Independent Python Fraction intervals and exact permutation determinant; no numerical root finder or flint arithmetic.',
      'forward_F_G_scalars':scales,'records':records,'pairwise_parameter_box_separations':separations,
      'distinct_real_parameter_pairs_proved':10,'distinct_elliptic_parameter_pairs_proved':4,
      'seconds':time.monotonic()-start,'peak_rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
      'scope':'Each contraction box contains a unique real four-core root with z>0, original guard and K nonzero. Prior independently replayed original-forward identities turn it into a normalized stage11 resonance. Positive and negative h lifts give ten distinct real parameter pairs, four elliptic. Lower bounds only.'}
    (HERE/'runs/check_real_gamma.json').write_text(json.dumps(out,indent=2)+'\n')
    print('TEN_REAL_PAIRS_FOUR_ELLIPTIC_INDEPENDENTLY_CERTIFIED','SECONDS',round(out['seconds'],3),'RSS_KB',out['peak_rss_kb'],flush=True)
if __name__=='__main__':main()
