"""M177 referee: the optional zero-head branch for form 7a's loop, tested on the 7a cases of indep_tests.lean.

resLoop2 = the lane's resLoop plus one branch: if m >= n >= 1 and the head b of g is 0 mod M, drop it and
multiply C by the head a of f (Res_{m,n}(f, g) = f_m Res_{m,n-1}(f, g) when g_n = 0: resultant_comm and
resultant_succ_left_deg). Writes zero_head_branch.lean. Run: python3 (no computation beyond text).
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
src = (HERE / "indep_tests.lean").read_text()
defs = re.findall(r"^def \w+ : ResCert where\n(?:  .*\n)+", src, re.M)
names = [re.match(r"def (\w+)", d).group(1) for d in defs]
LOOP = r'''
def resLoop2 (M : ℕ) (fuel : ℕ) :
    ℕ → ℕ → List ℕ → List ℕ → ℕ → ℕ → Option (ℕ × ℕ) :=
  Nat.rec (motive := fun _ => ℕ → ℕ → List ℕ → List ℕ → ℕ → ℕ → Option (ℕ × ℕ))
    (fun _ _ _ _ _ _ => none)
    (fun _ r m n f g F C =>
      bif Nat.beq n 0 then some (F, Nat.mod (Nat.mul C (Nat.mod (Nat.pow (headN g) m) M)) M)
      else bif Nat.beq m 0 then some (F, Nat.mod (Nat.mul C (Nat.mod (Nat.pow (headN f) n) M)) M)
      else bif Nat.blt m n then r n m g f F (Nat.mod (Nat.mul C (negPow M (Nat.mul m n))) M)
      else bif Nat.beq (headN g) 0 then r m (Nat.sub n 1) f (tailN g) F (Nat.mod (Nat.mul C (headN f)) M)
      else forceN (headN g) (fun b => forceN (headN f) (fun a =>
             forceN (Nat.mod (Nat.mul F (Nat.mod (Nat.pow b n) M)) M) (fun F' =>
             forceN (Nat.mod (Nat.mul (Nat.mul C b) (negPow M n)) M) (fun C' =>
               r (Nat.sub m 1) n (combPad M b (Nat.sub M a) (tailN f) (tailN g)) g F' C'))))) fuel

def resAtVals2 (M : ℕ) (fw gw : List ℤ) (Rw : ℤ) : Bool :=
  forceN (Nat.sub (lenL fw) 1) fun m => forceN (Nat.sub (lenL gw) 1) fun n =>
  Nat.blt (Nat.add (Nat.mul (fact (Nat.add m n)) (Nat.pow (maxN (maxAbsL fw) (maxAbsL gw)) (Nat.add m n)))
      (absZ Rw)) M &&
    Option.rec (motive := fun _ => Bool) false
      (fun FV => Nat.beq (Nat.gcd FV.1 M) 1 && Nat.beq FV.2 (Nat.mod (Nat.mul (modZ M Rw) FV.1) M))
      (resLoop2 M (Nat.add (Nat.mul 3 (Nat.add m n)) 3) m n
        (revAcc [] (modL M fw)) (revAcc [] (modL M gw)) 1 1)

def resAt2 (c : ResCert) (w : List ℕ) : Bool :=
  resAtVals2 (Nat.sub (Nat.pow 2 c.K) 1) (evalAllAt w c.f) (evalAllAt w c.g) (Int.mul c.content (elimAt w c.elim))
'''
# common factor of degree 2 (Res = 0, r = 0): f = (U^2+1)(U+2), g = (U^2+1)(U-3)(U+1); and of degree 1:
# f = (U-1)(U+2), g = (U-1)(U^2+3). R = 0 (empty eliminant), and a false claim R = 1.
def zl(c):
    return f"Int.ofNat (nat_lit {c})" if c >= 0 else f"Int.negSucc (nat_lit {-c - 1})"
def cert(name, fc, gc, el):
    fs = ", ".join(f"[({zl(c)}, nat_lit 0)]" for c in fc)
    gs = ", ".join(f"[({zl(c)}, nat_lit 0)]" for c in gc)
    return f"def {name} : ResCert where\n  r := 0\n  f := [{fs}]\n  g := [{gs}]\n  content := 1\n  elim := {el}\n  K := 61\n"
extra = [cert("cf2_zero", [2, 1, 2, 1], [-3, -2, -2, -2, 1], "[]"), cert("cf2_one", [2, 1, 2, 1], [-3, -2, -2, -2, 1], "[(1, [])]"),
         cert("cf1_zero", [-2, 1, 1], [-3, 3, -1, 1], "[]"), cert("cf1_one", [-2, 1, 1], [-3, 3, -1, 1], "[(1, [])]")]
out = ["module", "", "import QS.Defs.CertElim", "", "open QS.Cert QS.Cert.ModArith", "", "noncomputable section",
       LOOP] + defs + extra + ["end", ""]
for nm, lane, br in (("cf2_zero", "false", "true"), ("cf2_one", "false", "false"), ("cf1_zero", "true", "true"),
                     ("cf1_one", "false", "false")):
    out.append(f"example : (resHead {nm} && (resPoints {nm}).all (resAt {nm})) = {lane} := by decide +kernel")
    out.append(f"example : (resHead {nm} && (resPoints {nm}).all (resAt2 {nm})) = {br} := by decide +kernel")
for nm in names:
    good = nm.endswith("_ok") or (nm.startswith("formal_") and not nm.endswith("_neg"))
    if nm in ("compositeM_ok",):
        good = False   # lc 3 divides 2^128 - 1: F not prime to M (composite M only)
    exp = "true" if good else "false"
    out.append(f"example : (resHead {nm} && (resPoints {nm}).all (resAt2 {nm})) = {exp} := by decide +kernel")
(HERE / "zero_head_branch.lean").write_text("\n".join(out) + "\n")
print(len(names), "cases")
