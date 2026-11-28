import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

open Finset
namespace AlternatingChain

/-- One bond of the periodic square decomposition. -/
theorem bond_square {a h k : ℝ} (ha : 0 ≤ a) (hr : h = a * (1 - k)) :
    2 * (h - a / (1 + a)) + (k^2 - h^2) =
      (1 - a) / (1 + a) * (h - k)^2 := by
  rw [hr]
  field_simp [show 1 + a ≠ 0 by linarith]
  ring

/-- The boundary contribution cancels for every closed cell. -/
theorem cell_squares (N : ℕ) (a h : ℕ → ℝ)
    (ha : ∀ i < N, 0 ≤ a i) (hr : ∀ i < N, h i = a i * (1 - h (i+1)))
    (hc : h N = h 0) :
    2 * (∑ i ∈ range N, (h i - a i / (1 + a i))) =
      ∑ i ∈ range N, (1 - a i) / (1 + a i) * (h i - h (i+1))^2 := by
  have H := Finset.sum_congr (rfl : range N = range N) (fun i hi =>
    bond_square (ha i (mem_range.mp hi)) (hr i (mem_range.mp hi)))
  have ht : ∑ i ∈ range N, ((h (i+1))^2 - (h i)^2) = 0 := by
    rw [Finset.sum_range_sub (fun i => (h i)^2), hc, sub_self]
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, ht, add_zero] at H
  exact H

theorem exponential_gap_bound (N : ℕ) (d h : ℕ → ℝ) {t : ℝ} (ht : 0 < t)
    (hd : ∀ i < N, 0 < d i) (hc : h N = h 0)
    (hr : ∀ i < N, h i = Real.exp (-(d i * t)) * (1 - h (i+1))) :
    ∑ i ∈ range N, Real.exp (-(d i * t)) / (1 + Real.exp (-(d i * t))) ≤
      ∑ i ∈ range N, h i := by
  let a := fun i => Real.exp (-(d i * t))
  have hpos (i : ℕ) : 0 < a i := Real.exp_pos _
  have hlt (i : ℕ) (hi : i < N) : a i < 1 :=
    Real.exp_lt_one_iff.mpr (neg_lt_zero.mpr (mul_pos (hd i hi) ht))
  have H := cell_squares N a h (fun i _ => (hpos i).le) hr hc
  have nonneg : 0 ≤ ∑ i ∈ range N, (1 - a i) / (1 + a i) * (h i - h (i+1))^2 :=
    sum_nonneg fun i hi => mul_nonneg
      (div_nonneg (sub_nonneg.mpr (hlt i (mem_range.mp hi)).le) (by linarith [hpos i]))
      (sq_nonneg _)
  rw [sum_sub_distrib] at H
  change ∑ i ∈ range N, a i / (1 + a i) ≤ ∑ i ∈ range N, h i
  linarith

end AlternatingChain

#print axioms AlternatingChain.cell_squares
#print axioms AlternatingChain.exponential_gap_bound
