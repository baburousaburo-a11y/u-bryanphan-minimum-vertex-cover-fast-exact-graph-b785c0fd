import os, sys
sys.setrecursionlimit(10000)

def alpha(adj, verts):
    """Exact maximum independent set size on the induced subgraph `verts`."""
    # greedy lower bounds: min-degree greedy, a few tie-break orders
    best = 0
    order = []
    x = verts
    while x:
        b = x & -x
        order.append(b.bit_length() - 1)
        x ^= b
    for rev in (False,):
        m = verts
        g = 0
        seq = order[::-1] if rev else order
        while m:
            bv = -1
            bd = 99
            for v in seq:
                if (m >> v) & 1:
                    d = (adj[v] & m).bit_count()
                    if d < bd:
                        bd = d
                        bv = v
                        if d == 0:
                            break
            g += 1
            m &= ~(adj[bv] | (1 << bv))
        if g > best:
            best = g

    def color_sort(mask):
        # Greedy partition into cliques of G (= colouring of the complement).
        # Returns (verts, colors) with colors ascending; colors[i] bounds how
        # many of verts[:i+1] an independent set can still take.
        vs = []
        cs = []
        uncolored = mask
        color = 0
        while uncolored:
            color += 1
            cand = uncolored
            while cand:
                b = cand & -cand
                bv = b.bit_length() - 1
                vs.append(bv)
                cs.append(color)
                uncolored ^= b
                cand &= adj[bv]
        return vs, cs

    def expand(r, vs, cs):
        nonlocal best
        for i in range(len(vs) - 1, -1, -1):
            if r + cs[i] <= best:
                return
            v = vs[i]
            av = adj[v]
            mask = 0
            for u in vs[:i]:
                if not (av >> u) & 1:
                    mask |= 1 << u
            if mask:
                nvs, ncs = color_sort(mask)
                expand(r + 1, nvs, ncs)
            elif r + 1 > best:
                best = r + 1

    vs, cs = color_sort(verts)
    expand(0, vs, cs)
    return best

def bipartite_cover(adj, comp):
    """Minimum vertex cover size if the component is bipartite, else None.
    By Koenig's theorem it equals the maximum matching size."""
    color = {}
    x = comp
    while x:
        b = x & -x
        s = b.bit_length() - 1
        x ^= b
        if s in color:
            continue
        color[s] = 0
        stack = [s]
        while stack:
            v = stack.pop()
            nb = adj[v] & comp
            while nb:
                bb = nb & -nb
                u = bb.bit_length() - 1
                nb ^= bb
                if u in color:
                    if color[u] == color[v]:
                        return None
                else:
                    color[u] = color[v] ^ 1
                    stack.append(u)
    # maximum matching: augmenting paths from each left vertex
    match_r = {}
    def augment(v, seen):
        nb = adj[v] & comp
        while nb:
            bb = nb & -nb
            u = bb.bit_length() - 1
            nb ^= bb
            if u in seen:
                continue
            seen.add(u)
            if u not in match_r or augment(match_r[u], seen):
                match_r[u] = v
                return True
        return False
    size = 0
    for v, c in color.items():
        if c == 0 and augment(v, set()):
            size += 1
    return size

def solve_one(n, adj):
    rest = (1 << n) - 1
    cover = 0
    while rest:
        b = rest & -rest
        comp = b
        frontier = b
        while frontier:
            nxt = 0
            x = frontier
            while x:
                bb = x & -x
                v = bb.bit_length() - 1
                x ^= bb
                nxt |= adj[v]
            frontier = nxt & rest & ~comp
            comp |= frontier
        rest &= ~comp
        if not comp & (comp - 1):
            continue  # isolated vertex: never in a minimum cover
        bc = bipartite_cover(adj, comp)
        if bc is not None:
            cover += bc
        else:
            cover += comp.bit_count() - alpha(adj, comp)
    return cover

def run(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ''
    t = nums[0]
    i = 1
    out = []
    for _ in range(t):
        n = nums[i]
        m = nums[i + 1]
        i += 2
        adj = [0] * n
        for _ in range(m):
            u = nums[i]
            v = nums[i + 1]
            i += 2
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        out.append(str(solve_one(n, adj)))
    return '\n'.join(out) + ('\n' if out else '')

def main():
    idir = os.getenv('MAKEFUN_INPUT_DIR', '/input')
    odir = os.getenv('MAKEFUN_OUTPUT_DIR', '/output')
    name = None
    try:
        files = [f for f in os.listdir(idir) if f.endswith('.in')]
        if files:
            name = sorted(files)[0]
    except OSError:
        pass
    if name is not None:
        with open(os.path.join(idir, name), 'rb') as fh:
            data = fh.read()
        ans = run(data)
        os.makedirs(odir, exist_ok=True)
        with open(os.path.join(odir, name[:-2] + 'out'), 'w') as fh:
            fh.write(ans)
    else:
        sys.stdout.write(run(sys.stdin.buffer.read()))

if __name__ == '__main__':
    main()
