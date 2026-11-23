# Last updated 2026-11-22 23:27 by X41 (Codex), structural assistant
"""Exact leading/content gates for three finite/proper T-curve exclusions."""
import gzip,json,time,subprocess,hashlib
from pathlib import Path
from fractions import Fraction
from flint import fmpq_mpoly_ctx,fmpq_poly,nmod_poly,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent;start=time.time();p=65521
def load(s):return json.loads(gzip.decompress((H/'runs'/s).read_bytes()))
d=load('stage10_T_parameter.json.gz');names=d['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'prime':p,'local_base':'Z[r]_(65521,r-6)','models':[]}
for kind,n,expected in [('RS',4775,'SCALAR_EMPTY_AND_INFINITY'),('RS',232,'SCALAR_EMPTY_AND_INFINITY'),('JL',1232,'EMPTY BACKGROUND')]:
    case=next(q for q in d['cases'] if ''.join(q['pair'])==kind);info,power=next(q for q in case['factors'] if q[0]['term_count']==n)
    W=sum((parse(load(s)['polynomial'],c,names) for s in info['sum_shards']),c.constant(0));assert hashlib.sha256(str(W).encode()).hexdigest()==info['sha256_polynomial']
    path='stage10_T_curve_'+kind+'_n'+str(n)+'_r6.json.gz';probe=load(path);node=probe['tree'];assert node['status']==expected and node['finite_B_cover_options']
    polys=[]
    for zdeg in range(W.degrees()[3]+1):
        vec=[0]*(max((m[2] for m in W.to_dict() if m[3]==zdeg),default=-1)+1)
        for m,co in W.to_dict().items():
            if m[3]==zdeg:vec[m[2]]=co
        polys.append(fmpq_poly(vec))
    g=nmod_poly([],p);trace=[];degree_preserved=False
    for i,f in enumerate(polys):
        if not f:continue
        values=[]
        for a in f.coeffs():
            v=Fraction(str(a));assert v.denominator%p;values.append(v.numerator*pow(v.denominator,-1,p)%p)
        fp=nmod_poly(values,p);degree_preserved=degree_preserved or fp.degree()==f.degree()
        gg,s,t=g.xgcd(fp);assert gg==s*g+t*fp
        trace.append({'z_degree':i,'rational_coefficient':[str(a) for a in f.coeffs()],'old':[int(a) for a in g.coeffs()],'coefficient_modp':[int(a) for a in fp.coeffs()],
                      's':[int(a) for a in s.coeffs()],'t':[int(a) for a in t.coeffs()],'gcd':[int(a) for a in gg.coeffs()]});g=gg
        if g.degree()==0:break
    assert g==1 and degree_preserved
    lead=polys[-1];value=Fraction(str(lead(6)));assert value.numerator%p and value.denominator%p
    assert len(probe['W_raw'])-1==W.degrees()[3]
    out['models'].append({'case':kind,'curve_terms':n,'curve_shards':info['sum_shards'],'z_degree':int(W.degrees()[3]),
      'z_leading_coefficients_ascending_r':[str(a) for a in lead.coeffs()],'z_leading_at_r6':str(value),'no_vertical_factor_bezout':trace,
      'fibre_manifest':path,'fibre_sha256':hashlib.sha256((H/'runs'/path).read_bytes()).hexdigest(),'fibre_status':node['status'],
      'finite_B_cover_options':node['finite_B_cover_options']})
payload=gzip.compress(json.dumps(out,separators=(',',':'),default=int).encode(),mtime=0);assert len(payload)<1900000
(H/'runs/stage10_T_curve_models.json.gz').write_bytes(payload);print('PASS three nonvertical curve models, degree-preserving z leading coefficients, and full finite/proper fibre gates; seconds',round(time.time()-start,3),flush=True)
