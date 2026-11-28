import Mathlib.Analysis.Convex.Deriv
import Mathlib.Analysis.Convex.Jensen
import Mathlib.Analysis.SpecialFunctions.Pow.Deriv
import Mathlib.Analysis.SpecialFunctions.Gamma.Basic

open Finset Set MeasureTheory
open scoped BigOperators

namespace AlternatingChain

/-- The Riesz kernel is strictly convex on positive gaps for every positive exponent. -/
theorem strictConvexOn_gap_riesz {p : ℝ} (hp : 0 < p) :
    StrictConvexOn ℝ (Ioi 0) (fun x : ℝ => x ^ (-p)) := by
  apply StrictMonoOn.strictConvexOn_of_deriv (convex_Ioi 0)
  · intro x hx
    exact (Real.continuousAt_rpow_const x (-p) (Or.inl (ne_of_gt hx))).continuousWithinAt
  · rw [isOpen_Ioi.interior_eq]
    intro x hx y hy hxy
    rw [Real.deriv_rpow_const (Or.inl (ne_of_gt hx)),
        Real.deriv_rpow_const (Or.inl (ne_of_gt hy))]
    exact mul_lt_mul_of_neg_left
      (Real.rpow_lt_rpow_of_neg hx hxy (sub_neg.mpr ((neg_lt_zero.mpr hp).trans zero_lt_one)))
      (neg_lt_zero.mpr hp)

/-- Mean Riesz energy of individual spacings, with its exact equality condition. -/
theorem gap_riesz_jensen {n : ℕ} (hn : 0 < n) (d : Fin n → ℝ)
    (hd : ∀ i, 0 < d i) {p : ℝ} (hp : 0 < p) :
    ((∑ i, d i) / n) ^ (-p) ≤ (∑ i, (d i) ^ (-p)) / n ∧
    (((∑ i, d i) / n) ^ (-p) = (∑ i, (d i) ^ (-p)) / n ↔
        ∀ i, d i = (∑ j, d j) / n) := by
  let w : Fin n → ℝ := fun _ => (n : ℝ)⁻¹
  have hn' : (0 : ℝ) < n := Nat.cast_pos.mpr hn
  have hw (i : Fin n) (_hi : i ∈ (univ : Finset (Fin n))) : 0 < w i := inv_pos.mpr hn'
  have hw1 : ∑ i : Fin n, w i = 1 := by simp [w, hn'.ne']
  have hmem (i : Fin n) (_hi : i ∈ (univ : Finset (Fin n))) : d i ∈ Set.Ioi 0 := hd i
  have hf := strictConvexOn_gap_riesz hp
  constructor
  · simpa only [w, smul_eq_mul, ← Finset.mul_sum, div_eq_inv_mul] using
      hf.convexOn.map_sum_le (fun i hi => (hw i hi).le) hw1 hmem
  · simpa only [w, smul_eq_mul, ← Finset.mul_sum, div_eq_inv_mul, Finset.mem_univ, true_implies] using
      hf.map_sum_eq_iff hw hw1 hmem

/-- Positive-distance Laplace representation, normalized by the Gamma factor. -/
theorem laplace_riesz {p r : ℝ} (hp : 0 < p) (hr : 0 < r) :
    (∫ t : ℝ in Ioi 0, t ^ (p - 1) * Real.exp (-(r * t))) / Real.Gamma p = r ^ (-p) := by
  rw [Real.integral_rpow_mul_exp_neg_mul_Ioi hp hr, mul_div_cancel_right₀ _ (Real.Gamma_pos_of_pos hp).ne',
    one_div, Real.inv_rpow hr.le, Real.rpow_neg hr.le]

end AlternatingChain

#print axioms AlternatingChain.gap_riesz_jensen
#print axioms AlternatingChain.laplace_riesz
