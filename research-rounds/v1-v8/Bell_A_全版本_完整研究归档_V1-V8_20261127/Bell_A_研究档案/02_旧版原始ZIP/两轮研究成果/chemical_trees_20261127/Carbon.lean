import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Carbon

/-- Degree-difference score with excess weights u and v at differences 2 and 3. -/
def score (a b c d u v : ℝ) :=
  a*b + b*c + c*d + (1+u)*(a*c+b*d) + (1+v)*a*d

theorem diagonal (a b c d u v : ℝ) (h : a + 2*b + 3*c + 4*d = 2*(a+b+c+d)-2) :
    let n := a+b+c+d
    let s := a+d
    let z := a-d
    let M := n+4
    4*score a b c d u v = n^2-M^2 + 2*n*(1+u)*s -
      (2+2*u-v)*s^2 + (6-2*u)*M*z - (10-6*u+v)*z^2 := by
  dsimp [score]
  have ha : a = 2+c+2*d := by linarith
  rw [ha]
  ring

private theorem single (A X j : ℝ) (hx : |X| < A) (hj : 2 ≤ |j|) :
    0 < A*j^2-2*X*j := by
  have H := mul_pos (by linarith [abs_nonneg X] : 0 < |j|)
    (show 0 < A*|j|-2*|X| by nlinarith [mul_nonneg (show 0 ≤ A by linarith [abs_nonneg X]) (sub_nonneg.mpr hj)])
  have hb : X*j ≤ |X| * |j| := by rw [← abs_mul]; exact le_abs_self _
  nlinarith [show A * |j|^2 = A * j^2 by rw [sq_abs]]

private theorem step (A X j : ℝ) (hx : |X| < A) (hj : 1 ≤ |j|) :
    A-2*|X| ≤ A*j^2-2*X*j := by
  have hA : 0 ≤ A := by linarith [abs_nonneg X]
  have h := mul_nonneg (sub_nonneg.mpr hj)
    (show 0 ≤ A*(|j|+1)-2*|X| by nlinarith [mul_nonneg hA (sub_nonneg.mpr hj)])
  have hb : X*j ≤ |X| * |j| := by rw [← abs_mul]; exact le_abs_self _
  nlinarith [show A * |j|^2 = A * j^2 by rw [sq_abs]]

/-- Strict certificate for the same-parity integer lattice. -/
theorem parity_voronoi (A B X Y : ℝ) (hx : |X| < A) (hy : |Y| < B)
    (hd : 2*(|X|+|Y|) < A+B) (i j : ℤ) (hp : i%2=j%2) (hn : i ≠ 0 ∨ j ≠ 0) :
    0 < A*(i:ℝ)^2-2*X*i + (B*(j:ℝ)^2-2*Y*j) := by
  by_cases hi : i=0
  · subst i
    have hj : (2:ℤ) ≤ |j| := by rw [le_abs]; omega
    simpa using single B Y j hy (by exact_mod_cast hj)
  by_cases hj : j=0
  · subst j
    have hi' : (2:ℤ) ≤ |i| := by rw [le_abs]; omega
    simpa using single A X i hx (by exact_mod_cast hi')
  have hi' : (1:ℤ) ≤ |i| := by rw [le_abs]; omega
  have hj' : (1:ℤ) ≤ |j| := by rw [le_abs]; omega
  linarith [step A X i hx (by exact_mod_cast hi'), step B Y j hy (by exact_mod_cast hj')]
end Carbon
#print axioms Carbon.diagonal
#print axioms Carbon.parity_voronoi
