import os
import sys


def independent(mask, adj):
    # An optimum can take every isolate and swap a leaf for its neighbour.
    fixed = 0
    scan = mask
    while scan:
        v = scan & -scan
        scan ^= v
        neighbors = adj[v] & mask
        # A degree-two vertex whose neighbours are adjacent is also safe:
        # at most one member of this triangle can be selected.
        first = neighbors & -neighbors
        rest = neighbors ^ first
        if not rest or (not (rest & (rest - 1)) and adj[first] & rest):
            fixed += 1
            mask ^= v | neighbors
            scan = mask
    if not mask:
        return fixed

    # Disconnected components contribute independently.
    component = frontier = mask & -mask
    while frontier:
        v = frontier & -frontier
        new = adj[v] & mask & ~component
        component |= new
        frontier = (frontier ^ v) | new
    if component != mask:
        return fixed + independent(component, adj) + independent(mask ^ component, adj)

    # Seed the lower bound with a maximal independent set.
    best = 0
    available = mask
    while available:
        v = available & -available
        available &= ~(v | adj[v])
        best += 1

    def search(pool, size):
        nonlocal best
        if size > best:
            best = size
        # Partition into cliques. Each can contribute at most one vertex.
        remaining = pool
        order = []
        bounds = []
        colors = 0
        while remaining:
            # Even singleton cliques cannot lift this bound high enough.
            if size + colors + remaining.bit_count() <= best:
                return
            colors += 1
            candidates = remaining
            while candidates:
                v = candidates & -candidates
                remaining ^= v
                candidates &= adj[v]
                if size + colors > best:
                    order.append(v)
                    bounds.append(colors)

        while order:
            if size + bounds.pop() <= best:
                return
            v = order.pop()
            pool ^= v
            search(pool & ~adj[v], size + 1)

    search(mask, 0)
    return fixed + best


def solve(data):
    tokens = iter(map(int, data.split()))
    results = []
    for _ in range(next(tokens)):
        n, m = next(tokens), next(tokens)
        bits = [1 << i for i in range(n)]
        adj = dict.fromkeys(bits, 0)
        for _ in range(m):
            u, v = bits[next(tokens)], bits[next(tokens)]
            adj[u] |= v
            adj[v] |= u
        results.append(str(n - independent((1 << n) - 1, adj)))
    return results


if __name__ == '__main__':
    source, dest = sys.argv[1:] or ('/input/' + os.listdir('/input')[0], '/output')
    name = os.path.basename(source)[:-3] + '.out'
    with open(source, 'rb') as f:
        lines = solve(f.read())
    with open(os.path.join(dest, name), 'w') as f:
        f.write('\n'.join(lines) + '\n')
