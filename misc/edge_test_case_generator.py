
import sys
import random

def write_case_edges_list(idx, n, c, edges):
    out = sys.stdout
    out.write(f"Input {idx}:\n")
    out.write(f"{n}\n")
    out.write(" ".join(map(str, c)) + "\n")
    for u, v in edges:
        out.write(f"{u} {v}\n")
    out.write("\n")

def write_case_path(idx, n, c):
    out = sys.stdout
    out.write(f"Input {idx}:\n")
    out.write(f"{n}\n")
    out.write(" ".join(map(str, c)) + "\n")
    for i in range(1, n):
        out.write(f"{i} {i+1}\n")
    out.write("\n")

def write_case_star(idx, n, c, center=1):
    out = sys.stdout
    out.write(f"Input {idx}:\n")
    out.write(f"{n}\n")
    out.write(" ".join(map(str, c)) + "\n")
    for v in range(1, n + 1):
        if v != center:
            out.write(f"{center} {v}\n")
    out.write("\n")

def main():
    sys.stdout.write("Test Cases:\n")

    # 1) n=1 minimal (M=0, W=1)
    write_case_edges_list(
        1,
        1,
        [42],
        []
    )

    # 2) n=2, single edge valid (1+1=2)
    write_case_edges_list(
        2,
        2,
        [1, 1],
        [(1, 2)]
    )

    # 3) n=2, single edge invalid (1+2=3)
    write_case_edges_list(
        3,
        2,
        [1, 2],
        [(1, 2)]
    )

    # 4) path n=3, all edges valid (all ones)
    write_case_edges_list(
        4,
        3,
        [1, 1, 1],
        [(1, 2), (2, 3)]
    )

    # 5) path n=4, all edges valid (unique perfect matching)
    write_case_path(
        5,
        4,
        [1, 1, 1, 1]
    )

    # 6) path n=5, all edges valid (multiple max matchings)
    write_case_path(
        6,
        5,
        [1, 1, 1, 1, 1]
    )

    # 7) star with mixed validity (high degree + filtering)
    # center=1 has value 1
    # leaves: 1 (valid), 2 (invalid), 3 (valid), 7 (valid), 9 (invalid)
    write_case_edges_list(
        7,
        6,
        [1, 1, 2, 3, 7, 9],
        [(1, 2), (1, 3), (1, 4), (1, 5), (1, 6)]
    )

    # 8) no edges valid (all equal 5 => sum 10 not power of two), star shape
    write_case_star(
        8,
        7,
        [5, 5, 5, 5, 5, 5, 5],
        center=1
    )

    # 9) balanced binary tree n=7, all edges valid (all ones)
    edges_balanced_7 = [(1, 2), (1, 3), (2, 4), (2, 5), (3, 6), (3, 7)]
    write_case_edges_list(
        9,
        7,
        [1, 1, 1, 1, 1, 1, 1],
        edges_balanced_7
    )

    # 10) balanced binary tree n=7, selective validity mix (ties + DP correctness)
    # c1=1
    # c2=2 => (1,2) invalid
    # c3=3 => (1,3) valid (sum 4)
    # c4=2 => (2,4) valid (sum 4)
    # c5=5 => (2,5) invalid (sum 7)
    # c6=1 => (3,6) valid (sum 4)
    # c7=6 => (3,7) invalid (sum 9)
    write_case_edges_list(
        10,
        7,
        [1, 2, 3, 2, 5, 1, 6],
        edges_balanced_7
    )

    # 11) broom: path + star at the end (deep + branching)
    # path: 1-2-3-4-5-6, then 6 connected to 7,8,9,10
    edges_broom = [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (6, 8), (6, 9), (6, 10)]
    # values: make path edges valid (ones), and mixed validity on star leaves
    # node 6 has value 1, leaves: 1(valid),3(valid),2(invalid),7(valid)
    c_broom = [1, 1, 1, 1, 1, 1, 1, 3, 2, 7]
    write_case_edges_list(
        11,
        10,
        c_broom,
        edges_broom
    )

    # 12) boundary near 2^30: 2^30 = 1073741824 (attainable), and 2^30 - 1 (non power of two)
    # path 1-2-3-4
    # (1,2): 1e9 + 73741824 = 1073741824 => valid
    # (2,3): 73741824 + 1e9 = 1073741824 => valid
    # (3,4): 1e9 + 73741823 = 1073741823 => invalid
    write_case_edges_list(
        12,
        4,
        [1000000000, 73741824, 1000000000, 73741823],
        [(1, 2), (2, 3), (3, 4)]
    )

    # 13) exact power-of-two vs +1 boundary with large values
    # (1,2): 2^29 + 2^29 = 2^30 => valid
    # (2,3): 2^29 + (2^29+1) = 2^30 + 1 => invalid
    write_case_edges_list(
        13,
        3,
        [536870912, 536870912, 536870913],
        [(1, 2), (2, 3)]
    )

    # 14) maximum n stress: long path of 200000, all edges valid (all ones)
    N_BIG = 200000
    write_case_path(
        14,
        N_BIG,
        [1] * N_BIG
    )

    # 15) random medium tree with many duplicates; values chosen to create many potentially valid edges
    # Use values in {1, 2^k - 1} so edges incident to a '1' are often valid.
    random.seed(123456)
    n = 50
    special = [1, 3, 7, 15, 31, 63, 127, 255, 511, 1023]
    c = []
    for _ in range(n):
        if random.random() < 0.35:
            c.append(1)
        else:
            c.append(random.choice(special))
    edges = []
    for v in range(2, n + 1):
        p = random.randint(1, v - 1)
        edges.append((p, v))
    write_case_edges_list(15, n, c, edges)

if __name__ == "__main__":
    main()
