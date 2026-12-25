from functions import Affine, Interval
from fractions import Fraction as F

def run_regressions():
    # A float rounds the intersection onto the excluded lower endpoint.
    start = 2**53
    narrow = Interval(start, start + 1, False, False)
    rising = Affine(2, -2 * start, narrow)
    flat = Affine(0, 1, narrow)
    half = F(2 * start + 1, 2)
    assert narrow.midpoint() == half
    assert rising.intersection(flat) == half
    for method, choose in ((rising.min_with, min), (rising.max_with, max)):
        envelope = method([flat], narrow)
        for offset in (F(1, 4), F(1, 2), F(3, 4)):
            x = start + offset
            assert [p.at(x) for p in envelope if p.domain.contains(x)] == [choose(2 * offset, 1)]

    f = Affine(1, 0, Interval(0, 4, True, True))
    g = Affine(-1, 4, Interval(1, 3, False, True))
    originals = [v.domain.deep_copy() for v in (f, g)]
    for method, choose in ((f.min_with, min), (f.max_with, max)):
        domain = Interval(F(1, 2), F(7, 2), False, True)
        pieces = method([g], domain)
        for x in [F(k, 4) for k in range(17)]:
            active = [p for p in pieces if p.domain.contains(x)]
            if not domain.contains(x):
                assert not active
            else:
                assert len(active) == 1
                values = [v.at(x) for v in (f, g) if v.domain.contains(x)]
                assert active[0].at(x) == choose(values)
        assert f.domain == originals[0] and g.domain == originals[1]
        assert all(p is not f and p is not g for p in pieces)
    only = f.min_with([], Interval(1, 2, False, False))
    assert len(only) == 1 and only[0].domain == Interval(1, 2, False, False)
    assert f.domain == originals[0]

run_regressions()
