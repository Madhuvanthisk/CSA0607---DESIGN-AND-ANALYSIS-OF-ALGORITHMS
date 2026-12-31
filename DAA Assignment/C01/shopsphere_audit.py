import math, random, sys, platform
from time import perf_counter

def m1_nested(P):
    comps, dup = 0, set()
    for i in range(len(P) - 1):
        for j in range(i + 1, len(P)):
            comps += 1
            if P[i][0] == P[j][0] and P[i][1] == P[j][1]:
                dup.add(j)
    return comps, dup

def m1_hash(P):
    seen, dup = set(), set()
    for j, key in enumerate(P):
        if key in seen: dup.add(j)
        else: seen.add(key)
    return dup

def m2(n):
    i, count = 1, 0
    while i < n:
        for j in range(i): count += 1
        i *= 2
    return count

def s1(a, key):
    c = 0
    for x in a:
        c += 1
        if x == key: break
    return c

def s2(a, key):
    lo, hi, c = 0, len(a) - 1, 0
    while lo <= hi:
        mid = (lo + hi) // 2
        c += 1
        if a[mid] == key: break
        if a[mid] < key: lo = mid + 1
        else: hi = mid - 1
    return c

def T(n, a, f):
    return 1 if n == 1 else a * T(n // 2, a, f) + f(n)

def show_m1():
    random.seed(1)
    print("M1: duplicate detector (about 10% duplicates)")
    print(f"{'n':>6} {'comparisons':>12} {'n(n-1)/2':>12} {'nested(s)':>10} {'hash(s)':>10} same")
    for n in (1000, 2000, 4000, 8000):
        P = [(f"item{random.randrange(n*5)}", f"s{random.randrange(1)}") for _ in range(n)]
        t = perf_counter(); c, d = m1_nested(P); t1 = perf_counter() - t
        t = perf_counter(); d2 = m1_hash(P); t2 = perf_counter() - t
        print(f"{n:>6} {c:>12} {n*(n-1)//2:>12} {t1:>10.3f} {t2:>10.5f} {d == d2}")

def show_m2():
    print("M2: rate limiter Audit() count")
    print(f"{'n':>8} {'audits':>9} {'2^ceil(lg n)-1':>15} {'n log2 n':>10}")
    for n in (16, 100, 1024, 1025, 100000, 1000000):
        print(f"{n:>8} {m2(n):>9} {2**math.ceil(math.log2(n))-1:>15} {n*math.log2(n):>10.0f}")

def show_search():
    n = 1_000_000
    a = list(range(0, 2 * n, 2))
    print("M3: comparisons for n = 1,000,000")
    print("S1 best   :", s1(a, a[0]))
    print("S1 worst  :", s1(a, a[-1]), "(last item) /", s1(a, -1), "(absent)")
    random.seed(7)
    tot = 0; trials = 4000
    for _ in range(trials):
        tot += (random.randrange(n) + 1) if random.random() < 0.5 else n
    print(f"S1 average, p = 0.5, {trials} random trials (sampled counts): {tot/trials:,.0f} (theory 750,000.25)")
    print("S2 best   :", s2(a, a[(n - 1) // 2]))
    c = [s2(a, x) for x in a]
    print("S2 worst successful :", max(c))
    print(f"S2 average successful: {sum(c)/n:.4f}")
    miss = [s2(a, x) for x in range(-1, 2 * n, 2)]
    print(f"S2 average unsuccessful: {sum(miss)/len(miss):.4f}, max {max(miss)}")

def show_rec():
    print("Recurrences evaluated directly, T(1) = 1")
    print(f"{'n':>6} {'M4 now':>9} {'2n^2-n':>9} {'M4 new':>8} {'n lg n+n':>9} {'M5':>8} {'formula':>8}")
    for k in (4, 6, 8, 10):
        n = 2 ** k
        print(f"{n:>6} {T(n,4,lambda m:m):>9} {2*n*n-n:>9} {T(n,2,lambda m:m):>8} {n*k+n:>9} "
              f"{T(n,2,lambda m:m*int(math.log2(m))):>8} {n+n*k*(k+1)//2:>8}")

if __name__ == "__main__":
    print("Python", platform.python_version(), "on", platform.system())
    {"m1": show_m1, "m2": show_m2, "search": show_search, "rec": show_rec}[sys.argv[1]]()
