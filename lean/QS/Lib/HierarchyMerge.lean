module

public import Mathlib.Data.List.Perm.Basic

/-! Structural merge and merge sort for kernel reduction. The fuel in a merge
bounds the number of comparisons. Even the fallback preserves the multiset. -/

@[expose] public section
namespace QS.Hierarchy.Laurent

variable {α : Type}

def mergeAux (le : α → α → Bool) : ℕ → List α → List α → List α
  | 0,x,y => x ++ y
  | _+1,[],y => y
  | _+1,x,[] => x
  | n+1,a::as,b::bs => if le a b then a :: mergeAux le n as (b::bs) else b :: mergeAux le n (a::as) bs

def merge (le : α → α → Bool) (a b : List α) := mergeAux le (a.length+b.length) a b

theorem merge_perm (le : α → α → Bool) (a b : List α) : (merge le a b).Perm (a++b) := by
  suffices ∀ (n : ℕ) (a b : List α), (mergeAux le n a b).Perm (a++b) from this _ _ _
  intro n
  induction n with
  | zero => intro a b; rfl
  | succ n ih =>
    rintro (_ | ⟨a,as⟩) (_ | ⟨b,bs⟩)
    · rfl
    · rfl
    · simp [mergeAux]
    change (if le a b then a :: mergeAux le n as (b::bs) else b :: mergeAux le n (a::as) bs).Perm _
    split
    · apply List.Perm.cons; apply ih
    · exact ((ih _ _).cons _).trans List.perm_middle.symm

def mergePairs (le : α → α → Bool) : List (List α) → List (List α)
  | a::b::cs => merge le a b :: mergePairs le cs
  | l => l

theorem mergePairs_perm (le : α → α → Bool) : ∀ (l : List (List α)), ((mergePairs le l).flatten).Perm l.flatten
  | [] | [_] => .refl _
  | a::b::cs => by
    simp only [mergePairs,List.flatten_cons]
    simpa [List.append_assoc] using (merge_perm le a b).append (mergePairs_perm le cs)

def mergeRounds (le : α → α → Bool) : ℕ → List (List α) → List α
  | 0,l => l.flatten
  | _+1,[] => []
  | _+1,[a] => a
  | n+1,a::b::cs => mergeRounds le n (mergePairs le (a::b::cs))

def sort (le : α → α → Bool) (l : List α) := mergeRounds le l.length (l.map fun a => [a])

theorem sort_perm (le : α → α → Bool) (l : List α) : (sort le l).Perm l := by
  have aux (n : ℕ) (ls : List (List α)) : (mergeRounds le n ls).Perm ls.flatten := by
    induction n generalizing ls with
    | zero => rfl
    | succ n ih =>
      rcases ls with _ | ⟨a, _ | ⟨b,cs⟩⟩
      · rfl
      · simp [mergeRounds]
      · exact (ih _).trans (mergePairs_perm le _)
  have h : (l.map (fun a => [a])).flatten = l := by induction l <;> simp_all
  simpa [sort,h] using aux l.length (l.map fun a => [a])

end QS.Hierarchy.Laurent
