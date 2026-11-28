import ChainJensen
import ChainMellin

open Set MeasureTheory
open scoped BigOperators

namespace AlternatingChain

noncomputable def radialPairExp (u v : ℕ → ℝ) (t : ℝ) :=
  ∑' k, (Real.exp (-(u k*t)) - Real.exp (-(v k*t)))
noncomputable def radialPairRiesz (p : ℝ) (u v : ℕ → ℝ) :=
  ∑' k, ((u k)^(-p) - (v k)^(-p))

def oddRadius (r : ℝ) (k : ℕ) : ℝ := (2*(k:ℝ)+1)*r
def evenRadius (r : ℝ) (k : ℕ) : ℝ := (2*(k:ℝ)+2)*r
noncomputable def pairedEta (p : ℝ) := radialPairRiesz p (oddRadius 1) (evenRadius 1)

private theorem regular_radii {r : ℝ} (hr : 0 < r) :
    (∀ k, 0 < oddRadius r k) ∧ (∀ k, oddRadius r k < evenRadius r k) ∧
      (∀ k, evenRadius r k ≤ oddRadius r (k+1)) := by
  refine ⟨fun k => ?_, fun k => ?_, fun k => ?_⟩
  · unfold oddRadius; positivity
  · unfold oddRadius evenRadius; apply mul_lt_mul_of_pos_right _ hr; linarith
  · unfold oddRadius evenRadius; push_cast; apply mul_le_mul_of_nonneg_right _ hr.le; linarith

theorem pairedEta_pos {p : ℝ} (hp : 0 < p) : 0 < pairedEta p := by
  have h := regular_radii (r := 1) zero_lt_one
  have hs := (paired_laplace_riesz _ _ h.1 h.2.1 h.2.2 hp).1
  have hpos k := sub_pos.mpr (Real.rpow_lt_rpow_of_neg (h.1 k) (h.2.1 k) (neg_lt_zero.mpr hp))
  exact hs.tsum_pos (fun k => (hpos k).le) 0 (hpos 0)

theorem regular_pair_riesz {p r : ℝ} (hr : 0 < r) :
    radialPairRiesz p (oddRadius r) (evenRadius r) = pairedEta p * r^(-p) := by
  unfold radialPairRiesz pairedEta
  unfold radialPairRiesz
  rw [← tsum_mul_right]
  apply tsum_congr
  intro k
  simp only [oddRadius, evenRadius, mul_one]
  rw [Real.mul_rpow (by positivity) hr.le, Real.mul_rpow (by positivity) hr.le, sub_mul]

private theorem regular_pair_exp {r t : ℝ} (hr : 0 < r) (ht : 0 < t) :
    radialPairExp (oddRadius r) (evenRadius r) t =
      Real.exp (-(r*t)) / (1+Real.exp (-(r*t))) := by
  let a := Real.exp (-(r*t))
  have ha : 0 < a := Real.exp_pos _
  have h1 : a < 1 := Real.exp_lt_one_iff.mpr (neg_lt_zero.mpr (mul_pos hr ht))
  have h2 : a^2 < 1 := by nlinarith [mul_pos ha (sub_pos.mpr h1)]
  have f (k j : ℕ) : Real.exp (-(((2*(k:ℝ)+j)*r)*t)) = a^(2*k+j) := by
    dsimp [a]
    rw [← Real.exp_nat_mul]
    congr 1
    push_cast
    ring
  have hf (k : ℕ) : Real.exp (-(oddRadius r k*t)) - Real.exp (-(evenRadius r k*t)) =
      (a-a^2)*(a^2)^k := by
    unfold oddRadius evenRadius
    have f₁ := f k 1
    have f₂ := f k 2
    norm_num only [Nat.cast_one, Nat.cast_ofNat] at f₁ f₂
    rw [f₁, f₂, pow_add, pow_add, pow_mul]
    ring
  change (∑' k, _) = a / (1+a)
  simp_rw [hf]
  rw [tsum_mul_left, tsum_geometric_of_lt_one (sq_nonneg _) h2]
  field_simp [ne_of_gt (sub_pos.mpr h2), show 1+a ≠ 0 by linarith]
  ring

/-- A cellwise bound for every exponential kernel implies a bound for every
Riesz exponent, including exponents with conditionally converging unpaired series. -/
theorem lift_physical_gap_bound (N : ℕ) (d : ℕ → ℝ) (u v : ℕ → ℕ → ℝ)
    (hd : ∀ i < N, 0 < d i) (hu : ∀ i < N, ∀ k, 0 < u i k)
    (huv : ∀ i < N, ∀ k, u i k < v i k)
    (hvu : ∀ i < N, ∀ k, v i k ≤ u i (k+1)) {p : ℝ} (hp : 0 < p)
    (hbound : ∀ t : ℝ, 0 < t →
      ∑ i ∈ Finset.range N, Real.exp (-(d i*t))/(1+Real.exp (-(d i*t))) ≤
      ∑ i ∈ Finset.range N, radialPairExp (u i) (v i) t) :
    pairedEta p * (∑ i ∈ Finset.range N, (d i)^(-p)) ≤
      ∑ i ∈ Finset.range N, radialPairRiesz p (u i) (v i) := by
  let w (t : ℝ) := t^(p-1)
  let X (i : ℕ) (t : ℝ) := w t * radialPairExp (u i) (v i) t
  let Y (i : ℕ) (t : ℝ) := w t * radialPairExp (oddRadius (d i)) (evenRadius (d i)) t
  have hX (i : ℕ) (hi : i ∈ Finset.range N) :
      IntegrableOn (X i) (Ioi 0) ∧
      (∫ t in Ioi 0, X i t) = radialPairRiesz p (u i) (v i) * Real.Gamma p :=
    (paired_laplace_riesz _ _ (hu i (Finset.mem_range.mp hi))
      (huv i (Finset.mem_range.mp hi)) (hvu i (Finset.mem_range.mp hi)) hp).2
  have hY (i : ℕ) (hi : i ∈ Finset.range N) :
      IntegrableOn (Y i) (Ioi 0) ∧
      (∫ t in Ioi 0, Y i t) = pairedEta p * (d i)^(-p) * Real.Gamma p := by
    have hr := hd i (Finset.mem_range.mp hi)
    have h := regular_radii hr
    have H := (paired_laplace_riesz _ _ h.1 h.2.1 h.2.2 hp).2
    exact ⟨H.1, H.2.trans (congrArg (· * Real.Gamma p) (regular_pair_riesz hr))⟩
  have hI : (∫ t in Ioi 0, ∑ i ∈ Finset.range N, Y i t) ≤
      (∫ t in Ioi 0, ∑ i ∈ Finset.range N, X i t) := by
    apply integral_mono_ae
      (integrable_finset_sum _ (fun i hi => (hY i hi).1))
      (integrable_finset_sum _ (fun i hi => (hX i hi).1))
    filter_upwards [ae_restrict_mem (μ := volume) measurableSet_Ioi] with t ht
    simp only [Y, X, ← Finset.mul_sum]
    apply mul_le_mul_of_nonneg_left _ (Real.rpow_nonneg (le_of_lt ht) _)
    calc ∑ i ∈ Finset.range N, radialPairExp (oddRadius (d i)) (evenRadius (d i)) t
        = ∑ i ∈ Finset.range N, Real.exp (-(d i*t))/(1+Real.exp (-(d i*t))) :=
          Finset.sum_congr rfl (fun i hi => regular_pair_exp (hd i (Finset.mem_range.mp hi)) ht)
      _ ≤ _ := hbound t ht
  rw [integral_finset_sum _ (fun i hi => (hY i hi).1),
      integral_finset_sum _ (fun i hi => (hX i hi).1)] at hI
  rw [Finset.sum_congr rfl (fun i hi => (hY i hi).2),
      Finset.sum_congr rfl (fun i hi => (hX i hi).2),
      ← Finset.sum_mul, ← Finset.sum_mul, ← Finset.mul_sum] at hI
  exact (mul_le_mul_right (Real.Gamma_pos_of_pos hp)).mp hI

/-- Equality at the equidistant reference energy forces uniform gaps. All energy
terms count one rightward ray per site, before multiplying by 2/N. -/
theorem uniform_reference_bound (N : ℕ) (hN : 0 < N) (d : ℕ → ℝ) (hd : ∀ i < N, 0 < d i)
    {p energy : ℝ} (hp : 0 < p)
    (hgap : pairedEta p * (∑ i ∈ Finset.range N, (d i)^(-p)) ≤ energy) :
    let mean := (∑ i ∈ Finset.range N, d i) / N
    pairedEta p * ((N : ℝ) * mean^(-p)) ≤ energy ∧
      (pairedEta p * ((N : ℝ) * mean^(-p)) = energy →
        ∀ i < N, d i = mean) := by
  dsimp only
  have hn' : (0 : ℝ) < N := Nat.cast_pos.mpr hN
  have H := gap_riesz_jensen hN (fun i : Fin N => d i.val) (fun i => hd i.val i.isLt) hp
  simp only [Fin.sum_univ_eq_sum_range] at H
  rw [show (∑ i : Fin N, d i.val ^ (-p)) = ∑ j ∈ Finset.range N, d j ^ (-p) from Fin.sum_univ_eq_sum_range (fun j => d j ^ (-p)) N] at H
  let m := (∑ i ∈ Finset.range N, d i) / N
  have hraw : (N : ℝ) * m^(-p) ≤ ∑ i ∈ Finset.range N, (d i)^(-p) := by
    rw [mul_comm]
    exact (le_div_iff₀ hn').mp H.1
  have hη := pairedEta_pos hp
  refine ⟨(mul_le_mul_of_nonneg_left hraw hη.le).trans hgap, ?_⟩
  intro he i hi
  have heq : ∑ j ∈ Finset.range N, (d j)^(-p) = N * m^(-p) :=
    le_antisymm ((mul_le_mul_left hη).mp (hgap.trans_eq he.symm)) hraw
  have hm : m^(-p) = (∑ j ∈ Finset.range N, (d j)^(-p)) / N := by
    apply (eq_div_iff hn'.ne').mpr
    rw [heq, mul_comm]
  exact H.2.mp hm ⟨i, hi⟩

end AlternatingChain

#print axioms AlternatingChain.lift_physical_gap_bound
#print axioms AlternatingChain.uniform_reference_bound
