import Mathlib.Data.Rat.Defs
import Mathlib.Tactic.NormNum

namespace CarbonCells
abbrev Box := ℚ × ℚ
def fixed (x : ℚ) : Box := (x,x)
def plus (x y : Box) : Box := (x.1+y.1,x.2+y.2)
def times (c : ℚ) (x : Box) : Box := (min (c*x.1) (c*x.2),max (c*x.1) (c*x.2))
def prodPos (x y : Box) : Box := (x.1*y.1,x.2*y.2)
def magnitude (x : Box) : ℚ := max |x.1| |x.2|

/-- Positive exponential series and a geometric upper bound on its tail. -/
def inc (l h : ℚ) (t : Box) : Box :=
  (l+l*l*t.1/2, h+h*h*t.2/(2*(1-t.2*h/3)))

def slack (r k : ℚ) (t : Box) : ℚ :=
  let U := inc (6931/10000) (6932/10000) t
  let V := inc (10986/10000) (10987/10000) t
  let u := prodPos t U
  let v := prodPos t V
  let A := plus (fixed 2) (plus (times 2 u) (times (-1) v))
  let B := plus (fixed 10) (plus (times (-6) u) v)
  let X := plus (times (1/2) V) (times (r/2-k) A)
  let Y := plus (plus (fixed 12) (times (-4) u))
      (plus (plus (times (4/5) U) (times (-3/10) V)) (times (3*r/10-k) B))
  min (min (A.1-magnitude X) (B.1-magnitude Y)) (A.1+B.1-2*(magnitude X+magnitude Y))

def checks : List ℚ :=
  [(0,1,10),(1,1,21),(2,2,12),(3,2,3),(4,2,14),(5,3,5),(6,3,6),(7,3,7),
   (8,4,8),(9,4,9)].map (fun (r,k,m) => slack r k (0,1/m)) ++
  [slack 2 2 (fixed (1/2)), slack 4 2 (fixed (1/4)), slack 1 1 (fixed (1/11))]

set_option maxRecDepth 10000 in
set_option maxHeartbeats 6000000 in
theorem thirteen_boxes : checks.all (fun x => decide ((1:ℚ)/50 < x)) = true := by decide +kernel

end CarbonCells
#print axioms CarbonCells.thirteen_boxes
