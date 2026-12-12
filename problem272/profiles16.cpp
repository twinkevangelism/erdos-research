// Erdos 272 at order 16. See PROFILES.md for the signed-rank input,
// the profile partition and the completion search.
#include <algorithm>
#include <array>
#include <atomic>
#include <thread>
#include <mutex>
#include <string>
#include <bit>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <tuple>
#include <vector>

using namespace std;
namespace {
constexpr int N = 16, all = (1 << N) - 1;
int goal = 132;
bool refined = false;
constexpr int words = 256; // Checked before inserting any candidate.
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
vector<int> seven;
int covered[all + 1], bad[all + 1];
bool longrow[all + 1];
int reflected_profile(int p) {
    int r = 0;
    for (int t = p; t; t &= t - 1) r |= covered[reflect(seven[low(t)])];
    return r;
}
void prep() {
    for (int m = 1; m <= all; ++m)
        if (ap[m] && size_of(m) == 7) seven.push_back(m);
    if (seven.size() != 14) throw runtime_error("seven-term AP count");
    for (int m = 1; m <= all; ++m) {
        longrow[m] = ap[m] && (size_of(m) == 9 || size_of(m) == 10);
        for (int i = 0; i < 14; ++i) {
            int t = m & seven[i];
            if (t == seven[i]) covered[m] |= 1 << i;
            if (t && !ap[t]) bad[m] |= 1 << i;
        }
    }
}
struct Search {
    vector<int> v;
    vector<Bits> adj;
    array<Bits, N> miss{};
    uint64_t calls = 0;
    int max_candidates = 0;

    vector<int> chosen;
    array<Bits, 14> witness{};
    Bits longap{};
    int wanted, lower;
    struct Requirement { int mask, trace; Bits members; };
    vector<Requirement> mandatory;
    // At equality in KERNEL16.md every pair must be covered, and
    // both endpoint trims of each seven-term AP need witnesses.
    void prepare_requirements(int profile) {
        mandatory.clear();
        if (goal > 127 || size_of(profile) != goal-121) return;
        vector<pair<int,int>> tests;
        for (int i=0;i<N;++i) for (int j=0;j<i;++j) {
            int pairmask=(1<<i)|(1<<j);
            tests.emplace_back(pairmask,pairmask);
        }
        for (int m=profile;m;m&=m-1) {
            int q=seven[low(m)];
            tests.emplace_back(q,q^(q&-q));
            tests.emplace_back(q,q^int(bit_floor(unsigned(q))));
        }
        vector<pair<int,int>> order;
        for (int i=0;i<int(tests.size());++i) {
            auto [mask,trace]=tests[i];
            int hits=0;
            for (int a:v) hits+=((a&mask)==trace);
            order.emplace_back(hits,i);
        }
        sort(order.begin(),order.end());
        // A subset of necessary conditions is enough for pruning.
        for (auto [hits,i]:order) {
            if (mandatory.size()>=16) break;
            auto [mask,trace]=tests[i];
            Requirement test{mask,trace,{}};
            for (int j=0;j<int(v.size());++j)
                if ((v[j]&mask)==trace) test.members.add(j);
            mandatory.push_back(test);
        }
    }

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
                                  - (refined ? min(1, size_of(shared)) : size_of(shared))) - omitted;
            if (required <= 0) continue;
            int n = 0;
            for (int j = 0; j < k; ++j) n += popcount(miss[p][j] & s[j]);
            if (n < required) return false;
            if (n < least) { least = n; point = p; }
        }

        // Every still uncovered progression needs a witness. The rank
        // bound also imposes a minimum number of 9- or 10-AP members.
        int targets = wanted, leftlong = lower;
        for (int m : chosen) {
            targets &= ~covered[m];
            leftlong -= longrow[m];
        }
        Bits *forced = point < 0 ? nullptr : &miss[point];
        auto force = [&](Bits &set, int minimum) {
            int n = 0;
            for (int j = 0; j < k; ++j) n += popcount(s[j] & set[j]);
            if (n < minimum) return false;
            if (n < least) { least = n; forced = &set; }
            return true;
        };
        if (leftlong > 0 && !force(longap, leftlong)) return false;
        for (int t = targets; t; t &= t - 1)
            if (!force(witness[low(t)], 1)) return false;

        for (auto &test:mandatory) {
            bool met=false;
            for (int m:chosen) if ((m&test.mask)==test.trace) {met=true;break;}
            if (!met && !force(test.members,1)) return false;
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

        // Each pending requirement gives an alternative branching set.
        if (forced && least <= 80) {
            first = 0;
            for (int j = 0; j < k; ++j) left[j] = s[j] & (*forced)[j];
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

    bool check(int profile) {
        wanted = profile;
        lower = goal - 121 - size_of(profile);
        v.clear();
        chosen.clear();
        witness = {};
        longap = {};
        for (int m = 1; m <= all; ++m) {
            if (size_of(m) < 2 || size_of(m) > 11 || (size_of(m) == 11 && ap[m]))
                continue;
            if (refined && size_of(m) > 10) continue;
            if ((covered[m] & ~profile) || (bad[m] & profile)) continue;
            v.push_back(m);
        }
        const int n = int(v.size());
        max_candidates = max(max_candidates, n);
        if (n > 64 * words) throw runtime_error("candidate bitset overflow");

        // Reverse minimum-degree order is only a colouring heuristic.
        vector<int> degree(all + 1);
        for (int i : v) for (int j : v) degree[i] += i != j && ap[i & j] && size_of(i & j) <= 9;
        auto key = [&](int i) { return tuple(degree[i], -size_of(i), i); };
        for (int i = n - 1; i >= 0; --i) {
            int r = i;
            for (int j = 0; j < i; ++j) if (key(v[j]) < key(v[r])) r = j;
            swap(v[i], v[r]);
            for (int j = 0; j < i; ++j) degree[v[j]] -= ap[v[i] & v[j]] && size_of(v[i] & v[j]) <= 9;
        }
        adj.assign(n, Bits{});
        miss = {};
        Bits s{};
        for (int i = 0; i < n; ++i) {
            s.add(i);
            if (longrow[v[i]]) longap.add(i);
            for (int t = covered[v[i]]; t; t &= t - 1) witness[low(t)].add(i);
            for (int j = 0; j < n; ++j)
                if (i != j && ap[v[i] & v[j]] && size_of(v[i] & v[j]) <= 9 &&
                    !(refined && size_of(v[i]) == 2 && size_of(v[j]) == 2)) adj[i].add(j);
            for (int p = 0; p < N; ++p)
                if (!(v[i] >> p & 1)) miss[p].add(i);
        }
        prepare_requirements(profile);
        return extend(s, (n + 63) / 64, goal, all);
    }
};
} // namespace

int main(int argc, char **argv) {
    if (argc > 3) throw invalid_argument("usage: profiles16 [target [threads]]");
    if (argc >= 2) goal = stoi(argv[1]);
    int workers = argc == 3 ? stoi(argv[2]) : 1;
    if (goal < 125 || goal > 132 || workers < 1 || workers > 32)
        throw invalid_argument("target 125 through 132, threads 1 through 32");
    refined = goal < 132;
    init();
    prep();
    vector<int> long_rows, jobs;
    for (int m = 1; m <= all; ++m) if (longrow[m]) long_rows.push_back(m);
    int canonical = 0;
    array<int, 15> counts{};
    for (int p = 0; p < (1 << 14); ++p) {
        if (p > reflected_profile(p)) continue;
        ++canonical;
        int available = 0;
        for (int m : long_rows) available += !(covered[m] & ~p);
        if (goal <= 127) available = 0; // KERNEL16.md
        if (121 + size_of(p) + available < goal) continue;
        jobs.push_back(p);
        ++counts[size_of(p)];
    }
    const int tested = int(jobs.size());
    if (canonical != 8256 || (goal == 132 && tested != 1882)
        || (goal == 127 && tested != 6505) || (goal == 130 && tested != 3259) || (goal == 129 && tested != 4309))
        throw runtime_error("profile count");
    cout << "Target " << goal << ", profiles to search " << tested << endl;
    atomic<int> cursor{0}, finished{0};
    vector<uint64_t> nodes(workers);
    vector<int> largest(workers);
    mutex output;
    vector<thread> threads;
    for (int w = 0; w < workers; ++w) threads.emplace_back([&,w] {
        Search search;
        for (;;) {
            int i = cursor.fetch_add(1);
            if (i >= tested) break;
            if (search.check(jobs[i])) {
                lock_guard<mutex> lock(output);
                cerr << "Unresolved profile " << jobs[i] << endl;
                throw runtime_error("unresolved profile");
            }
            int done = ++finished;
            if (done % 200 == 0) {
                lock_guard<mutex> lock(output);
                cout << "Checked " << done << " profiles" << endl;
            }
        }
        nodes[w] = search.calls;
        largest[w] = search.max_candidates;
    });
    for (auto& worker: threads) worker.join();
    if (finished != tested) throw runtime_error("incomplete search");
    for (int i = 0; i <= 14; ++i)
        if (counts[i]) cout << "Size " << i << ", " << counts[i] << " tested\n";
    cout << "Profiles " << canonical << ", rank exclusions " << canonical - tested
         << ", search exclusions " << tested << ", nodes "
         << accumulate(nodes.begin(), nodes.end(), uint64_t(0))
         << ", largest candidate list " << *max_element(largest.begin(), largest.end()) << endl;
}
