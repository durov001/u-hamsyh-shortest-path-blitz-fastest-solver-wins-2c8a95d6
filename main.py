import os
from heapq import heappop, heappush

INF = 1 << 62


def main():
    names = [n for n in os.listdir("/input") if n.endswith(".in")]
    names.sort()
    name = names[0]
    nums = list(map(int, open("/input/" + name, "rb").read().split()))
    p = 0
    n = nums[p]
    m = nums[p + 1]
    q = nums[p + 2]
    p += 3
    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = nums[p]
        v = nums[p + 1]
        w = nums[p + 2]
        p += 3
        adj[u].append((v, w))
    # Group queries by source; dedupe identical (s, t) pairs.
    by_src = {}
    for i in range(q):
        s = nums[p]
        t = nums[p + 1]
        p += 2
        by_src.setdefault(s, []).append((i, t))
    ans = [-1] * q
    dist = [INF] * n
    touched = []
    for s, qs in by_src.items():
        targets = set()
        for _, t in qs:
            if t != s:
                targets.add(t)
        if not targets:
            for i, _ in qs:
                ans[i] = 0
            continue
        dist[s] = 0
        touched.append(s)
        heap = [(0, s)]
        need = targets
        while heap:
            d, u = heappop(heap)
            if d != dist[u]:
                continue
            if u in need:
                need.discard(u)
                if not need:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    if dist[v] == INF:
                        touched.append(v)
                    dist[v] = nd
                    heappush(heap, (nd, v))
        for i, t in qs:
            d = dist[t]
            ans[i] = -1 if d == INF else d
        for v in touched:
            dist[v] = INF
        touched.clear()
    out = [str(a) for a in ans]
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name[:-3] + ".out", "w") as f:
        f.write("\n".join(out))
        f.write("\n")


main()
