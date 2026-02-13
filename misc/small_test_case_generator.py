
def make_case(n, c, edges):
    lines = [str(n), " ".join(map(str, c))]
    lines += [f"{u} {v}" for (u, v) in edges]
    return "\n".join(lines)

cases = []

# 1) n=1 boundary: empty tree -> M=0, W=1
cases.append(make_case(
    1,
    [1],
    []
))

# 2) n=2 boundary: single valid edge (1+1=2)
cases.append(make_case(
    2,
    [1, 1],
    [(1, 2)]
))

# 3) n=2 boundary: single invalid edge (1+2=3)
cases.append(make_case(
    2,
    [1, 2],
    [(1, 2)]
))

# 4) Path n=4, all edges valid (all 1s). Unique maximum matching size.
cases.append(make_case(
    4,
    [1, 1, 1, 1],
    [(1, 2), (2, 3), (3, 4)]
))

# 5) Path n=5, all edges valid (all 1s). Multiple maximum matchings -> counting stress.
cases.append(make_case(
    5,
    [1, 1, 1, 1, 1],
    [(1, 2), (2, 3), (3, 4), (4, 5)]
))

# 6) Star n=6, all incident edges valid -> M=1, W=degree
# center=1, leaves chosen so (1+leaf) is power of two: 2,4,8,16,32
cases.append(make_case(
    6,
    [1, 1, 3, 7, 15, 31],
    [(1, 2), (1, 3), (1, 4), (1, 5), (1, 6)]
))

# 7) Star n=6, mixed validity (only some leaves form power-of-two sums with center)
cases.append(make_case(
    6,
    [5, 3, 1, 11, 2, 27],  # center=5; valid with 3(8),11(16),27(32)
    [(1, 2), (1, 3), (1, 4), (1, 5), (1, 6)]
))

# 8) Star n=5, all edges invalid -> M=0, W=1
cases.append(make_case(
    5,
    [10, 10, 10, 10, 10],
    [(1, 2), (1, 3), (1, 4), (1, 5)]
))

# 9) Balanced tree n=7, all edges valid (all 1s) -> many optimal solutions
cases.append(make_case(
    7,
    [1, 1, 1, 1, 1, 1, 1],
    [(1, 2), (1, 3), (2, 4), (2, 5), (3, 6), (3, 7)]
))

# 10) Balanced tree n=7, selectively valid edges to test transitions/ties
cases.append(make_case(
    7,
    [1, 3, 5, 1, 2, 3, 1],  # edges valid: 1-2(4), 2-4(4), 3-6(8)
    [(1, 2), (1, 3), (2, 4), (2, 5), (3, 6), (3, 7)]
))

# 11) "Broom": path + branching at middle, all edges valid (all 1s)
cases.append(make_case(
    8,
    [1, 1, 1, 1, 1, 1, 1, 1],
    [(1, 2), (2, 3), (3, 4), (4, 5), (3, 6), (3, 7), (3, 8)]
))

# 12) Duplicate-heavy values with a few valid edges, far from "all valid"/"all invalid"
# Only (1-2) and (4-5) valid; others invalid due to 1+2=3.
cases.append(make_case(
    7,
    [1, 1, 2, 1, 1, 1, 1],
    [(1, 2), (2, 3), (3, 4), (4, 5), (3, 6), (3, 7)]
))

# 13) Large values near boundary: sum exactly 2^30 (1073741824), valid
cases.append(make_case(
    2,
    [1000000000, 73741824],  # sum = 1,073,741,824 = 2^30
    [(1, 2)]
))

# 14) Boundary off-by-one: sum = 2^30 - 1, invalid
cases.append(make_case(
    2,
    [1000000000, 73741823],  # sum = 1,073,741,823
    [(1, 2)]
))

# 15) Tie-heavy small tree: two length-2 arms from root, all edges valid (all 1s)
cases.append(make_case(
    5,
    [1, 1, 1, 1, 1],
    [(1, 2), (1, 3), (2, 4), (3, 5)]
))

print("Test Cases:")
for i, tc in enumerate(cases, 1):
    print(f"Input {i}:")
    print(tc)
    if i != len(cases):
        print()
