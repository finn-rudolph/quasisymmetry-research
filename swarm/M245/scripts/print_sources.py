"""M245: print the degree-three coefficients of the sources of 12 for b = 0."""
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from leanprint import run

DS = ("du_add, du_sub, du_mul, du_pow, du_scalar, du_axial, du_u, du_v, du_neg, dv_add, dv_sub, dv_mul, dv_pow, "
      "dv_scalar, dv_axial, dv_u, dv_v, dv_neg, du_one, dv_one, du_zero, dv_zero, du_natCast, dv_natCast, "
      "Nat.reduceSub, pow_one, zero_mul, mul_zero, zero_add, add_zero, sub_zero, zero_sub, mul_one, one_mul, neg_zero")
CF = ("cf_add, cf_sub, cf_neg, cf_mul_00, cf_mul_10, cf_mul_01, cf_mul_20, cf_mul_11, cf_mul_02, cf_mul_30, "
      "cf_mul_21, cf_mul_12, cf_mul_03, cf_axial, cf_scalar, cf_one, cf_zero, cf_u, cf_v, cf_natCast, cf_ofNat, "
      "cf_pow_two, cf_pow_three, cf_pow_four, cf_degreePart, const_zero_fun, const_one_fun, mul_zero, zero_mul, "
      "add_zero, zero_add, sub_zero, zero_sub, neg_zero, mul_one, one_mul, ↓reduceIte, true_and, and_true, "
      "false_and, and_false, pow_zero, pow_one")
PI = ("Pi.add_apply, Pi.sub_apply, Pi.mul_apply, Pi.neg_apply, Pi.one_apply, Pi.zero_apply, Pi.natCast_apply, "
      "Pi.ofNat_apply, Pi.inv_apply, Pi.div_apply, Pi.pow_apply, Nat.cast_ofNat, Nat.cast_zero, Nat.cast_one")
D3 = [(3, 0), (2, 1), (1, 2), (0, 3)]
D2 = [(2, 0), (1, 1), (0, 2)]
LOW = ("cf_Hu_00 hb, cf_Hu_10 hb, cf_Hu_01 hb, cf_Hu_20 hb, cf_Hu_11 hb, cf_Hu_02 hb, cf_Hv_00 hb, cf_Hv_10 hb, "
       "cf_Hv_01 hb, cf_Hv_20 hb, cf_Hv_11 hb, cf_Hv_02 hb, cf_invF_00, cf_invF_10, cf_invF_01, cf_invF_20, "
       "cf_invF_11, cf_invF_02, cf_potential hb")
ex = []
for (i, j) in D3:
    ex.append((f"pot_{i}{j}", f"""example (hb : d.c.b = 0) : coeff d.potential {i} {j} = 0 := by
  rw [cf_potential₄ d {i} {j} (by norm_num)]
  simp only [H₂, H₃, H₄, hb, zero_div, Finset.sum_range_succ, Finset.sum_range_zero, {DS}]
  simp (config := {{ decide := true }}) only [{CF}]
  funext l
  simp only [{PI}]
  ring_nf
  trace_state
  sorry"""))
for (i, j) in D3:
    ex.append((f"invF_{i}{j}", f"""example : coeff Data.invF {i} {j} = 0 := by
  simp only [Data.invF, Finset.sum_range_succ, Finset.sum_range_zero]
  simp (config := {{ decide := true }}) only [{CF}]
  funext l
  simp only [{PI}]
  ring_nf
  trace_state
  sorry"""))
p.write_text if False else None
print(json.dumps(run(["QS.Lib.RankRowsJet3"], ex, "M245a")[0:2], indent=1, ensure_ascii=False))
