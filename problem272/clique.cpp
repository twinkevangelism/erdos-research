// Existence of K_k in the graph on nonempty subsets of [n] where
// distinct vertices are adjacent exactly for nonempty AP intersections.
// Single-threaded C++20. Arguments: n k first_rank last_rank cpu_seconds.
// Ranks are zero-based and inclusive. Zero seconds disables the timeout.
// Optional sixth argument "reflect" enables the second pass (symmetry,
// root-specific ordering, and descending branch indices). Then a range
// excludes only families in a canonical orientation; see SEARCH.md.
// Exit 0: a witness or the requested range excluded. Exit 2: incomplete.
#include <algorithm>
#include <array>
#include <bit>
#include <charconv>
#include <cstdint>
#include <ctime>
#include <chrono>
#include <iostream>
#include <tuple>
#include <vector>
#include <string>
#include <stdexcept>
using namespace std;

using Word = uint64_t;
constexpr int MAX_N = 13;
constexpr int MAX_V = (1 << MAX_N) - 1;
constexpr int MAX_W = (MAX_V + 63) / 64;
using Bits = array<Word, MAX_W>;

bool progression(unsigned m) {
    if (!m) return false;
    int pos = countr_zero(m);
    m &= m - 1;
    if (!m) return true;
    const int step = countr_zero(m) - pos;
    while (m) {
        pos += step;
        if (pos != countr_zero(m)) return false;
        m &= m - 1;
    }
    return true;
}
void insert_bit(Bits& b, int i) { b[i / 64] |= Word(1) << (i % 64); }
void erase_bit(Bits& b, int i) { b[i / 64] &= ~(Word(1) << (i % 64)); }
int next_bit(const Bits& b, int start, int words) {
    for (int j = start; j < words; ++j)
        if (b[j]) return 64 * j + countr_zero(b[j]);
    return -1;
}

struct Search {
    int N;
    vector<int> mask;
    vector<Bits> adj;
    vector<int> chosen;
    vector<int> local, reflected;
    bool use_reflection;
    vector<Bits> small;
    int edges = 0, later_neighbors = 0;
    uint64_t calls = 0, color_cuts = 0, count_cuts = 0;
    clock_t started = clock();
    int seconds;
    bool stopped = false;
    Search(int n, int sec, bool reflect): N((1 << n) - 1), mask(N), adj(N),
            reflected(N), use_reflection(reflect), seconds(sec) {
        local.resize(N);
        small.resize(N);
        vector<int> ok(N+1), degree(N+1);
        for (int m = 1; m <= N; ++m) {
            mask[m-1] = m;
            ok[m] = progression(m);
        }
        for (int i = 1; i <= N; ++i)
            for (int j = 1; j <= N; ++j)
                degree[i] += i != j && ok[i & j];
        // Remove a vertex of minimum remaining degree, breaking ties by
        // larger cardinality, then smaller mask. Store the order in reverse.
        auto key = [&](unsigned m) { return tuple(degree[m], -popcount(m), m); };
        for (int i = N - 1; i >= 0; --i) {
            int best = i;
            for (int j = 0; j < i; ++j)
                if (key(mask[j]) < key(mask[best])) best = j;
            swap(mask[best], mask[i]);
            edges += degree[mask[i]];
            for (int j = 0; j < i; ++j) degree[mask[j]] -= ok[mask[i] & mask[j]];
        }
        vector<int> index(N+1);
        for (int i = 0; i < N; ++i) index[mask[i]] = i;
        for (int i = 0; i < N; ++i) {
            int m = 0;
            for (int j = 0; j < n; ++j) m = 2*m + ((mask[i] >> j) & 1);
            reflected[i] = index[m];
        }
        for (int i = 0; i < N; ++i)
            for (int j = 0; j < N; ++j)
                if (i != j && ok[mask[i] & mask[j]]) insert_bit(adj[i], j);
    }
    bool timeout() const {
        return seconds > 0 && double(clock() - started) / CLOCKS_PER_SEC >= seconds;
    }
    bool extend(Bits& candidates, int words, int need) {
        if (need <= 0) return true;
        if ((++calls & 4095) == 0 && timeout()) {
            stopped = true;
            return false;
        }
        while (words && !candidates[words - 1]) --words;
        int count = 0;
        for (int j = 0; j < words; ++j) count += popcount(candidates[j]);
        if (count < need) { ++count_cuts; return false; }
        // Cover as many vertices as possible with need-1 independent
        // classes. Any clique of size need includes an uncovered vertex.
        Bits left, pool;
        copy_n(candidates.data(), words, left.data());
        int first = 0;
        for (int c = 1; c < need; ++c) {
            while (first < words && !left[first]) ++first;
            if (first == words) { ++color_cuts; return false; }
            copy(left.data()+first, left.data()+words, pool.data()+first);
            int i = first;
            while (true) {
                int v = next_bit(pool, i, words);
                if (v == -1) break;
                i = v / 64;
                erase_bit(left, v);
                erase_bit(pool, v);
                for (int j = i; j < words; ++j) pool[j] &= ~small[v][j];
            }
        }
        if (next_bit(left, first, words) == -1) { ++color_cuts; return false; }
        // Split on the first uncovered member of a putative extension.
        // Keep all colored candidates available. Exclude each branch
        // vertex from later siblings to prevent overlapping subtrees.
        int i = use_reflection ? words-1 : first;
        while (true) {
            int v;
            if (use_reflection) {
                while (i >= first && !left[i]) --i;
                if (i < first) break;
                v = 64*i + 63 - countl_zero(left[i]);
            } else {
                v = next_bit(left, i, words);
                if (v == -1) break;
                i = v / 64;
            }
            erase_bit(left, v);
            erase_bit(candidates, v);
            Bits next;
            for (int j = 0; j < words; ++j) next[j] = candidates[j] & small[v][j];
            chosen.push_back(mask[local[v]]);
            if (extend(next, words, need-1)) return true;
            if (stopped) return false;
            chosen.pop_back();
        }
        return false;
    }
    // Tie break by smaller global bit index, i.e. larger global rank.
    void reorder(int t) {
        vector<int> degree(N);
        Bits in_root{};
        for (int i = 0; i < t; ++i) insert_bit(in_root, local[i]);
        for (int i = 0; i < t; ++i) {
            int v = local[i];
            for (int j = 0; j < MAX_W; ++j)
                degree[v] += popcount(in_root[j] & adj[v][j]);
        }
        auto key = [&](int v) { return pair(degree[v], v); };
        for (int i = t-1; i >= 0; --i) {
            int b = i;
            for (int j = 0; j < i; ++j)
                if (key(local[j]) < key(local[b])) b = j;
            swap(local[i], local[b]);
            const auto& row = adj[local[i]];
            for (int j = 0; j < i; ++j) {
                int u = local[j];
                degree[u] -= (row[u / 64] >> (u % 64)) & 1;
            }
        }
    }
    bool root(int rank, int goal) {
        int v = N - 1 - rank;
        chosen = {mask[v]};
        // Keep only later neighbors (bit indices strictly below v).
        // Reindex them densely for the duration of this root.
        Bits next = adj[v];
        next[v / 64] &= (Word(1) << (v % 64)) - 1;
        int t = 0;
        Bits P{};
        for (int j = 0; j <= v/64; ++j)
            for (Word w = next[j]; w; w &= w-1) {
                int u = 64*j + countr_zero(w);
                // No reflected member may precede this root.
                if (use_reflection && reflected[u] > v) continue;
                local[t] = u;
                insert_bit(P, t++);
            }
        if (use_reflection) reorder(t);
        later_neighbors = t;
        int words = (t + 63) / 64;
        for (int i = 0; i < t; ++i) {
            fill_n(small[i].data(), words, 0);
            const auto& row = adj[local[i]];
            for (int j = 0; j < t; ++j) {
                int u = local[j];
                Word edge = (row[u / 64] >> (u % 64)) & 1;
                small[i][j / 64] |= edge << (j % 64);
            }
        }
        return extend(P, words, goal-1);
    }
};

int number(const string& s, int low, int high) {
    int i;
    auto r = from_chars(s.data(), s.data() + s.size(), i);
    if (r.ec != errc{} || r.ptr != s.data() + s.size() || i < low || i > high)
        throw invalid_argument(s);
    return i;
}

int main(int argc, char** argv) try {
    const bool reflect = argc == 7 && string(argv[6]) == "reflect";
    if (argc != 6 && !reflect) throw invalid_argument("arguments");
    const int n = number(argv[1],1,MAX_N), goal = number(argv[2],1,256);
    int lo = number(argv[3],0,(1 << n)-2), hi = number(argv[4],lo,(1 << n)-2);
    int sec = number(argv[5],0,1000000);
    cout.exceptions(ios::badbit | ios::failbit);
    const auto t0 = chrono::steady_clock::now();
    Search s(n,sec,reflect);
    cout << "n=" << n << " k=" << goal << " ranks=" << lo << ".." << hi
         << " cpu_limit=" << sec << "s threads=1 deterministic"
         << " vertices=" << s.N << " edges=" << s.edges << "\n"
         << (reflect ? "rank mask canonical_neighbors calls outcome\n" :
                       "rank mask later_degree calls outcome\n");
    int rank = lo;
    bool found = false;
    for (; rank <= hi; ++rank) {
        if (s.timeout()) { s.stopped = true; break; }
        int mask = s.mask[s.N - 1 - rank];
        int v = s.N - 1 - rank;
        if (reflect && s.reflected[v] > v) {
            cout << rank << " " << mask << " 0 0 reflected" << endl;
            continue;
        }
        auto calls0 = s.calls;
        found = s.root(rank,goal);
        cout << rank << " " << mask << " " << s.later_neighbors << " " << s.calls-calls0 << " "
             << (found ? "found" : s.stopped ? "incomplete" : "excluded") << endl;
        if (found || s.stopped) break;
    }
    if (found) {
        cout << "witness";
        for (int m: s.chosen) cout << ' ' << m;
        cout << "\n";
    }
    if (rank > lo) cout << (reflect ? "canonical_excluded=" : "excluded=") << lo << ".." << rank - 1 << "\n";
    if (s.stopped) cout << "incomplete=" << rank << ".." << hi << "\n";
    cout << "calls=" << s.calls << " count_cuts=" << s.count_cuts
         << " color_cuts=" << s.color_cuts
         << " cpu_s=" << double(clock()-s.started)/CLOCKS_PER_SEC
         << " elapsed_s=" << chrono::duration<double>(chrono::steady_clock::now()-t0).count()
         << "\n";
    cout.flush();
    return s.stopped ? 2 : 0;
} catch (const invalid_argument& e) {
    cerr << "invalid " << e.what() << ". Usage: clique n k first_rank last_rank cpu_seconds [reflect]\n";
    return 1;
}
