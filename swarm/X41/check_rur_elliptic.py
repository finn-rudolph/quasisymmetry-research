# Last updated 2026-11-22 23:41 by X41 (Codex), independent assistant
"""Native outward-rounded integer interval proof of all real elliptic signs.
No Arb or FLINT evaluation. Parent narrow intervals are certified afresh by
P endpoint signs and matched to independently isolated positive roots.
"""
import argparse,gzip,hashlib,json,math,resource,subprocess,sys,time
from fractions import Fraction
from pathlib import Path
from check_rur_real_intervals import read,stamp
HERE=Path(__file__).resolve().parent
sys.set_int_max_str_digits(0)
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--bits',type=int,default=2048);ap.add_argument('--fault',action='store_true');args=ap.parse_args();start=time.monotonic();bits=args.bits;assert bits>=1024;scale=1<<bits
    pp=HERE/'runs/rur_candidate_P.json.gz';hp=HERE/'runs/rur_smooth_NH_k1024.json.gz';rp=HERE/'runs/rur_complex_isolate_b1024.json.gz';ip=HERE/'runs/check_rur_real_intervals.json';P=read(pp);H=read(hp);roots=read(rp);intervals=json.loads(ip.read_text());assert intervals['complete'] and intervals['positive_t_roots']==34
    sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    assert roots['source_hashes'][pp.name]==intervals['source_sha256']==sha(pp);assert roots['source_hashes'][hp.name]==sha(hp)
    cs=list(map(int,P['primitive_integer_coefficients']));assert len(cs)==807;L=cs[-1];qs=[Fraction(v['value']) for v in H['coefficient_candidates']];assert H['name']=='NH' and len(qs)<=806
    den=math.lcm(*(q.denominator for q in qs));common=math.gcd(L,den);ns=[q.numerator*(den//q.denominator)*(L//common) for q in qs];ds=[i*c*(den//common) for i,c in enumerate(cs)][1:];ns+=([0]*(len(ds)-len(ns)));criterion=[d-4*n for d,n in zip(ds,ns)]
    def enclose(a,b):return (a.numerator*scale//a.denominator,-((-b.numerator*scale)//b.denominator))
    def mul(a,b):
        products=[x*y for x in a for y in b];return (min(products)//scale,-((-max(products))//scale))
    def evaluate(poly,x):
        value=(poly[-1]*scale,poly[-1]*scale)
        for c in reversed(poly[:-1]):a,b=mul(value,x);value=(a+c*scale,b+c*scale)
        return value
    def sign(value):
        if value[0]>0:return 1
        if value[1]<0:return -1
        raise AssertionError('INTERVAL_SIGN_UNRESOLVED_INCREASE_NATIVE_PRECISION')
    # Exact controls include negative factors and both rounding directions.
    assert 3*enclose(Fraction(-1,3),Fraction(1,3))[0]<=-scale
    assert mul((-scale,2*scale),(-3*scale,4*scale))==(-6*scale,8*scale)
    assert evaluate([1,0,1],(scale,scale))==(2*scale,2*scale)
    positive=[r for r in roots['roots'] if r['exactly_real'] and Fraction(r['real'][0])>0];assert len(positive)==34;coarse=[(Fraction(r['lower']),Fraction(r['upper'])) for r in intervals['intervals']['positive']];seen=set();reports=[]
    if args.fault:positive[0]['elliptic_status']='nonelliptic' if positive[0]['elliptic_status']=='elliptic' else 'elliptic'
    for rec in positive:
        a,b=map(Fraction,rec['real']);assert a<b and a>0 and list(map(Fraction,rec['imag']))==[0,0];which=[i for i,(c,d) in enumerate(coarse) if c<=a<b<=d];assert len(which)==1 and which[0] not in seen;seen.add(which[0]);ps=[sign(evaluate(cs,enclose(t,t))) for t in (a,b)];assert ps[0]*ps[1]==-1
        box=enclose(a,b);D=evaluate(ds,box);C=evaluate(criterion,box);sd,sc=sign(D),sign(C);elliptic=sd==sc;assert rec['elliptic_status']==('elliptic' if elliptic else 'nonelliptic')
        reports.append({'positive_root_index':which[0],'lower':str(a),'upper':str(b),'P_endpoint_signs':ps,'D_sign':sd,'D_minus_4N_sign':sc,'elliptic':elliptic,'D_integer_bounds':list(map(str,D)),'D_minus_4N_integer_bounds':list(map(str,C))})
        assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss<200000
    assert seen==set(range(34));reports.sort(key=lambda r:r['positive_root_index']);count=sum(r['elliptic'] for r in reports);assert count==19 and len(reports)-count==15
    out={'updated':stamp(),'passed':True,'precision_bits':bits,'bound_scale':'2^'+str(bits),'sources':{p.name:sha(p) for p in [pp,hp,rp,ip]},'positive_roots':34,'elliptic_sign_orbits':count,'nonelliptic_sign_orbits':34-count,'elliptic_real_parameter_pairs':2*count,'nonelliptic_real_parameter_pairs':2*(34-count),'root_certificates':reports,'seconds':time.monotonic()-start,'peak_RSS_KB':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'scope':'Native integer outward interval evaluation independently proves one root in each narrow interval, matches complete positive isolation, and classifies H(t)<1/4 for all34 roots. Exactly38 elliptic and30 nonelliptic real reconstructed parameter pairs. No Arb arithmetic used; noncandidate full-Gamma points remain outside scope.'};raw=json.dumps(out,separators=(',',':')).encode();packed=gzip.compress(raw,mtime=0);assert len(packed)<1900000;(HERE/'runs/check_rur_elliptic.json.gz').write_bytes(packed);print('PASS_NATIVE_INTERVALS',count,'elliptic_orbits',34-count,'nonelliptic_orbits','seconds',round(out['seconds'],3),'RSS',out['peak_RSS_KB'],'compressed_bytes',len(packed),flush=True)
if __name__=='__main__':main()
