
import sys

class ValidationError(Exception):
    pass

def is_int_token(tok: str) -> bool:
    if tok.startswith('-'):
        return len(tok) > 1 and tok[1:].isdigit()
    return len(tok) > 0 and tok.isdigit()

def parse_int(tok: str) -> int:
    if not is_int_token(tok):
        raise ValidationError("Non-integer token")
    try:
        return int(tok)
    except Exception:
        raise ValidationError("Integer parse error")

class DSU:
    __slots__ = ("p", "sz", "cc")
    def __init__(self, n: int):
        self.p = list(range(n + 1))
        self.sz = [1] * (n + 1)
        self.cc = n

    def find(self, x: int) -> int:
        while self.p[x] != x:
            self.p[x] = self.p[self.p[x]]
            x = self.p[x]
        return x

    def union(self, a: int, b: int) -> bool:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.sz[ra] < self.sz[rb]:
            ra, rb = rb, ra
        self.p[rb] = ra
        self.sz[ra] += self.sz[rb]
        self.cc -= 1
        return True

def split_line(line: str):
    if line.strip() == "":
        raise ValidationError("Blank line")
    return line.strip().split()

def parse_case(lines, idx, n_max=200000):
    if idx >= len(lines):
        raise ValidationError("Missing n line")

    parts = split_line(lines[idx])
    if len(parts) != 1:
        raise ValidationError("n line must contain exactly 1 integer")
    n = parse_int(parts[0])
    if not (1 <= n <= n_max):
        raise ValidationError("n out of range")
    idx += 1

    if idx >= len(lines):
        raise ValidationError("Missing c line")
    parts = split_line(lines[idx])
    if len(parts) != n:
        raise ValidationError("c line must contain exactly n integers")
    for t in parts:
        ci = parse_int(t)
        if not (1 <= ci <= 10**9):
            raise ValidationError("c_i out of range")
    idx += 1

    dsu = DSU(n)

    for _ in range(n - 1):
        if idx >= len(lines):
            raise ValidationError("Missing edge line(s)")
        parts = split_line(lines[idx])
        if len(parts) != 2:
            raise ValidationError("Each edge line must contain exactly 2 integers")
        u = parse_int(parts[0])
        v = parse_int(parts[1])
        if not (1 <= u <= n and 1 <= v <= n):
            raise ValidationError("Edge endpoint out of range")
        if u == v:
            raise ValidationError("Self-loop not allowed")
        if not dsu.union(u, v):
            raise ValidationError("Cycle or parallel edge detected (not a tree)")
        idx += 1

    if dsu.cc != 1:
        raise ValidationError("Graph is not connected (not a tree)")

    return idx

def validate_all(lines):
    # Allow trailing blank lines, but no blank lines inside the meaningful input.
    while lines and lines[-1].strip() == "":
        lines.pop()
    for ln in lines:
        if ln.strip() == "":
            raise ValidationError("Blank line")

    if not lines:
        raise ValidationError("Empty input")

    # Try single test case format first
    try:
        idx = parse_case(lines, 0)
        if idx == len(lines):
            return True
    except Exception:
        pass

    # Try multiple test cases: first line is T
    parts = split_line(lines[0])
    if len(parts) != 1:
        raise ValidationError("First line must be exactly 1 integer (n or T)")
    t = parse_int(parts[0])
    if t < 1:
        raise ValidationError("T must be >= 1")

    idx = 1
    for _ in range(t):
        idx = parse_case(lines, idx)
    if idx != len(lines):
        raise ValidationError("Extra lines after parsing all test cases")
    return True

def main():
    data = sys.stdin.read()
    lines = data.splitlines()
    try:
        ok = validate_all(lines)
        sys.stdout.write("True" if ok else "False")
    except Exception:
        sys.stdout.write("False")

if __name__ == "__main__":
    main()
