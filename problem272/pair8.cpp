// Erdős 272. Order 15, with a two-point transversal and a covered
// eight-term progression. See PAIR8.md for the reduction and reproduction.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <tuple>
#include <vector>

using namespace std;
namespace {
constexpr int N = 15, all = (1 << N) - 1, goal = 107;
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
bool root_at_size(int a, int k) {
    if (size_of(a) != k) return false;
    if (k == 8) return ap[a];
    if (ap[a]) return false; // Nine-term AP members were excluded earlier.
    for (int t = a; t; t &= t - 1)
        if (ap[a ^ (t & -t)]) return true;
    return false;
}
bool reduced(int m, int pair_mask) {
    if ((m & pair_mask) != pair_mask || size_of(m) <= 3) return true;
    for (int t = m ^ pair_mask; t; t &= t - 1)
        if (hull[pair_mask | (t & -t)] & ~m) return false;
    return true;
}

struct Search {
    vector<int> v;
    vector<Bits> adj;
    array<Bits, N> miss{};
    uint64_t calls = 0;
    int max_candidates = 0;

    // A branch must add 'need' rows forming a clique. 'common' tracks
    // the intersection of the already chosen rows, including both roots.
    bool extend(Bits &s, int k, int need, int common) {
        ++calls;
        if (!need) return common == 0;
        while (k && !s[k - 1]) --k;
        int count = 0;
        for (int j = 0; j < k; ++j) count += popcount(s[j]);
        if (count < need) return false;
        int least = count + 1, point = -1;
        for (int t = common; t; t &= t - 1) {
            int p = low(t), n = 0;
            for (int j = 0; j < k; ++j) n += popcount(miss[p][j] & s[j]);
            if (!n) return false;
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

        // An equally exhaustive alternative for a point still common.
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
                if (extend(next, k, need - 1, common & v[i])) return true;
            }
        }
        return false;
    }

    bool check(int a, int b) {
        v.clear();
        for (int m = 1; m <= all; ++m) {
            if (m == a || m == b || size_of(m) < 2 || size_of(m) > 9) continue;
            if (!ap[m & a] || !(m & b)) continue;
            if (ap[m] && (size_of(m) == 9 ||
                          (size_of(a) == 9 && size_of(m) == 8))) continue;
            if (reduced(m, b)) v.push_back(m);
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
        return extend(s, (n + 63) / 64, goal - 2, a & b);
    }
};
} // namespace

int main() {
    init();
    for (int k : {8, 9}) {
        Search search;
        int roots = 0;
        for (int a = 1; a <= all; ++a) if (root_at_size(a, k)) {
            for (int b = 1; b <= all; ++b) {
                if (size_of(b) != 2 || !(a & b)) continue;
                if (pair(a, b) > pair(reflect(a), reflect(b))) continue;
                ++roots;
                if (search.check(a, b)) {
                    cerr << "Unresolved root " << a << " " << b << '\n';
                    return 1;
                }
            }
        }
        if (roots != (k == 8 ? 380 : 2207)) throw runtime_error("root count");
        cout << "Owner size " << k << ", " << roots << " roots, "
             << search.calls << " nodes, at most " << search.max_candidates
             << " candidates per root" << endl;
    }
    cout << "All roots excluded.\n";
}
