import os

BITS = tuple(1 << i for i in range(40))


def solve_component(comp: int, adj: list[int], closed_inv: list[int]) -> int:
    bits = BITS
    best = 0
    g = comp
    while g:
        m = g
        min_d = 41
        min_u = 0
        while m:
            lsb = m & -m
            m ^= lsb
            u = lsb.bit_length() - 1
            d = (adj[u] & g).bit_count()
            if d < min_d:
                min_d = d
                min_u = u
                if d <= 1:
                    break
        best += 1
        g &= closed_inv[min_u]

    def search(alive: int, chosen: int) -> None:
        nonlocal best
        while alive:
            if chosen + alive.bit_count() <= best:
                return
            m = alive
            max_d = -1
            max_v = 0
            reduced = False
            while m:
                lsb = m & -m
                m ^= lsb
                u = lsb.bit_length() - 1
                d = (adj[u] & alive).bit_count()
                if d <= 1:
                    chosen += 1
                    if d:
                        alive &= closed_inv[u]
                        m &= alive
                        reduced = True
                    else:
                        alive ^= lsb
                elif d > max_d:
                    max_d = d
                    max_v = u
            if not reduced:
                break

        if not alive:
            if chosen > best:
                best = chosen
            return

        if max_d == 2:
            rem = alive
            while rem:
                start = rem & -rem
                rem ^= start
                cur = adj[start.bit_length() - 1] & rem
                cur &= -cur
                length = 1
                while cur:
                    rem ^= cur
                    length += 1
                    cur = adj[cur.bit_length() - 1] & rem
                chosen += length >> 1
            if chosen > best:
                best = chosen
            return

        inc_alive = alive & closed_inv[max_v]
        search(inc_alive, chosen + 1)
        exc_alive = alive ^ bits[max_v]
        search(exc_alive, chosen)

    search(comp, 0)
    return comp.bit_count() - best


def solve_graph(n: int, adj: list[int]) -> int:
    bits = BITS
    rem = 0
    for u in range(n):
        if adj[u]:
            rem |= bits[u]
    if not rem:
        return 0
    closed_inv = [~(bits[u] | adj[u]) for u in range(n)]
    total = 0
    while rem:
        comp = 0
        frontier = rem & -rem
        while frontier:
            comp |= frontier
            nxt = 0
            f = frontier
            while f:
                lsb = f & -f
                f ^= lsb
                nxt |= adj[lsb.bit_length() - 1]
            frontier = nxt & ~comp
        rem &= ~comp
        if comp.bit_count() == 2:
            total += 1
        else:
            total += solve_component(comp, adj, closed_inv)
    return total


def main() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    in_name = next(
        name for name in sorted(os.listdir(in_dir)) if name.endswith(".in")
    )
    in_path = os.path.join(in_dir, in_name)
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, in_name[:-3] + ".out")

    with open(in_path, "rb") as f:
        nums = list(map(int, f.read().split()))

    bits = BITS
    t = nums[0]
    idx = 1
    out = []
    for _ in range(t):
        n = nums[idx]
        m = nums[idx + 1]
        idx += 2
        if m == 0:
            out.append("0")
            continue
        adj = [0] * n
        end = idx + (m << 1)
        for i in range(idx, end, 2):
            u = nums[i]
            v = nums[i + 1]
            if u != v:
                adj[u] |= bits[v]
                adj[v] |= bits[u]
        idx = end
        out.append(str(solve_graph(n, adj)))

    with open(out_path, "w", encoding="ascii") as f:
        f.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
