# Last updated 2026-11-22 23:08 by X41 (Codex)
"""Identify the reconstructed field's local branch at the original37 seed."""
import hashlib,json,math,subprocess
from fractions import Fraction
from pathlib import Path
from flint import fmpz_poly
from rur_newton import read_checkpoint,write_checkpoint
from rur_exact_source import integer_poly
HERE=Path(__file__).resolve().parent
def main():
    p=37;g=19;t=g*g%p;paths=[HERE/'runs/rur_candidate_P.json.gz']
    data=read_checkpoint(paths[0]);P=fmpz_poly(list(map(int,data['primitive_integer_coefficients'])));L=int(P.leading_coefficient());der=int(P.derivative()(t))%p
    recs=[]
    for name,expected in zip(('NX','NY','NH'),(13*pow(g,-1,p)%p,33*pow(g,-1,p)%p,pow(g,-1,p))):
        path=HERE/'runs'/f'rur_smooth_{name}_k1024.json.gz';paths.append(path);d=read_checkpoint(path)
        q,den=integer_poly([Fraction(v['value']) for v in d['coefficient_candidates']]);common=math.gcd(den,L)
        numerator=int(q(t))*(L//common)%p;denominator=(den//common)*der%p
        got=numerator*pow(denominator,-1,p)%p if denominator else None
        recs.append({'name':name,'numerator':numerator,'denominator':denominator,'expected':expected,'actual':got,'matches':got==expected})
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
      'source_hashes':{q.name:hashlib.sha256(q.read_bytes()).hexdigest() for q in paths},'prime':p,'t':t,'g':g,
      'P_value':int(P(t))%p,'P_derivative':der,'coordinates':recs,
      'simple_branch_identified':int(P(t))%p==0 and der!=0 and all(v['matches'] for v in recs),
      'scope':'If all four exact Q source identities pass, this simple p37 root and the original source-Jacobian unit identify the same unique Hensel branch as the independently checked quadratic37 obstruction. No arbitrary free-a8 uniformity is inferred.'}
    write_checkpoint(HERE/'runs/rur_prime37_identify.json.gz',out)
    print('PRIME37_IDENTIFICATION',out['simple_branch_identified'],'P',out['P_value'],'derivative',der,'coordinates',recs,flush=True)
if __name__=='__main__':main()
