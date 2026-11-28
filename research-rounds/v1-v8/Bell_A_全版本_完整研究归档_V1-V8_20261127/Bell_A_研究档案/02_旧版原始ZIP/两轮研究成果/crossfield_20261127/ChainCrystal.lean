import ChainBound
import ChainForward

open Finset
namespace AlternatingChain

noncomputable def raySum (N : ℕ) (d : ℕ → ℝ) (p : ℝ) :=
  ∑ i ∈ range N, radialPairRiesz p
    (fun k => forwardDistance d i (2*k+1)) (fun k => forwardDistance d i (2*k+2))

private theorem periodic_floor (N : ℕ) (hN : 0 < N) (d : ℕ → ℝ)
    (hd : ∀ i, 0 < d i) (hp : ∀ i, d (i+N) = d i) :
    ∃ c > 0, ∀ i, c ≤ d i := by
  have fin (n : ℕ) : ∃ c > 0, ∀ j < n, c ≤ d j := by
    induction n with
    | zero => exact ⟨1, zero_lt_one, by omega⟩
    | succ n ih =>
      obtain ⟨c,hc,H⟩ := ih
      refine ⟨min c (d n), lt_min hc (hd n), ?_⟩
      intro j hj
      by_cases h : j = n
      · simp [h]
      · exact (min_le_left _ _).trans (H j (by omega))
  obtain ⟨c,hc,H⟩ := fin N
  refine ⟨c,hc,?_⟩
  intro i
  induction i using Nat.strong_induction_on with
  | h i ih =>
    by_cases hi : i < N
    · exact H i hi
    · rw [← show d (i-N) = d i by simpa [Nat.sub_add_cancel (by omega : N ≤ i)] using (hp (i-N)).symm]
      exact ih (i-N) (by omega)

theorem riesz_block_bound (N : ℕ) (hN : 0 < N) (d : ℕ → ℝ) (hd : ∀ i, 0 < d i)
    (hper : ∀ i, d (i+N) = d i) {p : ℝ} (hp : 0 < p) :
    pairedEta p * (∑ i ∈ range N, (d i)^(-p)) ≤ raySum N d p := by
  obtain ⟨c,hc,hf⟩ := periodic_floor N hN d hd hper
  have hinc (i : ℕ) : StrictMono (forwardDistance d i) := by
    apply strictMono_nat_of_lt_succ
    intro k
    rw [forwardDistance_succ]
    linarith [hd (i+k)]
  apply lift_physical_gap_bound N d _ _ (fun i _ => hd i)
  · intro i _ k
    simpa [forwardDistance] using hinc i (show 0 < 2*k+1 by omega)
  · exact fun i _ k => hinc i (by omega)
  · exact fun i _ k => (hinc i (by omega)).le
  · exact hp
  · exact fun t ht => physical_exponential_bound N d hper hc hf ht

theorem riesz_crystallization (N : ℕ) (hN : 0 < N) (d : ℕ → ℝ) (hd : ∀ i, 0 < d i)
    (hper : ∀ i, d (i+N) = d i) {p : ℝ} (hp : 0 < p) :
    let mean := (∑ i ∈ range N, d i) / N
    pairedEta p * ((N : ℝ) * mean^(-p)) ≤ raySum N d p ∧
      (pairedEta p * ((N : ℝ) * mean^(-p)) = raySum N d p →
        ∀ i < N, d i = mean) :=
  uniform_reference_bound N hN d (fun i _ => hd i) hp (riesz_block_bound N hN d hd hper hp)

theorem uniform_ray_value (N : ℕ) {r : ℝ} (hr : 0 < r) (p : ℝ) :
    raySum N (fun _ => r) p = pairedEta p * ((N : ℝ) * r ^ (-p)) := by
  have D (i k : ℕ) : forwardDistance (fun _ => r) i k = (k:ℝ)*r := by
    induction k with
    | zero => simp [forwardDistance]
    | succ k ih => rw [forwardDistance_succ, ih, Nat.cast_succ]; ring
  have site (i : ℕ) : radialPairRiesz p (fun k => forwardDistance (fun _ => r) i (2*k+1))
        (fun k => forwardDistance (fun _ => r) i (2*k+2)) = pairedEta p * r^(-p) := by
    simpa [D, oddRadius, evenRadius] using (regular_pair_riesz (p := p) hr)
  simp [raySum, site]
  ring

end AlternatingChain
#print axioms AlternatingChain.riesz_crystallization
#print axioms AlternatingChain.uniform_ray_value
