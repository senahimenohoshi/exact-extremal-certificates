import ChainSquares
import Mathlib.Analysis.SpecificLimits.Normed
import Mathlib.Topology.Algebra.InfiniteSum.Real

namespace AlternatingChain
open Finset

/-- Distance from site i to its kth neighbor to the right. -/
def forwardDistance (d : ℕ → ℝ) (i : ℕ) : ℕ → ℝ
  | 0 => 0
  | k+1 => d i + forwardDistance d (i+1) k
termination_by k => k

theorem forwardDistance_succ (d : ℕ → ℝ) (i k : ℕ) :
    forwardDistance d i (k+1) = forwardDistance d i k + d (i+k) := by
  induction k generalizing i with
  | zero => simp [forwardDistance]
  | succ k ih =>
    rw [forwardDistance, ih (i+1)]
    conv_rhs => rw [forwardDistance]
    rw [show i+1+k = i+(k+1) by omega]
    ring

private theorem distance_floor (d : ℕ → ℝ) {c : ℝ} (hc : ∀ i, c ≤ d i) (i k : ℕ) :
    (k : ℝ) * c ≤ forwardDistance d i k := by
  induction k with
  | zero => simp [forwardDistance]
  | succ k ih =>
    rw [forwardDistance_succ, Nat.cast_succ, add_mul, one_mul]
    exact add_le_add ih (hc _)

theorem distance_period (N : ℕ) (d : ℕ → ℝ) (h : ∀ i, d (i+N) = d i) (i k : ℕ) :
    forwardDistance d (i+N) k = forwardDistance d i k := by
  induction k with
  | zero => simp [forwardDistance]
  | succ k ih =>
    rw [forwardDistance_succ, forwardDistance_succ, ih, show i+N+k = (i+k)+N by omega, h]

private noncomputable def attenuation (d : ℕ → ℝ) (t : ℝ) (i k : ℕ) :=
  Real.exp (-(forwardDistance d i k * t))

private theorem attenuation_next (d : ℕ → ℝ) (t : ℝ) (i k : ℕ) :
    attenuation d t i (k+1) = Real.exp (-(d i*t)) * attenuation d t (i+1) k := by
  simp only [attenuation, forwardDistance, add_mul, neg_add_rev, Real.exp_add]
  ring

private theorem attenuation_summable (d : ℕ → ℝ) {c t : ℝ} (hc : 0 < c)
    (hf : ∀ i, c ≤ d i) (ht : 0 < t) (i : ℕ) :
    Summable (attenuation d t i) := by
  apply Summable.of_nonneg_of_le (fun k => (Real.exp_pos _).le) _
      (Real.summable_exp_nat_mul_iff.mpr (neg_lt_zero.mpr (mul_pos hc ht)))
  intro k
  apply Real.exp_le_exp.mpr
  have H := mul_le_mul_of_nonneg_right (distance_floor d hf i k) ht.le
  linarith only [H]

noncomputable def pairedExp (d : ℕ → ℝ) (i : ℕ) (t : ℝ) :=
  ∑' k : ℕ, (Real.exp (-(forwardDistance d i (2*k+1)*t)) -
    Real.exp (-(forwardDistance d i (2*k+2)*t)))

theorem pairedExp_recurrence (d : ℕ → ℝ) {c t : ℝ} (hc : 0 < c) (hf : ∀ i, c ≤ d i)
    (ht : 0 < t) (i : ℕ) :
    pairedExp d i t = Real.exp (-(d i*t)) * (1 - pairedExp d (i+1) t) := by
  let g := attenuation d t (i+1)
  let a := Real.exp (-(d i*t))
  have hg : Summable g := attenuation_summable d hc hf ht (i+1)
  have hs (j : ℕ) : Summable (fun k : ℕ => g (2*k+j)) :=
    hg.comp_injective (fun k l h => by change 2*k+j=2*l+j at h; omega)
  have he : Summable (fun k : ℕ => g (2*k)) := by simpa using hs 0
  have htail := he.tsum_eq_zero_add
  have ht0 : g 0 = 1 := by simp [g, attenuation, forwardDistance]
  have HE : (∑' k : ℕ, g (2*k)) = 1 + ∑' k : ℕ, g (2*k+2) := by
    simpa only [Nat.mul_zero, ht0, Nat.mul_add, Nat.mul_one] using htail
  have H (k : ℕ) : attenuation d t i (2*k+1) - attenuation d t i (2*k+2) =
      a * (g (2*k) - g (2*k+1)) := by
    rw [attenuation_next, show 2*k+2 = (2*k+1)+1 by omega, attenuation_next, mul_sub]
  change (∑' k : ℕ, (attenuation d t i (2*k+1) - attenuation d t i (2*k+2))) =
    a * (1 - ∑' k : ℕ, (g (2*k+1) - g (2*k+2)))
  simp_rw [H]
  rw [tsum_mul_left, he.tsum_sub (hs 1), (hs 1).tsum_sub (hs 2), HE]
  ring

theorem physical_exponential_bound (N : ℕ) (d : ℕ → ℝ)
    (hperiod : ∀ i, d (i+N) = d i) {c t : ℝ} (hc : 0 < c) (hf : ∀ i, c ≤ d i)
    (ht : 0 < t) :
    ∑ i ∈ range N, Real.exp (-(d i*t)) / (1 + Real.exp (-(d i*t))) ≤
      ∑ i ∈ range N, pairedExp d i t := by
  apply exponential_gap_bound N d (fun i => pairedExp d i t) ht (fun i _ => hc.trans_le (hf i))
  · have h k := distance_period N d hperiod 0 k
    simp only [Nat.zero_add] at h
    simp only [pairedExp, h]
  · exact fun i _ => pairedExp_recurrence d hc hf ht i

end AlternatingChain

#print axioms AlternatingChain.physical_exponential_bound
