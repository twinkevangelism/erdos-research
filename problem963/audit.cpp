#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <vector>

#ifdef AUDIT72
constexpr int width = 36;
#else
constexpr int width = 32;
#endif
using Mask = std::uint64_t;
constexpr Mask universe = (Mask{1} << width) - 1;

// Colexicographic rank of a sorted k-subset is sum_i C(x_i, i+1).
// Only prefixes of size at most five are used as keys.
constexpr auto choose = [] {
    std::array<std::array<std::uint32_t, 6>, width + 1> c{};
    c[0][0] = 1;
    for (int n = 1; n <= width; ++n) {
        c[n][0] = 1;
        for (int k = 1; k <= 5; ++k) {
            c[n][k] = c[n-1][k] + c[n-1][k-1];
        }
    }
    return c;
}();

bool distinct_sums(const std::array<int, 6>& values, int count) {
    std::array<int, 64> sums{};
    std::array<bool, 12 * width + 1> seen{};
    seen[0] = true;
    for (int index = 0; index < count; ++index) {
        const int length = 1 << index;
        for (int subset = 0; subset < length; ++subset) {
            const int sum = sums[subset] + values[index];
            if (seen[sum]) {
                return false;
            }
            seen[sum] = true;
            sums[length + subset] = sum;
        }
    }
    return true;
}

bool contains_clique(const std::array<Mask, width>& neighbors, Mask pool, int left) {
    if (left == 0) {
        return true;
    }
    while (std::popcount(pool) >= left) {
        int next = std::countr_zero(pool);
        pool &= pool - 1;
        if (contains_clique(neighbors, pool & neighbors[next], left - 1)) {
            return true;
        }
    }
    return false;
}

bool completes_dissociated_six(const std::array<int, 25>& selected,
                              int count, int start, int depth,
                              std::array<int, 6>& values) {
    if (depth == 5) {
        return distinct_sums(values, 6);
    }
    for (int index = start; index <= count - (5 - depth); ++index) {
        values[depth] = selected[index];
        if (completes_dissociated_six(selected, count, index + 1, depth + 1, values)) {
            return true;
        }
    }
    return false;
}

bool extend_to_25(const std::array<Mask, width>& neighbors, Mask pool,
                  int count, std::array<int, 25>& selected) {
    if (count == 25) {
        return true;
    }
    while (std::popcount(pool) >= 25 - count) {
        const int next = std::countr_zero(pool);
        pool &= pool - 1;
        const Mask rest = pool & neighbors[next];
        if (!contains_clique(neighbors, rest, 24 - count)) {
            continue;
        }
        std::array<int, 6> group{};
        group[5] = 2 * next + 1;
        if (!completes_dissociated_six(selected, count, 0, 0, group)) {
            selected[count] = group[5];
            if (extend_to_25(neighbors, rest, count + 1, selected)) {
                return true;
            }
        }
    }
    return false;
}

bool pair_constraints_allow_25(const std::array<int, width>& evens, int count, std::uint64_t& witnesses) {
    const int target = 25 - count;
    std::array<Mask, width> neighbors{};
    for (int x = 0; x < width; ++x) {
        neighbors[x] = universe & ((~Mask{1}) << x);
    }
    for (int a = 0; a < count - 3; ++a) {
        for (int b = a+1; b < count - 2; ++b) {
            for (int c = b+1; c < count - 1; ++c) {
                for (int d = c+1; d < count; ++d) {
                    std::array<int, 6> values{
                        2 * (evens[a]+1), 2 * (evens[b]+1), 2 * (evens[c]+1), 2 * (evens[d]+1)};
                    if (!distinct_sums(values, 4)) {
                        continue;
                    }
                    for (int x = 0; x < width; ++x) {
                        values[4] = 2*x+1;
                        for (Mask options = neighbors[x]; options; options &= options - 1) {
                            int y = std::countr_zero(options);
                            values[5] = 2*y+1;
                            if (distinct_sums(values, 6)) {
                                neighbors[x] &= ~(Mask{1} << y);
                            }
                        }
                    }
                    if (!contains_clique(neighbors, universe, target)) {
                        return false;
                    }
                }
            }
        }
    }
    std::array<int, 25> selected{};
    for (int index = 0; index < count; ++index) {
        selected[index] = 2 * (evens[index] + 1);
    }
    if (extend_to_25(neighbors, universe, count, selected)) {
        ++witnesses;
        std::cout << "witness values";
        for (int value : selected) {
            std::cout << ' ' << value;
        }
        std::cout << '\n';
    }
    return true;
}

class Enumerator {
public:
    Enumerator(int forbidden, bool odd)
        : forbidden_(forbidden), odd_(odd),
          blocked_(choose[width].at(forbidden - 1)) {
        prepare(0, 0, 0);
    }

    std::uint64_t count(int target) {
        found_ = 0;
        pairs_allow = 0;
        witnesses = 0;
        enumerate(universe, 0, target);
        return found_;
    }

    std::uint64_t pairs_allow = 0;
    std::uint64_t witnesses = 0;

private:
    void prepare(int depth, std::uint32_t earlier, int lower) {
        for (int value = lower; value <= width - forbidden_ + depth; ++value) {
            prefix_[depth] = value;
            if (depth == forbidden_ - 1) {
                std::array<int, 6> values{};
                for (int index = 0; index < forbidden_; ++index) {
                    values[index] = 2 * (prefix_[index] + 1) - odd_;
                }
                if (distinct_sums(values, forbidden_)) {
                    blocked_.at(earlier) |= Mask{1} << value;
                }
            } else {
                prepare(depth + 1, earlier + choose.at(value).at(depth + 1), value + 1);
            }
        }
    }

    Mask new_conflicts(int count, int next, int left, int start, std::uint32_t key) {
        if (left == 0) {
            return blocked_.at(key + choose.at(next).at(forbidden_ - 1));
        }
        Mask blocked = 0;
        for (int j = start; j <= count - left; ++j) {
            blocked |= new_conflicts(count, next, left - 1, j + 1,
                                     key + choose.at(prefix_[j]).at(forbidden_ - 1 - left));
        }
        return blocked;
    }

    void enumerate(Mask pool, int count, int left) {
        if (left == 0) {
            ++found_;
            if (!odd_ && count >= 11 && pair_constraints_allow_25(prefix_, count, witnesses)) {
                ++pairs_allow;
            }
            return;
        }
        while (std::popcount(pool) >= left) {
            const int next = std::countr_zero(pool);
            pool &= pool - 1;
            const Mask violations = count < forbidden_ - 2
                ? 0 : new_conflicts(count, next, forbidden_ - 2, 0, 0);
            prefix_[count] = next;
            enumerate(pool & ~violations, count + 1, left - 1);
        }
    }

    int forbidden_;
    bool odd_;
    std::vector<Mask> blocked_;
    std::array<int, width> prefix_{};
    std::uint64_t found_ = 0;
};

int main() {
    // Reference totals from audit.log and audit72.log. The number surviving the pair
    // filter is checked separately from the number of actual 25-sets.
    struct Reference {
        int size;
        std::uint64_t count;
        std::uint64_t pairs;
    };
#ifdef AUDIT72
    constexpr Reference expected[] = {{14, 0, 0}, {13, 2, 1}, {12, 59, 22}, {11, 3240, 148}};
#else
    constexpr Reference expected[] = {{14, 0, 0}, {13, 2, 1}, {12, 56, 21}, {11, 2264, 145}};
#endif
    bool mismatch = false;
    bool witness = false;
    std::cout << std::unitbuf;
    Enumerator evens(5, false);
    for (const auto& [size, expected_count, expected_pairs] : expected) {
        const auto count = evens.count(size);
        std::cout << "even size=" << size << " count=" << count
                  << " compatible with odd pairs=" << evens.pairs_allow
                  << " mixed witnesses=" << evens.witnesses << '\n';
        if (count != expected_count || evens.pairs_allow != expected_pairs) {
            mismatch = true;
        }
        if (evens.witnesses != 0) {
            witness = true;
        }
    }
    Enumerator odds(6, true);
    const auto odd_count = odds.count(15);
    std::cout << "odd size=15 count=" << odd_count << '\n';

    // Match parity.cpp's exit codes. This sequential audit has no timeout.
    if (witness) {
        std::cout << "final target=25 result=witness\n";
        return 3;
    }
    if (mismatch || odd_count != 0) {
        std::cout << "final target=25 result=reference_mismatch\n";
        return 1;
    }
    std::cout << "final target=25 result=excluded\n";
    return 0;
}
