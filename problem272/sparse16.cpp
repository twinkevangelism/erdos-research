// Extra configurations at order 16. Use the existing clique engine without
// profile, coverage, long-AP or exact-trace requirements.
#define PROFILES16_NO_MAIN
#include "profiles16.cpp"

namespace {
struct RootSearch : Search {
    bool check_roots(const vector<int> &roots) {
        v.clear();
        chosen = roots;
        wanted = lower = 0;
        mandatory.clear();
        int common = all;
        bool has_pair = false;
        for (int a : roots) {
            common &= a;
            has_pair |= size_of(a) == 2;
            if (!ap[a] || count(roots.begin(), roots.end(), a) != 1)
                throw runtime_error("invalid root");
            for (int b : roots) if (!ap[a & b]) throw runtime_error("invalid roots");
        }
        for (int m = 1; m <= all; ++m) {
            if (size_of(m) < 2 + int(has_pair) || size_of(m) > 10) continue;
            bool ok = true;
            for (int a : roots) if (a == m || !ap[a & m]) { ok = false; break; }
            if (ok) v.push_back(m);
        }
        const int n = int(v.size());
        max_candidates = max(max_candidates, n);
        if (n > words * 64) throw runtime_error("candidate bitset overflow");
        auto adjacent = [](int a, int b) {
            return a != b && ap[a & b] && (size_of(a) != 2 || size_of(b) != 2);
        };

        // Reverse minimum-degree order is only a colouring heuristic.
        vector<int> degree(all + 1);
        for (int a : v) for (int b : v) degree[a] += adjacent(a, b);
        auto key = [&](int a) { return tuple(degree[a], -size_of(a), a); };
        for (int i = n - 1; i >= 0; --i) {
            int r = i;
            for (int j = 0; j < i; ++j) if (key(v[j]) < key(v[r])) r = j;
            swap(v[i], v[r]);
            for (int j = 0; j < i; ++j) degree[v[j]] -= adjacent(v[i], v[j]);
        }
        adj.assign(n, Bits{});
        miss = {};
        Bits s{};
        for (int i = 0; i < n; ++i) {
            s.add(i);
            for (int j = 0; j < n; ++j)
                if (adjacent(v[i], v[j])) adj[i].add(j);
            for (int p = 0; p < N; ++p)
                if (!(v[i] >> p & 1)) miss[p].add(i);
        }
        return extend(s, (n + 63) / 64, goal - int(chosen.size()), common);
    }
};
int progression(int s, int k, int d) {
    if (s < 0 || s + (k - 1)*d >= N) throw runtime_error("progression range");
    int mask = 0;
    for (int i = 0; i < k; ++i) mask |= 1 << (s + i*d);
    return mask;
}
} // namespace

int main() {
    goal = 125;
    refined = true;
    init();
    prep();
    RootSearch search;
    int checked = 0;
    auto trial = [&](vector<int> roots) {
        if (roots.front() > reflect(roots.front())) return;
        ++checked;
        if (search.check_roots(roots)) throw runtime_error("unresolved configuration");
        cout << "Configuration " << checked << ", " << search.calls << " cumulative nodes" << endl;
    };
    for (int s : {2, 3, 4}) for (int j : {0, 6})
        trial({progression(s, 10, 1), progression(s + j, 2, 3)});
    for (int s = 0; s < 10; ++s)
        trial({progression(s, 7, 1), progression(s + 2, 2, 2)});
    for (int s = 0; s < 4; ++s) {
        for (int j : {0, 4, 8})
            trial({progression(s, 7, 2), progression(s + j, 2, 4)});
        vector<int> rectangle;
        for (int k : {7, 5}) for (int l : {0, 1}) for (int r : {0, 1}) {
            int d = k == 7 ? 2 : 3;
            rectangle.push_back(progression(s + l*d, k - l - r, d));
        }
        trial(rectangle);
    }
    if (checked != 17) throw runtime_error("configuration count");
    cout << checked << " configurations excluded, " << search.calls << " nodes, at most "
         << search.max_candidates << " candidates" << endl;
}
