// Target 107 on [15] with empty total intersection and a member of size at least 10.
// Adapted from problem272/core.cpp. See README.md for the partition and centre bounds.
// Usage: large FIRST LAST LIMIT OUTPUT reverse
#include <algorithm>
#include <array>
#include <bit>
#include <charconv>
#include <chrono>
#include <cstdint>
#include <ctime>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <tuple>
#include <vector>
using namespace std;

using Word = uint64_t;
#ifndef ORDER
#define ORDER 15
#endif
constexpr int MAX_N = ORDER;
static_assert(ORDER == 15);
constexpr int ROOTS = 4944;
int reflected(int x) {
    int out = 0;
    for (int i = 0; i < ORDER; ++i)
        out = out * 2 + ((x >> i) & 1);
    return out;
}
constexpr int MAX_V = (1 << MAX_N) - 1;
constexpr int MAX_W = (MAX_V + 63) / 64;
using Bits = array<Word, MAX_W>;

bool progression(unsigned m) {
    if (!m)
        return false;
    int pos = countr_zero(m);
    m &= m - 1;
    if (!m)
        return true;
    const int step = countr_zero(m) - pos;
    while (m) {
        pos += step;
        if (pos != countr_zero(m))
            return false;
        m &= m - 1;
    }
    return true;
}
void insert_bit(Bits &b, int i) { b[i / 64] |= Word(1) << (i % 64); }
void erase_bit(Bits &b, int i) { b[i / 64] &= ~(Word(1) << (i % 64)); }
int next_bit(const Bits &b, int start, int words) {
    for (int j = start; j < words; ++j)
        if (b[j])
            return 64 * j + countr_zero(b[j]);
    return -1;
}

struct Search {
    int N;
    vector<int> mask;
    vector<Bits> adj;
    vector<int> chosen;
    vector<int> local;
    vector<Bits> small;
    uint64_t calls = 0, color_cuts = 0, count_cuts = 0;
    clock_t started = clock();
    int seconds;
    bool stopped = false;
    // plain: color branching only. avoid: allow a point-avoider branch.
    // reverse: as avoid, but reverse ties in local peeling.
    string mode;
    ofstream proof;
    vector<int> roots, rankof;
    Search(int sec, const string &path, const string &strategy)
        : N(MAX_V), mask(N), adj(N), seconds(sec), mode(strategy), proof(path, ios::binary),
          rankof(N + 1, ROOTS) {
        proof.exceptions(ios::badbit | ios::failbit);
        local.resize(N);
        small.resize(N);
        vector<int> ok(N + 1), degree(N + 1);
        for (int m = 1; m <= N; ++m) {
            mask[m - 1] = m;
            ok[m] = progression(m);
        }
        vector<int> sevens;
        for (int t = 1; t <= N; ++t)
            if (ok[t] && popcount(unsigned(t)) == 7)
                sevens.push_back(t);
        for (int m = 1; m <= N; ++m) {
            for (int t : sevens)
                if (popcount(unsigned(m)) >= 10 && (m & t) == t) {
                    roots.push_back(m);
                    break;
                }
        }
        auto by_size = [](unsigned x, unsigned y) {
            return pair(-popcount(x), x) < pair(-popcount(y), y);
        };
        sort(roots.begin(), roots.end(), by_size);
        if(roots.size()!=1340) throw runtime_error("covered root count");
        vector<bool> seen(N+1);
        for(int m: roots) seen[m]=true;
        for(int size=15;size>=10;--size)
            for(int m=1;m<=N;++m) if(!seen[m] && popcount(unsigned(m))==size) roots.push_back(m);
        if (roots.size() != ROOTS)
            throw runtime_error("root count");
        for (int i = 0; i < ROOTS; ++i)
            rankof[roots[i]] = i;
        for (int i = 1; i <= N; ++i)
            for (int j = 1; j <= N; ++j)
                degree[i] += i != j && ok[i & j];
        // Global minimum-degree peeling supplies a tie-break only.
        // The root order above is independent of these indices.
        auto key = [&](unsigned m) { return tuple(degree[m], -popcount(m), m); };
        for (int i = N - 1; i >= 0; --i) {
            int best = i;
            for (int j = 0; j < i; ++j)
                if (key(mask[j]) < key(mask[best]))
                    best = j;
            swap(mask[best], mask[i]);
            for (int j = 0; j < i; ++j)
                degree[mask[j]] -= ok[mask[i] & mask[j]];
        }
        for (int i = 0; i < N; ++i)
            for (int j = 0; j < N; ++j)
                if (i != j && ok[mask[i] & mask[j]])
                    insert_bit(adj[i], j);
    }
    bool timeout() { return seconds > 0 && clock() - started >= clock_t(seconds) * CLOCKS_PER_SEC; }
    array<Bits, ORDER> miss{};
    uint64_t stars = 0;
    bool extend(Bits &candidates, int words, int need, unsigned common) {
        ++calls;
        if (need <= 0) {
            if (!common)
                return true;
            proof.put(3);
            ++stars;
            return false;
        }
        if ((calls & 4095) == 0 && timeout()) {
            stopped = true;
            return false;
        }
        while (words && !candidates[words - 1])
            --words;
        int count = 0;
        for (int j = 0; j < words; ++j)
            count += popcount(candidates[j]);
        if (count < need) {
            proof.put(0);
            ++count_cuts;
            return false;
        }
        // Every point still common must be avoided by a future member.
        int pick = -1, shortest = count + 1;
        for (unsigned w = common; w; w &= w - 1) {
            auto &avoid = miss[countr_zero(w)];
            int available = 0;
            for (int j = 0; j < words; ++j)
                available += popcount(avoid[j] & candidates[j]);
            if (!available) {
                proof.put(3);
                ++stars;
                return false;
            }
            if (available < shortest) {
                shortest = available;
                pick = countr_zero(w);
            }
        }
        // Cover as many vertices as possible with need-1 independent
        // classes. Any clique of size need includes an uncovered vertex.
        Bits left, pool;
        copy_n(candidates.data(), words, left.data());
        int first = 0;
        for (int c = 1; c < need; ++c) {
            while (first < words && !left[first])
                ++first;
            if (first == words) {
                proof.put(1);
                ++color_cuts;
                return false;
            }
            copy(left.data() + first, left.data() + words, pool.data() + first);
            int i = first;
            while (true) {
                int v = next_bit(pool, i, words);
                if (v == -1)
                    break;
                i = v / 64;
                erase_bit(left, v);
                erase_bit(pool, v);
                for (int j = i; j < words; ++j)
                    pool[j] &= ~small[v][j];
            }
        }
        while (first < words && !left[first])
            ++first;
        if (first == words) {
            proof.put(1);
            ++color_cuts;
            return false;
        }
        // A nonstarred family contains no singleton. For a point x, assume
        // all future members contain x. Let q chosen members avoid x, with
        // intersection I (all other points when q=0). A pair {x,y} requires
        // y in I. The fixed-centre theorem applied after adjoining {x} and
        // every missing pair through x allows at most C(14,2)+floor(r/2)
        // members of size >=3 through x, where r is the shorter side.
        // Thus q + |I| + 91 + floor(r/2) < 107 forces another omission.
        // The first 392 roots were generated before adding the omission bound.
        if (rankof[chosen.front()] >= 392) for(int p=0; p<ORDER; ++p) if (!(common & (1u<<p))) {
            int omitted=0, shared=MAX_V^(1<<p);
            int cap=107-91-min(p,14-p)/2;
            for(int m:chosen) if (!(m & (1<<p))) {
                shared &= m;
                if (++omitted>=cap) break;
            }
            if(omitted+popcount(unsigned(shared))>=cap) continue;
            int available=0;
            for(int j=0;j<words;++j) available+=popcount(miss[p][j]&candidates[j]);
            if(available==0) { proof.put(4+ORDER+p); ++stars; return false; }
            if(available<shortest) { shortest=available; pick=p; }
        }
        if (mode != "plain" && pick >= 0 && shortest <= 100) {
            proof.put(4 + pick + ((common & (1u<<pick))?0:ORDER));
            first=0;
            for(int j=0;j<words;++j) left[j]=candidates[j]&miss[pick][j];
        } else proof.put(2);
        int i = words - 1;
        while (true) {
            while (i >= first && !left[i])
                --i;
            if (i < first)
                break;
            int v = i * 64 + 63 - countl_zero(left[i]);
            erase_bit(left, v);
            erase_bit(candidates, v);
            Bits next;
            for (int j = 0; j < words; ++j)
                next[j] = candidates[j] & small[v][j];
            chosen.push_back(mask[local[v]]);
            if (extend(next, words, need - 1, common & mask[local[v]]))
                return true;
            if (stopped)
                return false;
            chosen.pop_back();
        }
        return false;
    }
    bool root(int rank, int goal) {
        int v = int(find(mask.begin(), mask.end(), roots[rank]) - mask.begin());
        chosen = {mask[v]};
        int t = 0;
        Bits P{};
        for (int j = 0; j < N; ++j) {
            int m = mask[j];
            if (rankof[m] > rank && rankof[reflected(m)] >= rank && popcount(unsigned(m)) >= 2 &&
                (adj[v][j / 64] >> (j % 64) & 1)) {
                local[t] = j;
                insert_bit(P, t++);
            }
        }
        // Reorder only inside this root, highest peeling rank first in
        // the coloring. The verifier checks the permutation directly.
        auto tie_key = [&](int i) { return mode == "reverse" ? -local[i] : local[i]; };
        vector<int> deg(N);
        for (int i = 0; i < t; ++i) {
            auto &row = adj[local[i]];
            for (int j = 0; j < t; ++j)
                deg[local[i]] += (row[local[j] / 64] >> (local[j] % 64)) & 1;
        }
        for (int i = t - 1; i >= 0; --i) {
            int b = i;
            for (int j = 0; j < i; ++j)
                if (pair(deg[local[j]], tie_key(j)) < pair(deg[local[b]], tie_key(b)))
                    b = j;
            swap(local[i], local[b]);
            auto &row = adj[local[i]];
            for (int j = 0; j < i; ++j)
                deg[local[j]] -= (row[local[j] / 64] >> (local[j] % 64)) & 1;
        }
        for (int i = 0; i < t; ++i) {
            int m = mask[local[i]];
            proof.put(m & 255);
            proof.put(m >> 8);
        }
        int words = (t + 63) / 64;
        for (int i = 0; i < t; ++i) {
            fill_n(small[i].data(), words, 0);
            const auto &row = adj[local[i]];
            for (int j = 0; j < t; ++j)
                small[i][j / 64] |= ((row[local[j] / 64] >> (local[j] % 64)) & 1) << (j % 64);
        }
        miss = {};
        for (int i = 0; i < t; ++i)
            for (int j = 0; j < ORDER; ++j)
                if (!(mask[local[i]] >> j & 1))
                    insert_bit(miss[j], i);
        return extend(P, words, goal - 1, roots[rank]);
    }
};

int number(const string &s, int low, int high) {
    int i;
    auto r = from_chars(s.data(), s.data() + s.size(), i);
    if (r.ec != errc{} || r.ptr != s.data() + s.size() || i < low || i > high)
        throw invalid_argument(s);
    return i;
}

int main(int argc, char **argv) try {
    if (argc != 6)
        throw invalid_argument("argument count");
    const int n = ORDER, goal = n * (n - 1) / 2 + 2;
    int lo = number(argv[1], 0, ROOTS - 1), hi = number(argv[2], lo, ROOTS - 1),
        sec = number(argv[3], 0, 1000000);
    const auto t0 = chrono::steady_clock::now();
    const string mode = argv[5];
    if (mode != "plain" && mode != "avoid" && mode != "reverse")
        throw invalid_argument(mode);
    Search s(sec, argv[4], mode);
    cout << unitbuf;
    cout << "n=" << n << " k=" << goal << " ranks=" << lo << ".." << hi << " mode=" << mode
         << " cpu_limit=" << sec << "s threads=1 deterministic\n";
    int rank = lo;
    bool found = false;
    for (; rank <= hi; ++rank) {
        if (s.timeout()) {
            s.stopped = true;
            break;
        }
        int mask = s.roots[rank];
        if (s.rankof[reflected(mask)] < rank) {
            cout << rank << " " << mask << " 0 reflected\n";
            continue;
        }
        auto calls0 = s.calls;
        found = s.root(rank, goal);
        cout << rank << " " << mask << " " << s.calls - calls0 << " "
             << (found       ? "found"
                 : s.stopped ? "incomplete"
                             : "excluded")
             << "\n";
        if (found || s.stopped)
            break;
    }
    s.proof.close();
    if (found) {
        cout << "witness";
        for (int m : s.chosen)
            cout << ' ' << m;
        cout << "\n";
    }
    if (rank > lo)
        cout << "canonical_excluded=" << lo << ".." << rank - 1 << "\n";
    if (s.stopped)
        cout << "incomplete=" << rank << ".." << hi << "\n";
    cout << "calls=" << s.calls << " count_cuts=" << s.count_cuts << " color_cuts=" << s.color_cuts
         << " star_cuts=" << s.stars << " cpu_s=" << double(clock() - s.started) / CLOCKS_PER_SEC
         << " elapsed_s=" << chrono::duration<double>(chrono::steady_clock::now() - t0).count()
         << "\n";
    return s.stopped ? 2 : found ? 3 : 0;
} catch (const exception &e) {
    cerr << "invalid " << e.what()
         << ". Usage: core first_rank last_rank cpu_seconds file plain|avoid|reverse\n";
    return 1;
}
