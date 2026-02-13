#include <iostream>
#include <vector>
#include <algorithm>
#include <cstdint>

using namespace std;

static const long long MOD = 1000000007LL;

struct Edge {
    int u;
    int v;
    bool ok;
};

static bool isPowerOfTwo(long long x) {
    return x > 0 && (x & (x - 1)) == 0;
}

/*
    Brute-force baseline:

    Enumerate all subsets of edges via backtracking, enforcing:
    - Matching constraint: no two chosen edges share a vertex.
    - Validity constraint: an edge (u, v) may be chosen only if c[u] + c[v] is a power of two.

    This is exponential in (n-1) and intended only for very small n.
*/
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    if (!(cin >> n)) {
        return 0;
    }

    vector<long long> c(n);
    for (int i = 0; i < n; i++) {
        cin >> c[i];
    }

    vector<Edge> edges;
    if (n >= 1) {
        edges.reserve(static_cast<size_t>(n - 1));
    }

    for (int i = 0; i < n - 1; i++) {
        int u, v;
        cin >> u >> v;
        --u;
        --v;
        long long sum = c[u] + c[v];
        edges.push_back({u, v, isPowerOfTwo(sum)});
    }

    int m = static_cast<int>(edges.size());
    vector<char> used(n, 0);

    int bestM = -1;
    long long ways = 0;

    struct Frame {
        int idx;
        int chosenCount;
        int stage;   // 0 = entering, 1 = after take-branch, 2 = after skip-branch (done)
        bool took;   // whether we took edge at idx in the take-branch
        int u;
        int v;
    };

    vector<Frame> st;
    st.reserve(static_cast<size_t>(m) + 5);
    st.push_back({0, 0, 0, false, -1, -1});

    while (!st.empty()) {
        Frame &f = st.back();

        if (f.idx == m) {
            if (f.chosenCount > bestM) {
                bestM = f.chosenCount;
                ways = 1;
            } else if (f.chosenCount == bestM) {
                ways += 1;
                if (ways >= MOD) {
                    ways -= MOD;
                }
            }
            st.pop_back();
            continue;
        }

        if (f.stage == 0) {
            // Try taking this edge (if valid and endpoints are free).
            f.stage = 1;

            const Edge &e = edges[f.idx];
            f.took = false;
            f.u = e.u;
            f.v = e.v;

            if (e.ok && !used[e.u] && !used[e.v]) {
                used[e.u] = 1;
                used[e.v] = 1;
                f.took = true;
                st.push_back({f.idx + 1, f.chosenCount + 1, 0, false, -1, -1});
            }
            continue;
        }

        if (f.stage == 1) {
            // Undo the take-branch (if taken) and then explore skipping this edge.
            if (f.took) {
                used[f.u] = 0;
                used[f.v] = 0;
            }
            f.stage = 2;
            st.push_back({f.idx + 1, f.chosenCount, 0, false, -1, -1});
            continue;
        }

        // f.stage == 2: both branches processed.
        st.pop_back();
    }

    // Should never happen, but keep output well-defined.
    if (bestM < 0) {
        bestM = 0;
        ways = 1;
    }

    cout << bestM << " " << (ways % MOD) << "\n";
    return 0;
}