# Last updated 2026-11-22 23:06 by X41 (Codex)
"""Quadratic sign-extension certificate for the irreducible P candidate."""
import hashlib,subprocess
from pathlib import Path
from rur_newton import read_checkpoint,write_checkpoint
HERE=Path(__file__).resolve().parent
def main():
    src=HERE/'runs/rur_P_irreducibility.json.gz';d=read_checkpoint(src);assert d['irreducible_over_Q']
    selected=None
    for rec in d['records']:
        if not rec['good']:continue
        p=rec['prime']
        for fac in rec['factors']:
            cs=fac['coefficients'];n=fac['degree'];assert cs[-1]==1
            norm=((-1)**n*cs[0])%p
            symbol=pow(norm,(p-1)//2,p)
            if symbol==p-1:
                selected={'prime':p,'factor_degree':n,'factor_coefficients':cs,
                  'norm_of_t':norm,'legendre_power':symbol,'irreducible_factor_checked':fac['irreducible_checked']};break
        if selected is not None:break
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
      'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'witness':selected,
      'P_of_g_squared_irreducible':selected is not None,'degree':1612 if selected is not None else None,
      'proof':'At a good prime P is monic integral and squarefree, so O[t]/P is finite etale and normal. A square root of integral t in Q(t) would be integral and lie in this algebra. Its reduction would make t a square in every residue factor. The retained irreducible residue factor has nonsquare norm of t, contradiction. Thus t is nonsquare in Q(t); adjoining g with g^2=t has degree2, so irreducible P(g^2) has degree1612.',
      'scope':'Property of the explicit rational P candidate. Identification with actual source points requires all four Q coordinate source identities; equality with full Gamma11 is not asserted.'}
    write_checkpoint(HERE/'runs/rur_P_sign_extension.json.gz',out)
    print('SIGN_EXTENSION',None if selected is None else {k:v for k,v in selected.items() if k!='factor_coefficients'},'degree',out['degree'],flush=True)
if __name__=='__main__':main()
