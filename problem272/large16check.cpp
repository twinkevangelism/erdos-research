// Erdos 272 at order 16. See LARGE16.md for the reductions.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string_view>
#include <tuple>
#include <vector>

using namespace std;
namespace {
constexpr int N = 16, all = (1 << N) - 1, goal = 125;
constexpr int words = 128; // Checked before inserting any candidate.
using Word = uint64_t;
struct Bits {
    Word b[words];
    Word &operator[](int i) { return b[i]; }
    void add(int i) { b[i / 64] |= Word(1) << (i % 64); }
    void remove(int i) { b[i / 64] &= ~(Word(1) << (i % 64)); }
};
int size_of(int m) { return popcount(unsigned(m)); }
int low(int m) { return countr_zero(unsigned(m)); }
int reflect(int m) {
    int r = 0;
    for (int i = 0; i < N; ++i) r = 2 * r + ((m >> i) & 1);
    return r;
}
bool ap[all + 1];
int hull[all + 1];
void init() {
    for (int m = 1; m <= all; ++m) {
        int a = low(m), b = bit_width(unsigned(m)) - 1, step = 0;
        for (int t = m; t; t &= t - 1) step = gcd(step, low(t) - a);
        for (int i = a; i <= b; i += max(step, 1)) hull[m] |= 1 << i;
        ap[m] = hull[m] == m;
    }
}
struct Search {
    vector<int> v;
    vector<Bits> adj;
    array<Bits, N> miss{};
    uint64_t calls = 0;
    int max_candidates = 0;

    vector<int> chosen;

    // A branch must add 'need' rows forming a clique. 'common' tracks
    // the intersection of all chosen rows.
    bool extend(Bits &s, int k, int need, int common) {
        ++calls;
        if (!need) return common == 0;
        while (k && !s[k - 1]) --k;
        int count = 0;
        for (int j = 0; j < k; ++j) count += popcount(s[j]);
        if (count < need) return false;
        int least = count + 1, point = -1;
        for (int p = 0; p < N; ++p) {
            int omitted = 0, shared = all ^ (1 << p);
            for (int m : chosen) if (!(m & (1 << p))) {
                shared &= m;
                ++omitted;
            }
            int required = max(1, goal - 105 - min(p, N - 1 - p) / 2
                                  - size_of(shared)) - omitted;
            if (required <= 0) continue;
            int n = 0;
            for (int j = 0; j < k; ++j) n += popcount(miss[p][j] & s[j]);
            if (n < required) return false;
            if (n < least) { least = n; point = p; }
        }

        // Greedily pack need - 1 independent classes. A clique of the
        // required size must contain some vertex left uncoloured.
        Bits left, pool;
        copy_n(s.b, k, left.b);
        int first = 0;
        for (int c = 1; c < need; ++c) {
            while (first < k && !left[first]) ++first;
            if (first == k) return false;
            copy(left.b + first, left.b + k, pool.b + first);
            int j = first;
            while (j < k) {
                if (!pool[j]) { ++j; continue; }
                int i = 64 * j + countr_zero(pool[j]);
                left.remove(i);
                pool.remove(i);
                for (int r = j; r < k; ++r) pool[r] &= ~adj[i][r];
            }
        }
        while (first < k && !left[first]) ++first;
        if (first == k) return false;

        // If further omissions are required, one such row must be chosen.
        if (point >= 0 && least <= 80) {
            first = 0;
            for (int j = 0; j < k; ++j) left[j] = s[j] & miss[point][j];
        }
        for (int j = k - 1; j >= first; --j) {
            while (left[j]) {
                int i = 64 * j + 63 - countl_zero(left[j]);
                left.remove(i);
                s.remove(i);
                Bits next;
                for (int r = 0; r < k; ++r) next[r] = s[r] & adj[i][r];
                chosen.push_back(v[i]);
                if (extend(next, k, need - 1, common & v[i])) return true;
                chosen.pop_back();
            }
        }
        return false;
    }

    bool check(int a, int b, int stage, bool all_eleven = false) {
        v.clear();
        chosen = {a};
        if (b) chosen.push_back(b);
        for (int m = 1; m <= all; ++m) {
            if (m == a || m == b || size_of(m) < 2) continue;
            if (!ap[m & a] || (b && !ap[m & b])) continue;
            if (stage >= 12 || all_eleven) {
                if (size_of(m) > stage) continue;
                if (size_of(m) == stage && min(m, reflect(m)) < a) continue;
            } else {
                if (size_of(m) > 11) continue;
                if (size_of(m) == 11 && ap[m] &&
                    (stage < 11 || min(m, reflect(m)) < a)) continue;
            }
            v.push_back(m);
        }
        const int n = int(v.size());
        max_candidates = max(max_candidates, n);
        if (n > 64 * words) throw runtime_error("candidate bitset overflow");

        // Reverse minimum-degree order is only a colouring heuristic.
        vector<int> degree(all + 1);
        for (int i : v) for (int j : v) degree[i] += i != j && ap[i & j];
        auto key = [&](int i) { return tuple(degree[i], -size_of(i), i); };
        for (int i = n - 1; i >= 0; --i) {
            int r = i;
            for (int j = 0; j < i; ++j) if (key(v[j]) < key(v[r])) r = j;
            swap(v[i], v[r]);
            for (int j = 0; j < i; ++j) degree[v[j]] -= ap[v[i] & v[j]];
        }
        adj.assign(n, Bits{});
        miss = {};
        Bits s{};
        for (int i = 0; i < n; ++i) {
            s.add(i);
            for (int j = 0; j < n; ++j)
                if (i != j && ap[v[i] & v[j]]) adj[i].add(j);
            for (int p = 0; p < N; ++p)
                if (!(v[i] >> p & 1)) miss[p].add(i);
        }
        return extend(s, (n + 63) / 64, goal - int(chosen.size()), b ? (a & b) : a);
    }
};
} // namespace

int main(int argc, char **argv) {
    init();
    if (argc == 2 && string_view(argv[1]) == "--eleven") {
        Search search;
        int roots = 0;
        for (int a = 1; a <= all; ++a) {
            if (size_of(a) != 11 || a > reflect(a)) continue;
            ++roots;
            if (search.check(a, 0, 11, true)) {
                cerr << "Unresolved root " << a << '\n';
                return 1;
            }
        }
        if (roots != 2184) throw runtime_error("root count");
        cout << "All size-11 roots excluded, " << roots << " roots, "
             << search.calls << " nodes, at most " << search.max_candidates
             << " candidates per root" << endl;
        return 0;
    }
    if (argc == 2 && string_view(argv[1]) == "--kernel") {
        // Exclude the two possible supports of an AP-row dependence
        // after the longer member exclusions. See KERNEL16.md.
        for(int k: {9, 10}) {
            Search search;
            int roots = 0;
            for (int i = 0; i+k <= N; ++i) {
                int a = ((1<<k)-1)<<i;
                if (a > reflect(a)) continue;
                int b = k == 9 ? (0b10101<<(i+2)) : (0b1001<<(i+3));
                ++roots;
                if (search.check(a,b,10)) {
                    cerr << "Unresolved root " << a << " " << b << '\n';
                    return 1;
                }
            }
            if (roots != 4) throw runtime_error("root count");
            cout << "Kernel stage " << k << ", " << roots << " roots, "
                 << search.calls << " nodes, at most " << search.max_candidates
                 << " candidates per root" << endl;
        }
        return 0;
    }
    if (argc == 2 && (string_view(argv[1]) == "--ten" || string_view(argv[1]) == "--outer")) {
        Search search;
        const int stop = string_view(argv[1]) == "--outer" ? 3 : 4;
        for (int i=0;i<stop;++i) {
            int a=1023<<i;
            if (search.check(a,0,10)) {
                cerr<<"Unresolved root "<<a<<'\n';
                return 1;
            }
            cout<<"Ten-term AP "<<i<<", cumulative nodes "<<search.calls
                <<", largest list "<<search.max_candidates<<endl;
        }
        return 0;
    }
    if (argc != 1) throw invalid_argument("usage: large16check [--eleven | --kernel | --ten | --outer]");
    for (int k = 16; k >= 10; --k) {
        Search search;
        int roots = 0;
        auto trial = [&](int a, int b) {
            ++roots;
            if (search.check(a, b, k)) {
                cerr << "Unresolved root " << a << " " << b << '\n';
                throw runtime_error("unresolved root");
            }
        };
        for (int q = 1; q <= all; ++q) {
            if (size_of(q) != k) continue;
            if (k >= 11) {
                if (q <= reflect(q) && (k >= 12 || ap[q])) trial(q, 0);
                continue;
            }
            if (!ap[q]) continue;
            vector<int> owners{q};
            for (int i = 0; i < N; ++i) if (!(q & (1 << i))) {
                int a = q | (1 << i);
                if (!ap[a]) owners.push_back(a);
            }
            for (int a : owners) for (int b : owners) if (a < b) {
                int x = reflect(a), y = reflect(b);
                if (pair(a, b) <= pair(min(x, y), max(x, y))) trial(a, b);
            }
        }
        cout << "Stage " << k << ", " << roots << " roots, "
             << search.calls << " nodes, at most " << search.max_candidates
             << " candidates per root" << endl;
    }
    cout << "All roots excluded.\n";
}
