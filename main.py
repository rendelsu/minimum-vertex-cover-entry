import os


def greedy_is(adj, mask):
    cnt = 0
    m = mask
    while m:
        pick = -1
        pickd = 99
        mm = m
        while mm:
            b = mm & -mm
            v = b.bit_length() - 1
            mm ^= b
            d = (adj[v] & m).bit_count()
            if d < pickd:
                pickd = d
                pick = v
        cnt += 1
        m &= ~(adj[pick] | (1 << pick))
    return cnt


def mis_branch(adj, mask):
    """Exact maximum independent set size: branch on a vertex of most
    neighbours (in the set, or out), take every vertex with at most one
    neighbour left, prune by a greedy clique cover of what remains."""
    best = greedy_is(adj, mask)

    def search(m, cur):
        nonlocal best
        while True:
            if not m:
                if cur > best:
                    best = cur
                return
            if cur + m.bit_count() <= best:
                return
            pick = -1
            pickd = -1
            leaf = -1
            mm = m
            while mm:
                b = mm & -mm
                v = b.bit_length() - 1
                mm ^= b
                d = (adj[v] & m).bit_count()
                if d <= 1:
                    leaf = v
                    break
                if d > pickd:
                    pickd = d
                    pick = v
            if leaf >= 0:
                cur += 1
                m &= ~(adj[leaf] | (1 << leaf))
                continue
            break
        # Greedy clique cover bound: an independent set takes at most one
        # vertex from each clique, so the cover size bounds what is left.
        # Stop counting as soon as the bound can no longer prune.
        limit = best - cur
        cnt = 0
        cm = m
        while cm:
            cnt += 1
            if cnt > limit:
                break
            v = (cm & -cm).bit_length() - 1
            cand = adj[v] & cm
            cm &= ~(1 << v)
            while cand:
                b = cand & -cand
                w = b.bit_length() - 1
                cm &= ~b
                cand &= adj[w]
        if cnt <= limit:
            return
        bit = 1 << pick
        search(m & ~(adj[pick] | bit), cur + 1)
        search(m & ~bit, cur)

    search(mask, 0)
    return best


def mis_tomita(adj, mask):
    """Exact maximum independent set size as a maximum clique of the
    complement graph, Tomita-style branch and bound: greedy colouring of
    the complement (colour classes are cliques of the original graph)
    bounds every branch.  Candidate sets are bitmasks."""
    cadj = [0] * 40
    m = mask
    while m:
        b = m & -m
        v = b.bit_length() - 1
        m ^= b
        cadj[v] = mask & ~adj[v] & ~b
    best = 0

    def expand(p, cur):
        nonlocal best
        ordered = []
        colors = []
        oa = ordered.append
        ca = colors.append
        uncolored = p
        color = 0
        while uncolored:
            color += 1
            avail = uncolored
            while avail:
                b = avail & -avail
                v = b.bit_length() - 1
                oa(v)
                ca(color)
                uncolored &= ~b
                avail &= ~b
                avail &= adj[v]
        pmask = p
        for i in range(len(ordered) - 1, -1, -1):
            if cur + colors[i] <= best:
                return
            v = ordered[i]
            pmask &= ~(1 << v)
            newp = pmask & cadj[v]
            if newp:
                expand(newp, cur + 1)
            elif cur + 1 > best:
                best = cur + 1

    expand(mask, 0)
    return best


def bipartite_mvc(adj, mask, n):
    """Minimum vertex cover size if the component is bipartite (Koenig:
    it equals a maximum matching), else None."""
    color = [-1] * n
    m = mask
    while m:
        b = m & -m
        s = b.bit_length() - 1
        m ^= b
        if color[s] >= 0:
            continue
        color[s] = 0
        frontier = b
        seen = b
        lvl = 0
        while frontier:
            f = frontier
            while f:
                bb = f & -f
                v = bb.bit_length() - 1
                f ^= bb
                if adj[v] & frontier:
                    return None
            nxt = 0
            f = frontier
            while f:
                bb = f & -f
                v = bb.bit_length() - 1
                f ^= bb
                nxt |= adj[v]
            nxt &= mask & ~seen
            lvl ^= 1
            seen |= nxt
            f = nxt
            while f:
                bb = f & -f
                v = bb.bit_length() - 1
                f ^= bb
                color[v] = lvl
            frontier = nxt
    # Maximum matching: greedy first, then augmenting paths (Kuhn) for
    # the left vertices the greedy pass left unmatched.
    match_to = [-1] * n
    matched_left = [False] * n
    matching = 0
    m = mask
    while m:
        b = m & -m
        v = b.bit_length() - 1
        m ^= b
        if color[v] != 0:
            continue
        nb = adj[v] & mask
        while nb:
            bb = nb & -nb
            w = bb.bit_length() - 1
            nb ^= bb
            if match_to[w] < 0:
                match_to[w] = v
                matched_left[v] = True
                matching += 1
                break

    def augment(u, vis):
        nb = adj[u] & mask
        while nb:
            b = nb & -nb
            w = b.bit_length() - 1
            nb ^= b
            if vis[w]:
                continue
            vis[w] = True
            if match_to[w] < 0 or augment(match_to[w], vis):
                match_to[w] = u
                return True
        return False

    m = mask
    while m:
        b = m & -m
        v = b.bit_length() - 1
        m ^= b
        if color[v] == 0 and not matched_left[v]:
            if augment(v, [False] * n):
                matching += 1
    return matching


def solve_one(n, adj):
    total = 0
    seen = 0
    for s in range(n):
        if seen >> s & 1:
            continue
        comp = 0
        frontier = 1 << s
        while frontier:
            comp |= frontier
            seen |= frontier
            nxt = 0
            f = frontier
            while f:
                b = f & -f
                v = b.bit_length() - 1
                f ^= b
                nxt |= adj[v]
            frontier = nxt & ~seen
        size = comp.bit_count()
        if size == 1:
            continue
        r = bipartite_mvc(adj, comp, n)
        if r is not None:
            total += r
            continue
        dsum = 0
        m = comp
        while m:
            b = m & -m
            v = b.bit_length() - 1
            m ^= b
            dsum += (adj[v] & comp).bit_count()
        if dsum >= 7 * size:
            total += size - mis_tomita(adj, comp)
        else:
            total += size - mis_branch(adj, comp)
    return total


def main():
    name = None
    for entry in os.scandir("/input"):
        if entry.name.endswith(".in"):
            name = entry.name
            break
    with open("/input/" + name, "rb") as fh:
        data = fh.read()
    it = iter(map(int, data.split()))
    t = next(it)
    out = []
    for _ in range(t):
        n = next(it)
        m = next(it)
        adj = [0] * n
        for _ in range(m):
            u = next(it)
            v = next(it)
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        out.append(str(solve_one(n, adj)))
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name[:-3] + ".out", "w") as fh:
        fh.write("\n".join(out) + "\n")


main()
