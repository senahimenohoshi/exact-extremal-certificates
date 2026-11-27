import Mathlib.Data.Fintype.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fin.VecNotation
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Int.Order.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Integer-arithmetic certificates for the E₇ one-bit Bell bound.
The geometric passage from Bell strategies to Weyl vertices is proved in the
accompanying mathematical note. Coordinates in this file are multiplied by √8. -/

namespace E7Bell

open Finset

abbrev V := Fin 8 → ℤ

def base : V := ![-19,-15,-11,-7,-3,1,5,49]
def second : V := ![-39,9,21,13,-15,-3,25,-11]

def dot (x y : V) : ℤ := ∑ i, x i * y i
def lengthSq (x : V) : ℤ := ∑ i, x i ^ 2
def errorSq (u v : V) : ℤ := ∑ i, (5*u i-7*v i)^2

def evenClass (u : V) : Prop := (∀ i, u i % 4 = 0) ∨ (∀ i, u i % 4 = 2)
def centered (c x : ℤ) : ℤ := (5*c-7*x+10)%20-10

theorem nearest (q e : ℤ) (hl : -10 ≤ e) (hu : e ≤ 10) :
    e^2 ≤ (20*q+e)^2 := by
  rcases lt_trichotomy q 0 with h|h|h
  · have : 0 ≤ q*(10*q+e) :=
      mul_nonneg_of_nonpos_of_nonpos h.le (by omega)
    nlinarith
  · simp [h]
  · have : 0 ≤ q*(10*q+e) := mul_nonneg h.le (by omega)
    nlinarith

theorem one_coordinate (u c r : ℤ) (h : u%4=c) :
    centered c r ^ 2 ≤ (5*u-7*r)^2 := by
  let e := centered c r
  let q := (5*u-7*r-e)/20
  have hl : -10 ≤ e := by dsimp [e, centered]; omega
  have hu : e ≤ 10 := by dsimp [e, centered]; omega
  have eqn : 20*q+e=5*u-7*r := by
    dsimp [q,e,centered]
    omega
  simpa [eqn, e] using nearest q e hl hu

set_option maxRecDepth 8000
set_option maxHeartbeats 5000000

theorem even_class_gap (u : V) (h : evenClass u) : 248 ≤ errorSq u base := by
  have gen (c : ℤ) (hc : ∀ i, u i % 4 = c) :
      (∑ i, centered c (base i)^2) ≤ errorSq u base :=
    sum_le_sum (fun i _ => one_coordinate (u i) c (base i) (hc i))
  rcases h with h|h
  · have hs : (∑ i, centered 0 (base i)^2) = 248 := by decide
    simpa [hs] using gen 0 h
  · have hs : (∑ i, centered 2 (base i)^2) = 248 := by decide
    simpa [hs] using gen 2 h

/-- Four scaled Weyl vertices all have squared length 3192. Their one-bit
Bell score is the sum of two dot products divided by 16. -/
theorem energy_identity (s t p q : V) :
    errorSq (s+t) p + errorSq (s-t) q =
      50*(lengthSq s+lengthSq t)+49*(lengthSq p+lengthSq q)
      -70*(dot p (s+t)+dot q (s-t)) := by
  unfold errorSq lengthSq dot
  simp only [Pi.add_apply, Pi.sub_apply, mul_add, mul_sub, Finset.mul_sum]
  simp only [← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  ring

/-- The two vectors u and v are the sums/differences after independent
Weyl transformations carrying p and q to the displayed chamber vertex.
This is the exact arithmetic upper bound after the geometric reduction. -/
theorem score_le_563 (s t p q u v : V) (score : ℤ)
    (hs : lengthSq s = 3192) (ht : lengthSq t = 3192)
    (hp : lengthSq p = 3192) (hq : lengthSq q = 3192)
    (he : 16*score = dot p (s+t)+dot q (s-t))
    (hu : evenClass u) (hv : evenClass v)
    (hpu : errorSq (s+t) p = errorSq u base)
    (hqv : errorSq (s-t) q = errorSq v base) : score ≤ 563 := by
  have id := energy_identity s t p q
  rw [hs,ht,hp,hq,← he,hpu,hqv] at id
  have a := even_class_gap u hu
  have b := even_class_gap v hv
  omega

/-- One representative of each antipodal root, oriented by (1,2,4,…,128). -/
def roots : List V :=
  (List.finRange 8).flatMap (fun i =>
    ((List.finRange 8).filter (fun j => j < i)).map fun j k =>
      if k=i then 2 else if k=j then -2 else 0) ++
  ((List.range 256).filter fun m =>
    128 ≤ m && ((List.range 8).filter m.testBit).length = 4).map fun m k =>
      if m.testBit k.val then 1 else -1

private def sign (x : ℤ) := if x < 0 then (-1 : ℤ) else 1

/-- Bob outputs sign(z ⋅ R) for the selected message. -/
def response (z : V) : V := fun i =>
  (roots.map fun r => sign (dot z r) * r i).sum

/-- Alice chooses the better of the two messages and the locally better sign
independently for each input. This is eight times the physical Bell score. -/
def bestResponse8 (s t : V) : ℤ :=
  (roots.map fun r => max |dot s r| |dot t r|).sum

theorem witness :
    roots.length = 63 ∧ lengthSq base = 3192 ∧ lengthSq second = 3192 ∧
    response base = base ∧ response second = second ∧
    bestResponse8 base second = 8*563 := by
  decide

#print axioms score_le_563
#print axioms witness

end E7Bell
