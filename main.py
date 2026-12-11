import os
import sys
from bisect import bisect_right
from itertools import accumulate

LIMIT = 2000000


def dp_capacity(items, W):
    dp = [0] * (W + 1)
    for w, v in items:
        limit = W + 1 - w
        ndp = dp[:w]
        ndp += [a if a >= b else b
                for a, b in zip(dp[w:], (x + v for x in dp[:limit]))]
        dp = ndp
    return dp[W]


def dp_value(items, W, V):
    INF = 1 << 62
    dp = [INF] * (V + 1)
    dp[0] = 0
    for w, v in items:
        limit = V + 1 - v
        ndp = dp[:v]
        ndp += [a if a <= b else b
                for a, b in zip(dp[v:], (x + w for x in dp[:limit]))]
        dp = ndp
    suf = list(accumulate(dp[::-1], min))[::-1]
    return bisect_right(suf, W) - 1


def subsets(part, W):
    res = [(0, 0)]
    for w, v in part:
        res += [(a + w, b + v) for a, b in res if a + w <= W]
    return res


def meet_middle(items, W):
    left = subsets(items[:len(items) // 2], W)
    right = subsets(items[len(items) // 2:], W)
    right.sort()
    rw = []
    rv = []
    best = -1
    for w, v in right:
        if v > best:
            rw.append(w)
            rv.append(v)
            best = v
    ans = 0
    for w, v in left:
        i = bisect_right(rw, W - w) - 1
        if i >= 0:
            tot = v + rv[i]
            if tot > ans:
                ans = tot
    return ans


def pareto(items, W):
    pairs = [(0, 0)]
    for w, v in items:
        add = [(a + w, b + v) for a, b in pairs if a + w <= W]
        merged = sorted(pairs + add)
        out = []
        best = -1
        for a, b in merged:
            if b > best:
                out.append((a, b))
                best = b
        pairs = out
    return pairs[-1][1]


def solve_case(items, W):
    n = len(items)
    if n == 0 or W == 0:
        return 0
    total_w = 0
    total_v = 0
    for w, v in items:
        total_w += w
        total_v += v
    if total_w <= W:
        return total_v
    nw = n * W
    nv = n * total_v
    if nw <= LIMIT and nw <= nv:
        return dp_capacity(items, W)
    if nv <= LIMIT:
        return dp_value(items, W, total_v)
    if n <= 30:
        return meet_middle(items, W)
    return pareto(items, W)


def main():
    if len(sys.argv) >= 3:
        in_path, out_path = sys.argv[1], sys.argv[2]
    else:
        names = sorted(n for n in os.listdir('/input') if n.endswith('.in'))
        in_path = '/input/' + names[0]
        out_path = '/output/' + names[0].rsplit('.', 1)[0] + '.out'
        os.makedirs('/output', exist_ok=True)
    with open(in_path, 'rb') as f:
        nums = list(map(int, f.read().split()))
    pos = 0
    t = nums[pos]
    pos += 1
    out = []
    for _ in range(t):
        n = nums[pos]
        W = nums[pos + 1]
        pos += 2
        items = []
        for _ in range(n):
            w = nums[pos]
            v = nums[pos + 1]
            pos += 2
            if w <= W and v > 0:
                items.append((w, v))
        out.append(str(solve_case(items, W)))
    with open(out_path, 'w') as f:
        f.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    main()
