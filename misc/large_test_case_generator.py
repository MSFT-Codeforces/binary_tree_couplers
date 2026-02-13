
import sys
import random

def is_power_of_two(x: int) -> bool:
    return x > 0 and (x & (x - 1)) == 0

def next_power_of_two_strictly_greater(x: int) -> int:
    # smallest power of two > x
    p = 1 << (x.bit_length())
    if p == x:
        p <<= 1
    return p

def write_case(n, values, edge_iter):
    out = sys.stdout
    out.write(str(n) + "\n")
    out.write(" ".join(map(str, values[1:])) + "\n")
    buf = []
    BUFSZ = 20000
    for u, v in edge_iter:
        buf.append(f"{u} {v}\n")
        if len(buf) >= BUFSZ:
            out.write("".join(buf))
            buf.clear()
    if buf:
        out.write("".join(buf))

def edges_path(n):
    for i in range(1, n):
        yield i, i + 1

def edges_star(n, center=1):
    for i in range(2, n + 1):
        yield center, i

def edges_balanced_parent(n):
    # parent of i is i//2
    for i in range(2, n + 1):
        yield i // 2, i

def edges_broom(n, handle_len):
    # path 1..handle_len, remaining nodes attach to handle_len
    for i in range(1, handle_len):
        yield i, i + 1
    for i in range(handle_len + 1, n + 1):
        yield handle_len, i

def edges_comb(backbone_len, n):
    # path 1..backbone_len, and for each i in 1..backbone_len attach leaf backbone_len+i
    for i in range(1, backbone_len):
        yield i, i + 1
    for i in range(1, backbone_len + 1):
        yield i, backbone_len + i

def random_tree_parents(n, rng):
    parent = [0] * (n + 1)
    parent[1] = 0
    for i in range(2, n + 1):
        parent[i] = rng.randint(1, i - 1)
    return parent

def edges_from_parents(parent):
    for i in range(2, len(parent)):
        yield parent[i], i

def depths_from_parents(parent):
    n = len(parent) - 1
    depth = [0] * (n + 1)
    depth[1] = 0
    # parent[i] < i for this generator, so this is safe in one pass
    for i in range(2, n + 1):
        depth[i] = depth[parent[i]] + 1
    return depth

def main():
    out = sys.stdout
    rng = random.Random(1)

    out.write("Test Cases:\n")

    # Case 1: Max-depth path, all edges valid (all ones).
    n1 = 200000
    values1 = [0] + [1] * n1
    out.write("Input 1:\n")
    write_case(n1, values1, edges_path(n1))
    out.write("\n\n")

    # Case 2: Max-depth path, selective validity pattern (repeating 1,1,2) -> mix of valid/invalid edges.
    n2 = 200000
    pat = [1, 1, 2]
    values2 = [0] + [pat[(i - 1) % 3] for i in range(1, n2 + 1)]
    out.write("Input 2:\n")
    write_case(n2, values2, edges_path(n2))
    out.write("\n\n")

    # Case 3: Star, all edges valid (center=1, leaves=1) -> M=1, W huge.
    n3 = 200000
    values3 = [0] + [1] * n3
    out.write("Input 3:\n")
    write_case(n3, values3, edges_star(n3, center=1))
    out.write("\n\n")

    # Case 4: Star, mixed validity (center=1, leaves alternate 1/2) -> about half edges valid.
    n4 = 200000
    values4 = [0] + [1] * n4
    for i in range(2, n4 + 1):
        values4[i] = 1 if (i % 2 == 0) else 2  # 1+1=2 valid, 1+2=3 invalid
    out.write("Input 4:\n")
    write_case(n4, values4, edges_star(n4, center=1))
    out.write("\n\n")

    # Case 5: Balanced parent tree, all edges valid (all ones), many combinatorial choices.
    n5 = 200000
    values5 = [0] + [1] * n5
    out.write("Input 5:\n")
    write_case(n5, values5, edges_balanced_parent(n5))
    out.write("\n\n")

    # Case 6: Random tree, all edges valid via depth parity (1 and 3 -> sum 4).
    n6 = 200000
    parent6 = random_tree_parents(n6, rng)
    depth6 = depths_from_parents(parent6)
    values6 = [0] * (n6 + 1)
    for i in range(1, n6 + 1):
        values6[i] = 1 if (depth6[i] % 2 == 0) else 3  # every parent-child edge => opposite parity => sum 4
    out.write("Input 6:\n")
    write_case(n6, values6, edges_from_parents(parent6))
    out.write("\n\n")

    # Case 7: Random tree, no edges valid (all 3 => sums 6).
    n7 = 200000
    parent7 = random_tree_parents(n7, rng)
    values7 = [0] + [3] * n7
    out.write("Input 7:\n")
    write_case(n7, values7, edges_from_parents(parent7))
    out.write("\n\n")

    # Case 8: Broom (deep + high degree), large values near 1e9 with sums exactly 2^30.
    n8 = 200000
    handle_len = 150000
    P = 1 << 30  # 1,073,741,824 (max attainable power-of-two sum under constraints)
    a = 1_000_000_000
    b = P - a     # 73,741,824
    values8 = [0] * (n8 + 1)
    # depths: along handle depth=i-1; leaves attached to handle_len have depth=handle_len
    for i in range(1, handle_len + 1):
        values8[i] = a if ((i - 1) % 2 == 0) else b
    for i in range(handle_len + 1, n8 + 1):
        values8[i] = a if (handle_len % 2 == 0) else b
    out.write("Input 8:\n")
    write_case(n8, values8, edges_broom(n8, handle_len))
    out.write("\n\n")

    # Case 9: Comb/caterpillar: backbone + one leaf per backbone node, all edges valid (all ones).
    backbone = 100000
    n9 = 200000
    values9 = [0] + [1] * n9
    out.write("Input 9:\n")
    write_case(n9, values9, edges_comb(backbone, n9))
    out.write("\n\n")

    # Case 10: Random tree with mixed edge validity, constructed per-parent.
    # For ~half edges, enforce valid by choosing child so parent+child is a power of two.
    # For others, enforce invalid by adjusting away from powers of two.
    n10 = 200000
    parent10 = random_tree_parents(n10, rng)
    values10 = [0] * (n10 + 1)
    values10[1] = rng.randint(1, 1_000_000_000)
    for i in range(2, n10 + 1):
        p = parent10[i]
        pv = values10[p]
        make_valid = (rng.getrandbits(1) == 1)
        if make_valid:
            Pn = next_power_of_two_strictly_greater(pv)
            cv = Pn - pv  # ensures pv+cv is a power of two
            # This should always fit within [1, 1e9] for pv in [1,1e9],
            # but keep a safety fallback anyway.
            if not (1 <= cv <= 1_000_000_000):
                cv = max(1, min(1_000_000_000, cv))
                if is_power_of_two(cv + pv):
                    cv = cv + 1 if cv < 1_000_000_000 else cv - 1
            values10[i] = cv
        else:
            cv = rng.randint(1, 1_000_000_000)
            if is_power_of_two(cv + pv):
                cv = cv + 1 if cv < 1_000_000_000 else cv - 1
                if is_power_of_two(cv + pv):
                    for _ in range(5):
                        cv = rng.randint(1, 1_000_000_000)
                        if not is_power_of_two(cv + pv):
                            break
                    else:
                        cv = 1 if pv != 1 else 2
                        if is_power_of_two(cv + pv):
                            cv = 3
            values10[i] = cv
    out.write("Input 10:\n")
    write_case(n10, values10, edges_from_parents(parent10))
    out.write("\n")

if __name__ == "__main__":
    main()
