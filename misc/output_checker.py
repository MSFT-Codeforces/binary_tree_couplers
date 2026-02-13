
import os
import re
from typing import Tuple, List, Optional, Dict, Any

MOD = 10**9 + 7

_int_token_re = re.compile(r"^[+-]?\d+$")


class DSU:
    __slots__ = ("p", "r", "cc")

    def __init__(self, n: int):
        self.p = list(range(n))
        self.r = [0] * n
        self.cc = n

    def find(self, a: int) -> int:
        while self.p[a] != a:
            self.p[a] = self.p[self.p[a]]
            a = self.p[a]
        return a

    def union(self, a: int, b: int) -> bool:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.r[ra] < self.r[rb]:
            ra, rb = rb, ra
        self.p[rb] = ra
        if self.r[ra] == self.r[rb]:
            self.r[ra] += 1
        self.cc -= 1
        return True


def _is_power_of_two(x: int) -> bool:
    return x > 0 and (x & (x - 1)) == 0


def _tokenize_ws(text: str) -> List[str]:
    # Be robust to Windows line endings in input.
    return text.replace("\r", " ").split()


def _parse_int_token(tok: str, what: str) -> Tuple[bool, int, str]:
    if _int_token_re.match(tok) is None:
        return False, 0, f"{what}: expected integer token, got {tok!r}"
    try:
        v = int(tok)
    except Exception:
        return False, 0, f"{what}: failed to parse integer token {tok!r}"
    return True, v, ""


def _strip_single_trailing_newline(s: str) -> Tuple[bool, str, str]:
    """
    Allow at most one trailing '\n' at EOF.
    Return (ok, stripped, reason).
    """
    if s.endswith("\n"):
        s2 = s[:-1]
        if s2.endswith("\n"):
            return False, "", "Output: extra blank line(s); only one trailing newline at EOF is allowed"
        return True, s2, ""
    return True, s, ""


def _parse_output_line_exact(line: str, prefix: str) -> Tuple[bool, int, int, str]:
    """
    Strict: exactly two integer tokens separated by exactly one ASCII space.
    No leading/trailing spaces. No tabs/other whitespace.
    """
    if "\t" in line or "\v" in line or "\f" in line:
        return False, 0, 0, f"{prefix}: contains non-space whitespace (tabs/vertical tabs/form feeds are not allowed)"
    if line != line.strip(" "):
        return False, 0, 0, f"{prefix}: leading/trailing spaces are not allowed"
    if line.count(" ") != 1:
        return False, 0, 0, f"{prefix}: expected exactly one space separating M and W"
    a, b = line.split(" ")
    ok, M, msg = _parse_int_token(a, f"{prefix}: M")
    if not ok:
        return False, 0, 0, msg
    ok, W, msg = _parse_int_token(b, f"{prefix}: W")
    if not ok:
        return False, 0, 0, msg
    return True, M, W, ""


def _parse_one_case(toks: List[str], pos: int, case_idx: int) -> Tuple[bool, int, Optional[Dict[str, Any]], str]:
    """
    Parse one test case starting at toks[pos].
    Returns (ok, new_pos, case_dict, err_msg).
    case_dict contains: n, valid_edges_count, is_star
    """
    if pos >= len(toks):
        return False, pos, None, f"Input: case {case_idx}: expected n, got EOF"

    ok, n, msg = _parse_int_token(toks[pos], f"Input: case {case_idx}: n")
    if not ok:
        return False, pos, None, msg
    if not (1 <= n <= 2 * 10**5):
        return False, pos, None, f"Input: case {case_idx}: n={n} out of range [1..200000]"
    pos += 1

    if pos + n > len(toks):
        return False, pos, None, f"Input: case {case_idx}: expected {n} values c_i, got EOF"

    c = [0] * (n + 1)
    for i in range(1, n + 1):
        ok, v, msg = _parse_int_token(toks[pos], f"Input: case {case_idx}: c[{i}]")
        if not ok:
            return False, pos, None, msg
        if not (1 <= v <= 10**9):
            return False, pos, None, f"Input: case {case_idx}: c[{i}]={v} out of range [1..1e9]"
        c[i] = v
        pos += 1

    # Edges: n-1 pairs
    if pos + 2 * (n - 1) > len(toks):
        return False, pos, None, f"Input: case {case_idx}: expected {n-1} edges, got EOF"

    dsu = DSU(n)
    deg = [0] * (n + 1)
    seen_edges = set()
    valid_edges_count = 0

    for e in range(1, n):
        ok, u, msg = _parse_int_token(toks[pos], f"Input: case {case_idx}: edge {e} u")
        if not ok:
            return False, pos, None, msg
        ok, v, msg = _parse_int_token(toks[pos + 1], f"Input: case {case_idx}: edge {e} v")
        if not ok:
            return False, pos, None, msg
        pos += 2

        if not (1 <= u <= n):
            return False, pos, None, f"Input: case {case_idx}: edge {e} has u={u} out of range [1..{n}]"
        if not (1 <= v <= n):
            return False, pos, None, f"Input: case {case_idx}: edge {e} has v={v} out of range [1..{n}]"
        if u == v:
            return False, pos, None, f"Input: case {case_idx}: edge {e} is a self-loop at {u}"

        a, b = (u, v) if u < v else (v, u)
        if (a, b) in seen_edges:
            return False, pos, None, f"Input: case {case_idx}: duplicate edge ({a},{b})"
        seen_edges.add((a, b))

        if not dsu.union(u - 1, v - 1):
            return False, pos, None, f"Input: case {case_idx}: graph contains a cycle (not a tree)"
        deg[u] += 1
        deg[v] += 1

        s = c[u] + c[v]  # <= 2e9 under constraints
        if _is_power_of_two(s):
            valid_edges_count += 1

    if dsu.cc != 1:
        return False, pos, None, f"Input: case {case_idx}: graph is not connected (not a tree)"

    is_star = (n >= 3 and max(deg[1:]) == n - 1)

    case = {
        "n": n,
        "valid_edges_count": valid_edges_count,
        "is_star": is_star,
    }
    return True, pos, case, ""


def _parse_input_cases(input_text: str) -> Tuple[bool, List[Dict[str, Any]], str]:
    toks = _tokenize_ws(input_text)
    if not toks:
        return False, [], "Input: empty"

    # First, attempt single-testcase parsing (as per statement).
    ok, pos, case, msg = _parse_one_case(toks, 0, 1)
    if ok and pos == len(toks):
        return True, [case], ""

    # If that fails to consume all tokens, attempt multi-testcase format: T followed by T cases.
    # (Not stated in the prompt, but supported for robustness.)
    okT, T, msgT = _parse_int_token(toks[0], "Input: T")
    if not okT or T <= 0:
        # Prefer the single-case failure message if it got further / more meaningful.
        if ok and pos != len(toks):
            return False, [], f"Input: extra tokens after single test case (expected EOF, got {len(toks)-pos} extra token(s))"
        return False, [], msg if msg else "Input: could not parse as a single test case, and T is invalid for multi-testcase format"

    if T > 2 * 10**5:
        return False, [], f"Input: T={T} out of reasonable range [1..200000]"

    cases: List[Dict[str, Any]] = []
    pos = 1
    for ci in range(1, T + 1):
        okc, pos, casec, msgc = _parse_one_case(toks, pos, ci)
        if not okc:
            return False, [], msgc
        assert casec is not None
        cases.append(casec)

    if pos != len(toks):
        return False, [], f"Input: after parsing T={T} cases, found {len(toks)-pos} extra token(s)"

    return True, cases, ""


def check(input_text: str, output_text: str) -> Tuple[bool, str]:
    ok_in, cases, msg_in = _parse_input_cases(input_text)
    if not ok_in:
        return False, msg_in

    # Output parsing/format strictness
    if "\r" in output_text:
        return False, "Output: contains carriage return '\\r' (expected Unix newlines only)"

    ok, out_str, msg = _strip_single_trailing_newline(output_text)
    if not ok:
        return False, msg
    if out_str == "":
        return False, "Output: empty (expected two integers: M and W)"

    # For single case, require one line only; for multi-case, require exactly T lines.
    lines = out_str.split("\n")
    expected_lines = len(cases)
    if len(lines) != expected_lines:
        if expected_lines == 1:
            return False, "Output: must be a single line with two integers 'M W'"
        return False, f"Output: expected {expected_lines} line(s) (one per test case), got {len(lines)}"

    for i, line in enumerate(lines, start=1):
        if line == "":
            return False, f"Output: case {i}: empty line is not allowed"
        okL, M, W, msgL = _parse_output_line_exact(line, f"Output: case {i}")
        if not okL:
            return False, msgL

        n = cases[i - 1]["n"]
        valid_edges_count = cases[i - 1]["valid_edges_count"]
        is_star = cases[i - 1]["is_star"]

        # Basic range checks
        if M < 0:
            return False, f"Output: case {i}: M={M} must be non-negative"
        if not (0 <= W < MOD):
            return False, f"Output: case {i}: W={W} out of range [0..{MOD-1}] (must be modulo 1e9+7 residue)"
        if M > n // 2:
            return False, f"Output: case {i}: M={M} exceeds maximum possible matching size floor(n/2)={n//2}"
        if M > valid_edges_count:
            return False, f"Output: case {i}: M={M} cannot exceed number of valid edges={valid_edges_count}"

        # Trivially checkable correctness constraints (without solving)
        if n == 1:
            if not (M == 0 and W == 1):
                return False, f"Output: case {i}: for n=1, expected '0 1'"
            continue

        if valid_edges_count == 0:
            if not (M == 0 and W == 1):
                return False, f"Output: case {i}: no valid edges exist, so expected '0 1'"
            continue

        # At least one valid edge exists => maximum matching size >= 1
        if M == 0:
            return False, f"Output: case {i}: at least one valid edge exists, so M must be >= 1"

        if n == 2:
            # Only one edge in a tree of 2 nodes.
            if not (M == 1 and W == 1):
                return False, f"Output: case {i}: for n=2 with a valid edge, expected '1 1'"
            continue

        if is_star:
            # In a star, any matching has size at most 1; if any valid edge exists, M=1 and W=#valid_edges.
            if M != 1:
                return False, f"Output: case {i}: input is a star with a valid edge, so maximum M must be 1 (got {M})"
            if W != (valid_edges_count % MOD):
                return False, (
                    f"Output: case {i}: input is a star, so W must equal number of valid edges={valid_edges_count} "
                    f"modulo {MOD} (got {W})"
                )
            continue

        # Beyond these cases, optimality/count cannot be verified without solving.

    return True, "OK"


if __name__ == "__main__":
    in_path = os.environ.get("INPUT_PATH", "")
    out_path = os.environ.get("OUTPUT_PATH", "")
    if not in_path or not out_path:
        raise SystemExit(0)
    with open(in_path, "r", encoding="utf-8") as f:
        input_text = f.read()
    with open(out_path, "r", encoding="utf-8") as f:
        output_text = f.read()
    ok, _ = check(input_text, output_text)
    print("True" if ok else "False")
