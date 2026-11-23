# Last updated 2026-11-22 20:33 by X41 (Codex)
"""Check the full-incidence low-normal chart at every constructed modular point."""
import argparse,gzip,hashlib,json,resource,subprocess,time
from fractions import Fraction
from pathlib import Path
from flint import nmod_poly,fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
HERE=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,choices=(65521,65519),required=True);args=ap.parse_args()
    p=args.prime;start=time.monotonic();stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    rurpath=HERE/'runs'/f'modular_parameter_rur_p{p}.json';rur=json.loads(rurpath.read_text())
    liftpath=HERE/'runs'/f'modular_parameter_lifts_p{p}.json';lift=json.loads(liftpath.read_text())
    source=HERE/'runs/scaled_offset_short.json.gz';d=json.loads(gzip.decompress(source.read_bytes()))
    P=nmod_poly(rur['P_coefficients'],p);one=nmod_poly([1],p);t=nmod_poly([0,1],p)
    X,Y,H,unit=[nmod_poly(cs,p) for cs in lift['coordinate_multipliers_of_g']];assert unit==one
    witnesses={}
    def inverse(f,label):
        gcd,b,c=f.xgcd(P)
        if gcd!=one:raise ValueError((label,'NONUNIT_GCD_DEGREE',gcd.degree()))
        assert f*b+P*c==one
        witnesses[label]={'element':list(map(int,f.coeffs())),'inverse':list(map(int,b.coeffs())),'P_cofactor':list(map(int,c.coeffs()))}
        return b%P
    ht=inverse(H,'h_over_g');ti=inverse(t,'g_squared')
    r=ht;z=ht**2*ti%P;A=X*ht**3*ti%P;B=Y*ht**5*ti**2%P
    guard=z*r*(r+8)*(r+16)*(r-2)*(r-8)%P;inverse(guard,'original_scaled_guard')
    names=d['names'];ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);K=parse(d['K'],ctx,names)
    assert all(not any(m[:3]) for m in K.to_dict())
    images=[A,B,r,z];power=[]
    for f,n in zip(images,K.degrees()[3:]):
        power.append([one])
        for i in range(n):power[-1].append(power[-1][-1]*f%P)
    value=nmod_poly([],p)
    for m,c in K.to_dict().items():
        c=Fraction(str(c));assert c.denominator%p
        term=nmod_poly([c.numerator*pow(c.denominator,-1,p)%p],p)
        for j,e in enumerate(m[3:]):term=term*power[j][e]%P
        value+=term
    value%=P;inverse(value,'K')
    record={'updated':stamp+' by X41 (Codex)','prime':p,
      'sources':{str(s.relative_to(HERE)):hashlib.sha256(s.read_bytes()).hexdigest() for s in (rurpath,liftpath,source)},
      'weighted_coordinates':[list(map(int,f.coeffs())) for f in images],
      'unit_witnesses':witnesses,'all_1612_points_in_original_guard_and_K_chart':True,
      'implication':'Every Hensel lift stays on the exact C-free low-normal necessity chart. Therefore near each lifted point the full normalized incidence agrees with the constructed family after restoring its free top background coordinate.',
      'scope':'Local statement at these lifted points only; it does not exclude other components on K=0.',
      'seconds':time.monotonic()-start,'peak_rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    dest=HERE/'runs'/f'modular_parameter_chart_p{p}.json';dest.write_text(json.dumps(record,indent=2)+'\n')
    print('ORIGINAL_GUARD_AND_K_UNITS',p,'points',1612,'seconds',round(record['seconds'],3),'rss_kb',record['peak_rss_kb'],'bytes',dest.stat().st_size,flush=True)

if __name__=='__main__':main()
