# Last updated 2026-11-22 17:45 by X41 (Codex), independent assistant
"""Guard certificate driver selecting the newly affine-reduced original models.
Imports the generic certificate implementation without changing queued files.
"""
import gzip,json
from pathlib import Path
import guard_generic_gb as engine
from parameter_inputs import parse_terms

HERE=Path(__file__).resolve().parent
original_model=engine.model_data

def model_data(line,smoke):
    if line=='hzero' or smoke:return original_model(line,smoke)
    source=HERE/'runs'/('guard_affine_'+line+'.json.gz');d=json.loads(gzip.decompress(source.read_bytes()))
    original=HERE/'runs'/('guard11_'+line+'.json.gz');old=json.loads(gzip.decompress(original.read_bytes()))
    assert engine.cert.sha(original)==d['source_sha256']
    assert d['normalization']=='v_s0=1' and d['guard']=='tau!=0'
    names=[n for n in d['active_variables'] if n!='tau'];polys=[row['polynomial'] for row in d['rows']]
    labels=[row['labels'] for row in d['rows']]
    for p in polys:
        for _,mon in parse_terms(p):assert set(mon)<=set(names)|{'tau'}
    meta={'original_reduction':engine.cert.ref(original),'original_reduction_sha256':engine.cert.sha(original),
      'original_J':old['source'],'original_J_sha256':old['source_sha256'],'parameterization':old['parameterization'],
      'normalization':'v_s0=1','guard':'tau!=0','original_invisible_normal_columns':old['original_invisible_normal_columns'],
      'free_after_normal_elimination':old['free_after_elimination'],'free_directions':d['free_directions'],
      'omitted_unknowns':[n for n in d['names'] if n!='tau' and n not in names],
      'normal_pivots':len(old['pivots']),'background_pivots':d['pivots'],
      'equivalence':'Original J specialized first; normal and background pivots divide only rational*tau^k units. No low-normal candidates or divided generic-chart specialization. All eliminated and free coordinates retained for reconstruction.'}
    return source,d,names,polys,labels,meta

if __name__=='__main__':
    engine.model_data=model_data
    engine.main()
