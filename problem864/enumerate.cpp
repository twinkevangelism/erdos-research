// Exhaustive audit for 1 <= N <= 16. Each line is N A s R in decimal.
// Bit a-1 encodes a. The empty set is included and Sidon sets have s = R = 0.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <iostream>

namespace {
constexpr int limit = 16;
using Mask = std::uint32_t;
using Int = std::int64_t;

constexpr Mask bit(int a) { return Mask{1} << (a - 1); }
constexpr int first(Mask a) { return std::countr_zero(a) + 1; }

// For each x, the remaining bits are precisely the available y >= x.
// Row bits have index x+y, including 2x. Within a row all sums differ.
constexpr int exceptional(Mask a) {
    std::uint64_t seen = 0, repeated = 0;
    for (; a; a &= a - 1) {
        const auto row = std::uint64_t{a} << (first(a) + 1);
        repeated |= seen & row;
        seen |= row;
    }
    if (!repeated) return 0;
    return std::has_single_bit(repeated) ? std::countr_zero(repeated) : -1;
}

constexpr Mask endpoints(Mask a, int s) {
    Mask r = 0;
    for (Mask b = a; b; b &= b - 1) {
        const int x = first(b), y = s - x;
        if (1 <= y && y <= limit && (a & bit(y))) r |= bit(x);
    }
    return r;
}

static_assert(exceptional(0) == 0 && exceptional(bit(16)) == 0);
static_assert(exceptional(11) == 0);                           // 1,2,4
static_assert(exceptional(7) == 4 && endpoints(7, 4) == 7);   // 1,2,3
static_assert(exceptional(15) == -1);                          // 1,2,3,4
static_assert(exceptional(27) == 6 && endpoints(27, 6) == 27); // 1,2,4,5
static_assert(exceptional(71) == 4 && endpoints(71, 4) == 7); // 1,2,3,7

// Sign of p + q sqrt(2). Only opposite signs require squaring.
// At these bounds all coefficients are below 10^6 in absolute value.
constexpr bool nonnegative(Int p, Int q) {
    if (p >= 0) return q >= 0 || p*p >= 2*q*q;
    return q > 0 && p*p <= 2*q*q;
}
static_assert(nonnegative(0, 0) && !nonnegative(0, -1));
static_assert(nonnegative(3, -2) && !nonnegative(-3, 2));
static_assert(nonnegative(-7, 5) && !nonnegative(7, -5));

void check(bool ok, const char* property, int n, Mask a, int d = 0, int h = 0) {
    if (ok) return;
    std::cerr << "FAIL " << property << " N=" << n << " mask=" << a
              << " d=" << d << " h=" << h << '\n';
    std::exit(EXIT_FAILURE);
}

enum Kind { unused, outside, mixed, fixed, twice, kinds };
using Counts = std::array<int, kinds>;
constexpr int pairs(int k) { return k * (k - 1) / 2; }

// A fixed pair {x,y} has x+y=s. This differs from a fixed element 2x=s.
Kind classify(int n, Mask a, int s, Mask r, int d) {
    const Mask left = a & (a >> d);
    if (!left) return unused;
    const int x = first(left), y = x + d;
    const bool rx = r & bit(x), ry = r & bit(y);
    if (std::has_single_bit(left)) {
        if (rx != ry) return mixed;
        if (!rx) return outside;
        check(x + y == s, "unpaired internal difference", n, a, d);
        return fixed;
    }
    const int z = first(left & (left - 1));
    check(std::popcount(left) == 2, "multiplicity", n, a, d);
    check(rx && ry && (r & bit(z)) && (r & bit(z+d)) &&
          x + (z+d) == s && y + z == s, "reflected pairs", n, a, d);
    return twice;
}

// Count each window directly, then reconstruct its contribution from the
// difference histogram. Store twice the moment as p + q sqrt(2).
void audit_window(int n, Mask a, Mask rmask, int h, const Counts& tri) {
    const Int r = std::popcount(rmask), u = std::popcount(a) - r;
    const Int length = n + h - 1;
    Int p = 0, q = 0, sx = 0, sy = 0;
    for (int t = 1; t <= length; ++t) {
        Int x = 0, y = 0;
        for (int b = std::max(1, t-h+1); b <= std::min(n, t); ++b) {
            if (rmask & bit(b)) ++y;
            else if (a & bit(b)) ++x;
        }
        sx += x;
        sy += y;
        p += 2*x*x + y*y;
        q += 2*x*y;
    }
    check(sx == h*u && sy == h*r, "first moment", n, a, 0, h);
    const Int cap = h*(2*u + r) + 2*h*(h-1);
    check(p == cap - 4*tri[unused] - 4*tri[mixed] - 2*tri[fixed] &&
          q == 2*tri[mixed], "deficit identity", n, a, 0, h);
    check(nonnegative(cap-p, -q), "moment cap", n, a, 0, h);
    const Int lhs = h*h*(2*u*u + r*r), rad = 2*h*h*u*r;
    check(nonnegative(length*p-lhs, length*q-rad), "Cauchy", n, a, 0, h);
    check(nonnegative(length*cap-lhs, -rad), "weighted bound", n, a, 0, h);
}

void enumerate(int n) {
    int eligible = 0, sidon = 0, centers = 0, max_k = 0, max_r = 0, windows = 0;
    Counts total{};
    const Mask end = Mask{1} << n;
    for (Mask a = 0; a < end; ++a) {
        const int s = exceptional(a);
        if (s < 0) continue;
        const Mask rmask = endpoints(a, s);
        const int k = std::popcount(a), r = std::popcount(rmask), u = k-r;
        const bool center = s && s%2 == 0 && (a & bit(s/2));
        check((s ? r >= 3 : r == 0) && r%2 == center, "endpoint count", n, a);

        Counts count{}, tri{};
        for (int h = 1; h <= n; ++h) {
            if (h > 1) ++count[classify(n, a, s, rmask, h-1)];
            // Advancing h adds one unit for each d < h, yielding weight h-d.
            for (int i = 0; i < kinds; ++i) tri[i] += count[i];
            audit_window(n, a, rmask, h, tri);
            ++windows;
        }
        const int doubled = (pairs(r) - r/2) / 2;
        const int absent = n-1 - pairs(k) + doubled;
        check(count == Counts{absent, pairs(u), u*r, r/2, doubled},
              "difference histogram", n, a);
        for (int i = 0; i < kinds; ++i) total[i] += count[i];
        ++eligible;
        sidon += s == 0;
        centers += center;
        max_k = std::max(max_k, k);
        max_r = std::max(max_r, r);
        std::cout << n << ' ' << a << ' ' << s << ' ' << rmask << '\n';
    }
    std::cerr << "N=" << n << " masks=" << end << " eligible=" << eligible
              << " sidon=" << sidon << " centers=" << centers
              << " max_k=" << max_k << " max_r=" << max_r
              << " windows=" << windows << " unused=" << total[unused]
              << " outside=" << total[outside] << " mixed=" << total[mixed]
              << " fixed=" << total[fixed] << " twice=" << total[twice] << '\n';
}
}  // namespace

int main() {
    for (int n = 1; n <= limit; ++n) enumerate(n);
    if (!std::cout.flush()) {
        std::cerr << "FAIL certificate write\n";
        return EXIT_FAILURE;
    }
}
