import sys
sys.setrecursionlimit(10000)


def solve_one(U, raw):
    full = (1 << U) - 1
    union = 0
    uniq = set()
    for s in raw:
        if s:
            union |= s
            uniq.add(s)
    if union != full:
        return -1
    # Keep only maximal sets: a subset of another set is never better
    # than the superset at the same cost of one.
    sets = []
    for s in sorted(uniq, key=int.bit_count, reverse=True):
        for k in sets:
            if s | k == k:
                break
        else:
            sets.append(s)

    elem_sets = [[] for _ in range(U)]
    conflict = [0] * U
    for s in sets:
        m = s
        while m:
            lsb = m & -m
            e = lsb.bit_length() - 1
            elem_sets[e].append(s)
            conflict[e] |= s
            m ^= lsb
    max_size = max(s.bit_count() for s in sets)

    def greedy(first=0):
        rem = full
        cnt = 0
        if first:
            rem &= ~first
            cnt = 1
        while rem:
            best_s = 0
            best_c = -1
            for s in sets:
                c = (s & rem).bit_count()
                if c > best_c:
                    best_c = c
                    best_s = s
            rem &= ~best_s
            cnt += 1
        return cnt

    best = greedy()
    # A few forced-first greedy runs often shave the upper bound by one,
    # which prunes the whole search tree hard.
    for s in sets[:8]:
        g = greedy(s)
        if g < best:
            best = g

    # Root packing bound: elements no single set covers two of.
    r = full
    lb = 0
    while r:
        lsb = r & -r
        lb += 1
        r &= ~conflict[lsb.bit_length() - 1]
    ceil_lb = (U + max_size - 1) // max_size
    if ceil_lb > lb:
        lb = ceil_lb
    if best <= lb:
        return best

    seen = {}

    def dfs(rem, depth):
        nonlocal best
        if not rem:
            if depth < best:
                best = depth
            return
        if depth + 1 >= best:
            return
        prev = seen.get(rem)
        if prev is not None and prev <= depth:
            return
        seen[rem] = depth
        # Packing lower bound on the uncovered remainder.
        r = rem
        need = 0
        while r:
            lsb = r & -r
            need += 1
            if depth + need >= best:
                return
            r &= ~conflict[lsb.bit_length() - 1]
        # Branch on the uncovered element covered by the fewest sets.
        branch_e = -1
        branch_n = 1 << 30
        m = rem
        while m:
            lsb = m & -m
            e = lsb.bit_length() - 1
            n = len(elem_sets[e])
            if n < branch_n:
                branch_n = n
                branch_e = e
                if n == 1:
                    break
            m ^= lsb
        # Candidate sets, largest new coverage first, dropping any whose
        # new coverage is a subset of another candidate's.
        cands = []
        for s in elem_sets[branch_e]:
            new = s & rem
            cands.append((new.bit_count(), new, s))
        cands.sort(reverse=True)
        kept = []
        for _, new, s in cands:
            for knew in kept:
                if new | knew == knew:
                    break
            else:
                kept.append(new)
                dfs(rem & ~s, depth + 1)
                if depth + 1 >= best:
                    return

    dfs(full, 0)
    return best


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    t = next(it)
    out = []
    # /input -> /output harness style is not used here; the brief is
    # plain stdin -> stdout, one integer per test case.
    pos = 1
    n = len(data)
    for _ in range(t):
        if pos >= n:
            break
        U = data[pos]
        M = data[pos + 1]
        pos += 2
        sets = []
        for _ in range(M):
            k = data[pos]
            pos += 1
            s = 0
            for j in range(k):
                s |= 1 << data[pos + j]
            pos += k
            sets.append(s)
        out.append(str(solve_one(U, sets)))
    sys.stdout.write("\n".join(out) + ("\n" if out else ""))


if __name__ == "__main__":
    main()
