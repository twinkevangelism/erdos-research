// Replay a certificate excluding 80 compatible subsets of [13], all of
// size >=3, with some member containing an arithmetic progression of length 7.
// --nonstar instead excludes such families with all sizes >=2 AND empty
// total intersection. This flag enables common-point leaves and branching
// on all available members avoiding a specified common point (tag 4+p).
// --order14 --nonstar instead excludes 93 such members of [14], using
// reflection to reduce the 752 possible roots to 380 cases.
//
// g++ -O3 -march=native -std=c++20 replay.cpp -o replay
// ./replay [--nonstar] FILE              # all 300 order-13 roots
// ./replay --nonstar --order14 FILE      # all 752 order-14 roots
// Optionally append FIRST LAST for an inclusive, zero-based raw root range.
//
// FILE contains records for the indicated roots in increasing order,
// omitting reflected roots entirely in order 14.
// Each record starts with a permutation of this root's later neighbors
// (little-endian uint16 masks), then one byte for each node in preorder.
// The root range is determined by the command line, never by the file.

#include <algorithm>
#include <array>
#include <bit>
#include <charconv>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <string_view>
#include <vector>

namespace {
constexpr int MaxN = 14, Limit = 1 << MaxN;
using Word = std::uint64_t;
using Bits = std::array<Word, (Limit + 63) / 64>;

bool is_ap(int m) {
    if (m == 0) return false;
    int previous = 0, step = 0;
    for (int i = 1; i <= MaxN; ++i) {
        if ((m & (1 << (i - 1))) == 0) continue;
        if (previous != 0) {
            if (step != 0 && step != i - previous) return false;
            step = i - previous;
        }
        previous = i;
    }
    return true;
}

struct Universe {
    const int n, limit, roots, target;
    std::array<bool, Limit> ap{};
    std::array<int, Limit> reflection{};
    std::vector<int> anchors;
    std::array<int, Limit> rank{};

    explicit Universe(bool order14)
        : n(order14 ? 14 : 13), limit(1 << n), roots(order14 ? 752 : 300),
          target(order14 ? 93 : 80) {
        std::vector<int> sevens;
        for (int m = 1; m < limit; ++m) {
            ap[m] = is_ap(m);
            if (order14) {
                for (int i = 0; i < n; ++i)
                    if (m & (1 << i)) reflection[m] |= 1 << (n - 1 - i);
            } else {
                reflection[m] = m;  // no symmetry pruning at order 13
            }
            if (ap[m] && std::popcount(unsigned(m)) == 7) sevens.push_back(m);
        }
        for (int m = 1; m < limit; ++m) {
            for (int s : sevens) {
                if ((m & s) == s) {
                    anchors.push_back(m);
                    break;
                }
            }
        }
        if (sevens.size() != (order14 ? 10u : 8u) || int(anchors.size()) != roots)
            throw std::runtime_error("unexpected 7-AP or root count");
        std::sort(anchors.begin(), anchors.end(), [](unsigned x, unsigned y) {
            int a = std::popcount(x), b = std::popcount(y);
            return a != b ? a > b : x < y;
        });
        rank.fill(roots);  // all non-anchors have rank after every anchor
        for (int i = 0; i < roots; ++i) rank[anchors[i]] = i;
        int skipped = 0;
        for (int i = 0; i < roots; ++i) skipped += skip(i);
        if (skipped != (order14 ? 372 : 0))
            throw std::runtime_error("unexpected reflection count");
    }

    // At order 14 choose the orientation whose earliest anchor has the
    // smaller rank. Reflection preserves the AP and intersection tests.
    // The chosen anchor cannot reflect to an earlier one. Likewise no
    // member of its extension may reflect to an earlier anchor. Equality
    // here IS allowed, since the reflected anchor itself can be a member.
    bool skip(int root) const {
        return rank[reflection[anchors[root]]] < root;
    }
    std::vector<int> candidates(int root, bool nonstar) const {
        std::vector<int> v;
        for (int m = 1; m < limit; ++m) {
            if (std::popcount(unsigned(m)) >= (nonstar ? 2 : 3) && rank[m] > root
                && rank[reflection[m]] >= root && ap[m & anchors[root]])
                v.push_back(m);
        }
        return v;
    }
};

struct Trace {
    std::ifstream in;
    std::uint64_t bytes = 0;
    std::array<std::uint64_t, 4> counts{};
    int root = -1;

    explicit Trace(const char* path) : in(path, std::ios::binary) {
        if (!in) throw std::runtime_error("cannot open proof file");
    }
    [[noreturn]] void reject(const std::string& reason) const {
        throw std::runtime_error("after " + std::to_string(bytes) + " bytes, " +
            (root < 0 ? "header" : "root " + std::to_string(root)) + ": " + reason);
    }
    int byte() {
        int c = in.get();
        if (c == std::char_traits<char>::eof())
            reject(in.bad() ? "read failure" : "unexpected EOF");
        ++bytes;
        return c;
    }
    void read_order(std::vector<int>& candidates) {
        // The size comes from the independently constructed candidate set.
        // Exactly that many distinct entries from the set make a permutation.
        std::array<bool, Limit> unused{};
        for (int v : candidates) unused[v] = true;
        for (int& v : candidates) {
            int low = byte();
            v = low + 256 * byte();
            if (v >= Limit || !unused[v])
                reject("invalid candidate permutation entry " + std::to_string(v));
            unused[v] = false;
        }
    }
    void require_end() {
        if (in.get() != std::char_traits<char>::eof()) reject("trailing data");
        if (in.bad() || !in.eof()) reject("read failure at end of proof");
    }
};

class Replay {
    Trace& trace;
    const std::vector<int>& masks;
    bool nonstar;
    int n, size, words;
    std::vector<Word> adjacency, avoid;

    const Word* row(int v) const { return adjacency.data() + v * words; }

    // Remove at most need-1 independent color classes from a copy of pool.
    // In each class, take the least eligible vertex, delete it from the
    // uncolored set and exclude all its neighbors from this class.
    void color(const Word* pool, int need, Word* left, Word* eligible) const {
        std::copy_n(pool, words, left);
        int start = 0;
        for (int k = 1; k < need; ++k) {
            while (start < words && left[start] == 0) ++start;
            if (start == words) break;
            std::copy(left + start, left + words, eligible + start);
            for (int j = start; j < words; ++j) {
                Word bits = eligible[j];
                while (bits) {
                    int v = 64 * j + std::countr_zero(bits);
                    const Word* neighbors = row(v);
                    left[j] &= ~(bits & -bits);
                    bits = (bits & (bits - 1)) & ~neighbors[j];
                    for (int t = j + 1; t < words; ++t)
                        eligible[t] &= ~neighbors[t];
                }
            }
        }
    }

    // Verify no clique on need vertices in pool can complete a target
    // family. In nonstar mode common tracks the intersection so far.
    // The call owns its pool and deletes vertices as branches are discharged.
    void visit(Word* pool, int need, int common) {
        if (need < 0) trace.reject("negative number of missing members");
        int tag = trace.byte();
        if (tag >= (nonstar ? 4 + n : 3))
            trace.reject("unknown node type " + std::to_string(tag));
        ++trace.counts[tag >= 4 ? 2 : tag];  // count both kinds of branches
        if (tag == 3) {
            // The chosen members intersect in common. If more members
            // are needed, exhibit a point also in every available member.
            // At need=0 the chosen members alone determine the result.
            if (need > 0) {
                for (int j = 0; j < words && common; ++j) {
                    for (Word bits = pool[j]; bits; bits &= bits - 1) {
                        int v = 64 * j + std::countr_zero(bits);
                        common &= masks[v];
                    }
                }
            }
            if (!common) trace.reject("false common-point leaf");
            return;
        }
        if (need == 0) trace.reject("target size reached without common-point leaf");
        if (tag == 0) {
            int count = 0;
            for (int j = 0; j < words; ++j) count += std::popcount(pool[j]);
            if (count >= need) trace.reject("false cardinality bound");
            return;
        }

        Bits left, work;
        if (tag >= 4) {
            // Any completion with empty intersection must include a
            // member avoiding this point shared by all chosen members.
            int p = tag - 4;
            if (!(common & (1 << p))) trace.reject("branch point not shared");
            for (int j = 0; j < words; ++j) left[j] = pool[j] & avoid[p * words + j];
        } else {
            color(pool, need, left.data(), work.data());
        }
        bool empty = true;
        for (int j = 0; j < words; ++j) {
            if (left[j] != 0) { empty = false; break; }
        }
        if (tag == 1) {
            if (!empty) trace.reject("false coloring bound");
            return;
        }
        if (empty) trace.reject("branch without leftover vertices");

        // Every target completion must use a vertex of left (a point
        // avoider or an uncolored vertex). Partition by the highest-index
        // such vertex. All vertices outside left remain available.
        for (int j = words - 1; j >= 0; --j) {
            while (left[j]) {
                int bit = 63 - std::countl_zero(left[j]);
                int v = 64 * j + bit;
                left[j] &= ~(Word{1} << bit);
                pool[j] &= ~(Word{1} << bit);
                const Word* neighbors = row(v);
                for (int t = 0; t < words; ++t) work[t] = pool[t] & neighbors[t];
                visit(work.data(), need - 1, common & masks[v]);
            }
        }
    }

public:
    Replay(Trace& input, const Universe& u, const std::vector<int>& v,
           bool require_empty_intersection)
        : trace(input), masks(v), nonstar(require_empty_intersection), n(u.n),
          size(static_cast<int>(v.size())), words((size + 63) / 64),
          adjacency(size * words, 0), avoid(nonstar ? n * words : 0, 0) {
        for (int i = 0; i < size; ++i) {
            if (nonstar) {
                for (int p = 0; p < n; ++p)
                    if (!(v[i] & (1 << p)))
                        avoid[p * words + i / 64] |= Word{1} << (i % 64);
            }
            for (int j = 0; j < i; ++j) {
                if (u.ap[v[i] & v[j]]) {
                    adjacency[i * words + j / 64] |= Word{1} << (j % 64);
                    adjacency[j * words + i / 64] |= Word{1} << (i % 64);
                }
            }
        }
    }

    void verify(int anchor, int target) {
        Bits pool{};
        for (int i = 0; i < size; ++i) pool[i / 64] |= Word{1} << (i % 64);
        visit(pool.data(), target - 1, anchor);
    }
};

int root_index(std::string_view s, int roots) {
    int r = -1;
    auto end = s.data() + s.size();
    auto result = std::from_chars(s.data(), end, r);
    if (result.ec != std::errc{} || result.ptr != end || r < 0 || r >= roots)
        throw std::runtime_error("root index must be in [0," + std::to_string(roots - 1) + "]");
    return r;
}
}  // namespace

int main(int argc, char** argv) {
    try {
        bool nonstar = false, order14 = false;
        std::vector<const char*> args;
        for (int i = 1; i < argc; ++i) {
            if (std::string_view(argv[i]) == "--nonstar") {
                if (nonstar) throw std::runtime_error("duplicate --nonstar");
                nonstar = true;
            } else if (std::string_view(argv[i]) == "--order14") {
                if (order14) throw std::runtime_error("duplicate --order14");
                order14 = true;
            } else {
                args.push_back(argv[i]);
            }
        }
        if (args.size() != 1 && args.size() != 3)
            throw std::runtime_error("usage: replay [--nonstar [--order14]] FILE [FIRST LAST]");
        if (order14 && !nonstar)
            throw std::runtime_error("--order14 requires --nonstar");
        Universe u(order14);
        int first = args.size() == 3 ? root_index(args[1], u.roots) : 0;
        int last = args.size() == 3 ? root_index(args[2], u.roots) : u.roots - 1;
        if (first > last) throw std::runtime_error("empty or reversed root range");

        Trace trace(args[0]);
        int tested = 0, reflected = 0;
        for (int root = first; root <= last; ++root) {
            if (u.skip(root)) {
                ++reflected;
                continue;
            }
            ++tested;
            trace.root = root;
            auto candidates = u.candidates(root, nonstar);
            trace.read_order(candidates);
            Replay(trace, u, candidates, nonstar).verify(u.anchors[root], u.target);
        }
        trace.require_end();
        std::cout << "verified n=" << u.n << ", target=" << u.target
                  << (nonstar ? " nonstar " : " core ")
                  << (first == 0 && last == u.roots - 1 ? "all" : "partial")
                  << " roots " << first << ".." << last
                  << " (" << tested << " tested, " << reflected << " reflected, count leaves "
                  << trace.counts[0]
                  << ", color leaves " << trace.counts[1]
                  << ", branches " << trace.counts[2]
                  << ", common-point leaves " << trace.counts[3] << ")\n";
        return 0;
    } catch (const std::exception& e) {
        std::cerr << "REJECTED: " << e.what() << '\n';
        return 1;
    }
}
