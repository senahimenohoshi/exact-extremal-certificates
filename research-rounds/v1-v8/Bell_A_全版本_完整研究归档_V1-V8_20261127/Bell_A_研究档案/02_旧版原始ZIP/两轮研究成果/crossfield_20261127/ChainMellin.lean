import Mathlib.Analysis.SpecialFunctions.Gamma.Basic
import Mathlib.MeasureTheory.Integral.DominatedConvergence
import Mathlib.Topology.Algebra.InfiniteSum.Real

open Set MeasureTheory
open scoped BigOperators

namespace AlternatingChain

/-- Telescoping bounds for nonnegative differences of two interlaced sequences. -/
private theorem summable_interlaced (u v : ℕ → ℝ) (hu : ∀ k, 0 ≤ u k)
    (huv : ∀ k, v k ≤ u k) (hvu : ∀ k, u (k+1) ≤ v k) :
    Summable (fun k => u k - v k) := by
  apply summable_of_sum_range_le (c := u 0) (fun k => sub_nonneg.mpr (huv k))
  intro n
  suffices h : ∑ k ∈ Finset.range n, (u k - v k) ≤ u 0 - u n by linarith [hu n]
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ]
    linarith [hvu n]

private noncomputable def mellinKernel (p r t : ℝ) := t ^ (p-1) * Real.exp (-(r*t))

private theorem kernel_integral {p r : ℝ} (hp : 0 < p) (hr : 0 < r) :
    ∫ t in Ioi 0, mellinKernel p r t = r ^ (-p) * Real.Gamma p := by
  simpa only [mellinKernel, one_div, Real.inv_rpow hr.le, Real.rpow_neg hr.le] using
    Real.integral_rpow_mul_exp_neg_mul_Ioi hp hr

private theorem kernel_integrable {p r : ℝ} (hp : 0 < p) (hr : 0 < r) :
    IntegrableOn (mellinKernel p r) (Ioi 0) := by
  apply Integrable.of_integral_ne_zero
  rw [kernel_integral hp hr]
  exact (mul_pos (Real.rpow_pos_of_pos hr _) (Real.Gamma_pos_of_pos hp)).ne'

/-- Paired exponential terms may be integrated even when unpaired Riesz terms
are not summable. Positivity and interlacing suffice, with no rate assumption. -/
theorem paired_laplace_riesz (u v : ℕ → ℝ) (hu : ∀ k, 0 < u k)
    (huv : ∀ k, u k < v k) (hvu : ∀ k, v k ≤ u (k+1)) {p : ℝ} (hp : 0 < p) :
    Summable (fun k => (u k)^(-p) - (v k)^(-p)) ∧
    IntegrableOn (fun t : ℝ => t ^ (p-1) *
      ∑' k, (Real.exp (-(u k*t)) - Real.exp (-(v k*t)))) (Ioi 0) ∧
    (∫ t : ℝ in Ioi 0, t ^ (p-1) *
      ∑' k, (Real.exp (-(u k*t)) - Real.exp (-(v k*t)))) =
        (∑' k, ((u k)^(-p) - (v k)^(-p))) * Real.Gamma p := by
  have hv k := (hu k).trans (huv k)
  have hd k := Real.rpow_lt_rpow_of_neg (hu k) (huv k) (neg_lt_zero.mpr hp)
  have hs := summable_interlaced (fun k => (u k)^(-p)) (fun k => (v k)^(-p))
    (fun k => (Real.rpow_pos_of_pos (hu k) _).le) (fun k => (hd k).le)
    (fun k => Real.rpow_le_rpow_of_nonpos (hv k) (hvu k) (neg_nonpos.mpr hp.le))
  let F (k : ℕ) (t : ℝ) := mellinKernel p (u k) t - mellinKernel p (v k) t
  have hI k : IntegrableOn (F k) (Ioi 0) :=
    (kernel_integrable hp (hu k)).sub (kernel_integrable hp (hv k))
  have hFI k : (∫ t in Ioi 0, F k t) = ((u k)^(-p) - (v k)^(-p)) * Real.Gamma p := by
    rw [sub_mul, ← kernel_integral hp (hu k), ← kernel_integral hp (hv k),
      ← integral_sub (kernel_integrable hp (hu k)) (kernel_integrable hp (hv k))]
  have hFn k t (ht : t ∈ Ioi (0 : ℝ)) : 0 ≤ F k t := by
    change 0 ≤ t ^ (p - 1) * Real.exp (-(u k * t)) - t ^ (p - 1) * Real.exp (-(v k * t))
    rw [← mul_sub]
    exact mul_nonneg (Real.rpow_nonneg (le_of_lt ht) _) (sub_nonneg.mpr
      (Real.exp_le_exp.mpr (neg_le_neg (mul_le_mul_of_nonneg_right (huv k).le (le_of_lt ht)))))
  have hnorm k : (∫ t in Ioi 0, ‖F k t‖) = ∫ t in Ioi 0, F k t :=
    setIntegral_congr_fun measurableSet_Ioi (fun t ht => Real.norm_of_nonneg (hFn k t ht))
  have hnormsum : Summable (fun k => ∫ t in Ioi 0, ‖F k t‖) := by
    simpa only [hnorm, hFI] using hs.mul_right (Real.Gamma p)
  have hTonelli := integral_tsum_of_summable_integral_norm hI hnormsum
  have hpull t : (∑' k, F k t) = t ^ (p-1) *
      ∑' k, (Real.exp (-(u k*t)) - Real.exp (-(v k*t))) := by
    simp only [F, mellinKernel, ← mul_sub, tsum_mul_left]
  have hfinal : (∫ t : ℝ in Ioi 0, t ^ (p-1) *
      ∑' k, (Real.exp (-(u k*t)) - Real.exp (-(v k*t)))) =
        (∑' k, ((u k)^(-p) - (v k)^(-p))) * Real.Gamma p := by
    simpa only [hpull, hFI, tsum_mul_right] using hTonelli.symm
  have hpos : 0 < ∑' k, ((u k)^(-p) - (v k)^(-p)) :=
    hs.tsum_pos (fun k => sub_nonneg.mpr (hd k).le) 0 (sub_pos.mpr (hd 0))
  refine ⟨hs, Integrable.of_integral_ne_zero ?_, hfinal⟩
  rw [hfinal]
  exact (mul_pos hpos (Real.Gamma_pos_of_pos hp)).ne'

end AlternatingChain

#print axioms AlternatingChain.paired_laplace_riesz
