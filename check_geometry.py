"""Supplementary arithmetic checks for PC-90729, using integer coordinates."""
from fractions import Fraction


def fold(length, width):
    """Distance to a strip starting at 0. Use twice the coordinates."""
    center = width - 1
    for x in range(length):
        diff = abs(2*x - center)
        horizontal = (min(diff, 2*length - diff) - center % 2) // 2
        dist = max(0, horizontal - center // 2)
        direct = min(min(abs(x-y), length-abs(x-y)) for y in range(width))
        assert dist == direct
    return length


def layouts(length):
    h, r = divmod(length, 8)
    k = length // 32
    odd = [h+1, h, h, h+r]
    assert 4*h + sum(odd) == length+1
    assert 2*k <= h and k+1 >= length//40
    even = [[g - (i == j) for i, g in enumerate(odd)] for j in range(4)]
    for gaps in even:
        assert 4*h + sum(gaps) == length
        assert min(gaps) >= h-1 >= length//40 and 7*max(gaps) <= length
    for i in range(4):
        for incident in ([i], [(i-1) % 4, i]):
            assert any(all(ref[j] == odd[j] for j in incident) for ref in even[1:])


def chart(length):
    r = length // 512
    b = 5*r
    overlap = length//4 - (length+7)//8
    block = (length+18)//18
    assert 10*overlap > length and 40*b < length
    assert 16*block <= length and 10*(block+2*b) < length
    assert 2*(length//4)+2*b < length
    assert length+1-2*((length+7)//8)+2*b < length


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for this check.")
    total = sum(fold(n, m) for n in range(2, 49) for m in range(1, n))
    for n in range(512, 10001, 2):
        chart(n)
        if n >= 1024:
            layouts(n)
    assert 32*(3+16*1000)*4 < 3*10**6
    alpha = Fraction(10**6, 10**6+1)
    beta = 1-Fraction(2, 10**6)
    assert (1-Fraction(1, 10**5))/alpha < beta < alpha
    print(total, "folded distances checked. Layouts and constants passed.")
