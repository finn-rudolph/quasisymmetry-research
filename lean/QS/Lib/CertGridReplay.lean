module

public import QS.Defs.CertElim

public section
namespace QS.Cert.ElimReplay
noncomputable section

/-- Check a contiguous section of the original interpolation grid. -/
@[expose] def interval (c : ResCert) (ds : List ℕ) (s n : ℕ) :=
  (((grid ds).drop s).take n).all (resAt c)

theorem join (c : ResCert) (ds : List ℕ) (s n m : ℕ) (ha : interval c ds s n = true)
    (hb : interval c ds (s+n) m = true) : interval c ds s (n+m) = true := by
  unfold interval at *
  simpa only [List.take_add,List.all_append,List.drop_drop,Nat.add_comm n s,ha,hb] using
    (Bool.and_self true)

theorem cover (c : ResCert) (ds : List ℕ) (n : ℕ) (hd : resBounds c = ds)
    (hlen : (grid ds).length ≤ n) (h : interval c ds 0 n = true) :
    ∀ w ∈ resPoints c, resAt c w = true := by
  rw [resPoints,hd]
  simpa only [interval,List.drop_zero,List.take_of_length_le hlen,List.all_eq_true] using h

end
end QS.Cert.ElimReplay
