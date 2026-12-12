// Direct colouring check for two disjoint transversal pairs. C++20.
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>

constexpr int limit = 13;
constexpr int size_limit = 1 << limit;
using Bits = std::array<std::uint64_t, size_limit/64>;
Bits neighbours[size_limit];

void add(Bits &s, int v) {
    s[v/64] |= std::uint64_t{1} << (v%64);
}

void build_graph(int n) {
    bool ap[size_limit] = {};
    for (int i=0; i<n; ++i) for (int d=1; d<=n; ++d) {
        int mask=0;
        for (int j=i; j<n; j+=d) {
            mask |= 1<<j;
            ap[mask]=true;
        }
    }
    for (int s=0; s<(1<<n); ++s) {
        neighbours[s].fill(0);
        for (int t=0; t<(1<<n); ++t)
            if (s!=t && ap[s&t]) add(neighbours[s],t);
    }
}

bool check(int n, int a, int b, int c, int d) {
    const int first_pair=(1<<a)|(1<<b), second_pair=(1<<c)|(1<<d);
    Bits rest{};
    for (int s=0; s<(1<<n); ++s)
        if ((s&first_pair) && (s&second_pair)) add(rest,s);

    const int words=((1<<n)+63)/64, cap=1+n*(n-1)/2;
    int first=0;
    for (int colour=0; colour<cap; ++colour) {
        // Greedily build one independent class in increasing mask order.
        Bits allowed=rest;
        for (int w=first; w<words; ++w) while (allowed[w]) {
            int v=64*w+std::countr_zero(allowed[w]);
            rest[w] ^= std::uint64_t{1} << (v%64);
            allowed[w] &= allowed[w]-1;
            for (int j=w; j<words; ++j) allowed[j] &= ~neighbours[v][j];
        }
        while (first<words && !rest[first]) ++first;
        if (first==words) return true;
    }
    std::cerr << "Colour bound failed at " << n << " for "
              << a << ' ' << b << " and " << c << ' ' << d << '\n';
    return false;
}

int main() {
    for (int n=4; n<=limit; ++n) {
        build_graph(n);
        int cases=0;
        for (int a=0; a<n; ++a) for (int b=a+1; b<n; ++b)
            for (int c=b+1; c<n; ++c) for (int d=c+1; d<n; ++d) {
                if (!check(n,a,b,c,d) || !check(n,a,c,b,d) ||
                    !check(n,a,d,b,c)) return 1;
                cases+=3;
            }
        std::cout << n << " pairs of transversals checked " << cases << std::endl;
    }
}
