# Shortest-path blitz: Dijkstra grouped by source, early stop.
import os
import sys
from heapq import heappush, heappop

INF = 1 << 62


def main():
    inp = os.listdir('/input')
    src = os.path.join('/input', inp[0])
    with open(src, 'rb') as f:
        data = f.read()
    it = iter(map(int, data.split()))
    try:
        n = next(it)
    except StopIteration:
        return
    m = next(it)
    q = next(it)
    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = next(it); v = next(it); w = next(it)
        adj[u].append((v, w))
    queries = []
    by_src = {}
    for i in range(q):
        s = next(it); t = next(it)
        queries.append((s, t))
        if s in by_src:
            by_src[s].append(i)
        else:
            by_src[s] = [i]
    ans = [-1] * q
    for s, idxs in by_src.items():
        # targets still needed for this source
        need = {}
        for i in idxs:
            t = queries[i][1]
            if t == s:
                ans[i] = 0
            elif t in need:
                need[t].append(i)
            else:
                need[t] = [i]
        if not need:
            continue
        dist = [INF] * n
        dist[s] = 0
        heap = [(0, s)]
        push = heappush
        pop = heappop
        remaining = len(need)
        while heap and remaining:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            if u in need:
                for i in need.pop(u):
                    ans[i] = d
                remaining -= 1
                if not remaining:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))
    os.makedirs('/output', exist_ok=True)
    out_id = os.path.splitext(inp[0])[0]
    with open(os.path.join('/output', out_id + '.out'), 'w') as f:
        f.write('\n'.join(map(str, ans)))
        f.write('\n')


if __name__ == '__main__':
    main()
