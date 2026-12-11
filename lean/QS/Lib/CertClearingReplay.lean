module

public import QS.Defs.CertTwisted

public section
namespace QS.Cert.Place.ClearingReplay
noncomputable section

/-- The frozen term operation of the twisted substitution. -/
@[expose] def term (c : Clearing) (t : ℤ × ℕ) : Option Poly :=
  (List.range c.arity).foldlM (fun a j => (twistImage j).times twistPairs (digit t.2 j) a)
    (Poly.mk [(t.1,0)] c.source.den)

/-- The expected monomial image for an eta-free source term. The checker below
verifies it against the frozen substitution at every source term. -/
@[expose] def monomial (c : Clearing) (t : ℤ × ℕ) : Poly :=
  let u := digit t.2 4
  let v := digit t.2 5
  let ds := (List.range c.jets).foldl (fun a j => a + digit t.2 (26+2*j)) u
  let es := (List.range c.jets).foldl (fun a j => a + digit t.2 (27+2*j)) v
  let m := t.2 - u*256^4 - v*256^5 + u*256^26 + v*256^27 + ds*256^8 + es*256^9
  ⟨[(t.1,cancelCode twistPairs m)],c.source.den⟩

@[expose] def agrees (c : Clearing) (t : ℤ × ℕ) : Bool :=
  (term c t).map (fun p => (p.num,p.den)) == some ((monomial c t).num,(monomial c t).den)

private theorem poly_injective (p q : Poly) (h : (p.num,p.den) = (q.num,q.den)) : p = q := by
  cases p; cases q; simp_all

private theorem term_eq {c : Clearing} {t : ℤ × ℕ} (h : agrees c t = true) :
    term c t = some (monomial c t) := by
  obtain ⟨p,hp,hv⟩ := Option.map_eq_some_iff.mp (beq_iff_eq.mp h)
  exact hp.trans (congrArg some (poly_injective _ _ hv))

@[expose] def interval (c : Clearing) (s n : ℕ) : Bool := ((c.source.num.drop s).take n).all (agrees c)

theorem join (c : Clearing) (s n m : ℕ) (ha : interval c s n = true)
    (hb : interval c (s+n) m = true) : interval c s (n+m) = true := by
  unfold interval at *
  simpa only [List.take_add,List.all_append,List.drop_drop,Nat.add_comm n s,ha,hb] using
    (Bool.and_self true)

private theorem collected (c : Clearing) (ts : CPoly) (h : ts.all (agrees c) = true) :
    Branch.collect (term c) ts = some (ts.map (monomial c)) := by
  induction ts with
  | nil => rfl
  | cons t ts ih =>
    simp only [List.all_cons,Bool.and_eq_true] at h
    simp [Branch.collect,term_eq h.1,ih h.2]

@[expose] def sum (c : Clearing) : Poly :=
  let ts := c.source.num.map (monomial c)
  Poly.sumRounds ts.length ts

theorem substitute (c : Clearing) (n : ℕ) (hlen : c.source.num.length ≤ n)
    (h : interval c 0 n = true) :
    c.source.substitute c.arity twistPairs twistImage = some (sum c) := by
  simp only [interval,List.drop_zero,List.take_of_length_le hlen] at h
  unfold Poly.substitute
  change (do let ts ← Branch.collect (term c) c.source.num; pure (Poly.sumRounds ts.length ts)) = _
  rw [collected c _ h]
  rfl

end
end QS.Cert.Place.ClearingReplay
