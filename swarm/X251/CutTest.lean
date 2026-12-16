module

import QS.Lib.ShellCutMatrix
import QS.Lib.ShellCutJets

open QS.IndependentClock.Shell.CutTest QS.Cert

noncomputable section

-- Project to s² multiples. At weight 6, residual s-degree is zero (10 choices) or one (1).
def atSix (m : ℕ) : ℕ :=
  let s := digit m 4
  if s < 2 then 0 else if s = 3 then unitRow 10 else unitRow (idx (m - 2*256^4))

def six : List ℕ :=
  (codes 2).map fun m =>
    ((sectionJet 0).terms.map fun t => (t.1 % 31).toNat * atSix (m + t.2)).sum

example : (sectionJet 0).ok = true ∧ six.length = 11 ∧ fullRank 11 six = true := by
  decide +kernel

example : fullRank 11 (six.drop 1) = false := by decide +kernel

example : (sectionJet 1).ok = true ∧ (sectionJet 1).terms.length = 62 := by decide +kernel
example : (sectionJet 3).ok = true ∧ (sectionJet 3).terms.length = 161 := by decide +kernel

-- At low column numbers, mix two higher jets with the quartic to
-- exercise nontrivial row operations and pivot selection.
def lowBlock (n k : ℕ) : List ℕ :=
  ((codes (11-n)).take k).map fun m => row m (sectionJet n).terms

example : fullRank 56 (lowBlock 2 16 ++ lowBlock 1 20 ++ lowBlock 0 56) = true := by
  decide +kernel
example : fullRank 56 (lowBlock 2 16 ++ lowBlock 1 20 ++ lowBlock 0 10) = false := by
  decide +kernel


-- The highest 100 columns and their corresponding multiples of the quartic.
example : fullRank 100 (((multiples 0).take 100).map (· >>> (25 * 2060))) = true := by
  decide +kernel

#print axioms QS.IndependentClock.Shell.CutTest.spans
#print axioms QS.IndependentClock.Shell.CutTest.sectionJet_gives
#print axioms QS.IndependentClock.Shell.CutTest.fullRank_sound
#print axioms QS.IndependentClock.Shell.CutTest.row_spec
#print axioms QS.IndependentClock.Shell.CutTest.idx_spec
end
