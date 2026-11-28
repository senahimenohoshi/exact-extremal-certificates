"""Check the integer witnesses and modular gaps in the E7 and FR10 proofs."""
from itertools import combinations


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def root_response(roots, direction):
    terms = [(1 if dot(direction, root) >= 0 else -1, root) for root in roots]
    return tuple(sum(sign * root[i] for sign, root in terms) for i in range(len(direction)))


def certificate_e7():
    roots = []
    for i, j in combinations(range(8), 2):
        roots.append(tuple(2 * (int(k == j) - int(k == i)) for k in range(8)))
    for three in combinations(range(7), 3):
        positive = {*three, 7}
        roots.append(tuple(1 if k in positive else -1 for k in range(8)))
    p = (-19, -15, -11, -7, -3, 1, 5, 49)
    q = (-39, 9, 21, 13, -15, -3, 25, -11)
    # Every reflecting hyperplane permutes the 126 signed roots.
    both = set(roots) | {tuple(-a for a in r) for r in roots}
    assert len(both) == 126
    for normal in roots:
        for x in both:
            inner = dot(x, normal)
            assert inner % 4 == 0
            reflected = tuple(a - (inner // 4)*b for a, b in zip(x, normal, strict=True))
            assert reflected in both
    assert len(roots) == 63
    assert tuple(map(sum, zip(*roots))) == p
    assert root_response(roots, p) == p and root_response(roots, q) == q
    assert dot(p, p) == dot(q, q) == 3192
    assert all(dot(p, r) % 8 == dot(q, r) % 8 == 0 for r in roots)
    witness = sum(max(abs(dot(p, r)), abs(dot(q, r))) for r in roots)
    assert witness == 8 * 563
    gaps = []
    for c in (0, 2):
        residuals = tuple((5*c - 7*k + 10) % 20 - 10 for k in p)
        gaps.append(dot(residuals, residuals))
    assert gaps == [248, 248]
    assert 8 * (198*399 - 140*564) == 336 < 2 * min(gaps)
    print(f"E7: 63 signed responses, eight times the attained score = {witness}; "
          f"modular gaps = {gaps}, total at score 564 = 336.")


def certificate_fr10():
    roots = []
    for i, j in combinations(range(10), 2):
        roots.append(tuple(int(k == j) + int(k == i) for k in range(10)))
        roots.append(tuple(int(k == j) - int(k == i) for k in range(10)))
    p = tuple(range(10))
    q = (9, 2, 8, -1, 7, -5, 6, 0, -3, -4)
    assert len(roots) == 90
    assert root_response(roots, p) == tuple(2*x for x in p)
    assert root_response(roots, q) == tuple(2*x for x in q)
    witness = sum(max(abs(dot(p, r)), abs(dot(q, r))) for r in roots)
    assert witness == 805
    residuals = tuple((7*k + 2) % 5 - 2 for k in p)
    gap = 2 * dot(residuals, residuals)
    assert gap == 40
    assert 198 * 570 - 140 * 806 == 20 < 2 * gap
    print(f"FR10: 90 signed responses, attained score = {witness}; "
          f"modular gap = {gap}, total at score 806 = 20.")


if __name__ == "__main__":
    certificate_e7()
    certificate_fr10()
