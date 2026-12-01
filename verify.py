"""Verify B_3 sets in {0,1}^n (componentwise integer addition), OEIS A396704.
Standard library only. Two independent checks:
  1) all multiset sums a+b+c (a<=b<=c) as integer tuples are pairwise distinct;
  2) base-4 encoding: each vector v -> sum of 4^i over its 1-bits; sums of three never carry,
     so distinct digit-vectors <=> distinct integers; sorted list has no repeats.
File format: one integer per line, the vector as an n-bit number (bit i = coordinate i)."""
import sys, itertools
def check1(S, n):
    vecs = [tuple((v >> i) & 1 for i in range(n)) for v in S]
    seen = set()
    for a, b, c in itertools.combinations_with_replacement(vecs, 3):
        t = tuple(x + y + z for x, y, z in zip(a, b, c))
        if t in seen: return False
        seen.add(t)
    return True
def check2(S, n):
    enc = [sum(4 ** i for i in range(n) if v >> i & 1) for v in S]
    sums = sorted(enc[i] + enc[j] + enc[l] for i in range(len(enc)) for j in range(i, len(enc)) for l in range(j, len(enc)))
    return all(sums[i] != sums[i + 1] for i in range(len(sums) - 1))
def main(path, n):
    S = [int(l) for l in open(path) if l.strip()]
    assert len(set(S)) == len(S), 'duplicate elements'
    assert all(0 <= v < 2 ** n for v in S), 'element out of range'
    ok1, ok2 = check1(S, n), check2(S, n)
    print(f'{path}: n={n} size={len(S)} check1={ok1} check2={ok2}')
    return ok1 and ok2
if __name__ == '__main__':
    import glob, re
    files = sys.argv[1:] or sorted(glob.glob('b3_n*_size*.txt') + glob.glob('found_n*_*.txt'))
    ok = True
    for f in files:
        n = int(re.search(r'n(\d+)_', f).group(1))
        ok &= main(f, n)
    print('ALL OK' if ok else 'FAILURE')
