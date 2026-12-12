/*
Erdos 272. For n=3,...,14, exclude a nonstarred family larger than
1 + binom(n,2) containing A = [n] minus x. Points are numbered 0,...,n-1.
It suffices to retain A and exactly 1 + binom(n,2) other members.
First keep a member omitting each point of A, then pad to the target.
A singleton cannot occur. All other members have nonempty AP trace on A.
*/
#include <algorithm>
#include <bit>
#include <cstdint>
#include <iostream>
#include <vector>

using Set = unsigned;
using List = std::vector<Set>;

bool ap(Set s) {
    if (!s) return false;
    int previous=-1, step=0;
    for (int i=0;s;++i,s>>=1) if (s&1) {
        if (previous>=0) {
            if (step && i-previous!=step) return false;
            step=i-previous;
        }
        previous=i;
    }
    return true;
}

std::uint64_t nodes=0;
std::vector<bool> valid;

bool search(List candidates, int need, Set common) {
    ++nodes;
    if (need==0) return common==0;
    if (int(candidates.size())<need) return false;
    Set forced=common;
    for (Set s:candidates) forced &= s;
    if (forced) return false;

    // Greedily partition into color classes of incompatible members.
    // Every prefix of order uses at most the color of its last vertex.
    List order;
    std::vector<int> bound;
    int colors=0;
    while (!candidates.empty()) {
        ++colors;
        List color, rest;
        for (Set s:candidates) {
            bool conflict=false;
            for (Set t:color) if (valid[s&t]) {conflict=true;break;}
            if (conflict) rest.push_back(s);
            else {color.push_back(s);order.push_back(s);bound.push_back(colors);}
        }
        candidates.swap(rest);
    }
    // Split cliques by their last vertex in this order.
    for (int i=int(order.size())-1; i>=0 && bound[i]>=need; --i) {
        List next;
        for (int j=0;j<i;++j) if (valid[order[i]&order[j]]) next.push_back(order[j]);
        if (search(next,need-1,common&order[i])) return true;
    }
    return false;
}

int main() {
    for (int n=3;n<=14;++n) {
        Set full=(1u<<n)-1;
        valid.resize(full+1);
        for (Set s=0;s<=full;++s) valid[s]=ap(s);
        nodes=0;
        for (int x=0;2*x<n;++x) {
            Set A=full^(1u<<x);
            List candidates;
            for (Set s=1;s<=full;++s)
                if (s!=A && std::popcount(s)>=2 && valid[s&A]) candidates.push_back(s);
            std::sort(candidates.begin(),candidates.end(),[](Set s,Set t) {
                if (std::popcount(s)!=std::popcount(t)) return std::popcount(s)>std::popcount(t);
                return s<t;
            });
            if (search(candidates,1+n*(n-1)/2,A)) {
                std::cerr << "counterexample n=" << n << " x=" << x << std::endl;
                return 1;
            }
        }
        std::cout << n << " centers=" << (n+1)/2 << " nodes=" << nodes << std::endl;
    }
}
