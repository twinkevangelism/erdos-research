/*
Check the one-almost-full-member case of Erdos 272 when a noninterval
avoider has size 2, 3 or 4. Ground set {0,...,n-1}, 15 <= n <= 45.
A = [n] minus x is a member. Every other member meets A in a nonempty
AP T. Its only possible forms are T and T union {x}. A nonstarred family
has no singleton members. We fix a noninterval AP J among the members
avoiding x. All candidates must meet J, including J itself. Take J to be a shortest noninterval AP member avoiding x. Allow all
shorter traces through x and all intervals avoiding x.

The clique number is bounded by the number of colors in a proper coloring.
No maximality or optimality of the coloring is assumed. Per-instance
exhaustion is by x (reflection), then J (start, step and length).
*/
#include <algorithm>
#include <bit>
#include <cstdint>
#include <iostream>
#include <vector>

using Mask = std::uint64_t;
using List = std::vector<int>;

bool progression(Mask s) {
    if (!s) return false;
    int a = std::countr_zero(s);
    s &= s - 1;
    if (!s) return true;
    int d = std::countr_zero(s) - a;
    do {
        a += d;
        if (std::countr_zero(s) != a) return false;
        s &= s - 1;
    } while (s);
    return true;
}

struct Graph {
    std::vector<Mask> sets;
    std::vector<std::vector<Mask>> compatible;
    int words;
    explicit Graph(std::vector<Mask> candidates) : sets(std::move(candidates)) {
        std::sort(sets.begin(),sets.end(), [](Mask u, Mask v) {
            if (std::popcount(u) != std::popcount(v)) return std::popcount(u) > std::popcount(v);
            return u < v;
        });
        int m = static_cast<int>(sets.size());
        words = (m+63)/64;
        compatible.assign(m, std::vector<Mask>(words));
        for (int i=0;i<m;i++) for (int j=0;j<i;j++) {
            if (progression(sets[i] & sets[j])) {
                compatible[i][j/64] |= Mask(1) << (j%64);
                compatible[j][i/64] |= Mask(1) << (i%64);
            }
        }
    }

    // One color consists of vertices with no edges to each other.
    // The accumulator holds the union of neighbors already in this color.
    int colors(const List& order, int target) const {
        List pending=order;
        std::vector<Mask> forbidden(words);
        int count=0;
        while (!pending.empty()) {
            ++count;
            std::fill(forbidden.begin(), forbidden.end(), 0);
            int next=0;
            for (int i:pending) {
                if (forbidden[i/64] & (Mask(1) << (i%64))) {
                    pending[next++]=i;
                } else {
                    for (int j=0;j<words;j++) forbidden[j] |= compatible[i][j];
                }
            }
            if (next + count <= target) return next + count;
            pending.resize(next);
        }
        return count;
    }

    int fallback(List order, int target) const {
        std::vector<int> degree(sets.size());
        for (int i:order) for (int j:order)
            if (compatible[i][j/64] & (Mask(1) << (j%64))) ++degree[i];
        int best=static_cast<int>(order.size());
        for (int variant=0;variant<200;variant++) {
            auto key=[&](int i) {
                Mask value = sets[i] * (Mask(0x9e3779b97f4a7c15ULL)+2*variant);
                return value ^ (value>>27);
            };
            std::sort(order.begin(), order.end(), [&](int i,int j) {
                int si=degree[i] + (variant%13)*(int)(key(i)%9);
                int sj=degree[j] + (variant%13)*(int)(key(j)%9);
                if (si!=sj) return si>sj;
                return key(i) < key(j);
            });
            best=std::min(best,colors(order,target));
            if (best<=target) break;
        }
        return best;
    }
};

int main() {
    int all=0;
    for (int n=15;n<=45;n++) {
        int count=0, fallback=0;
        const int target=n*(n-1)/2;
        for (int x=0;2*x<n;x++) {
            Mask X=Mask(1)<<x, A=((Mask(1)<<n)-1)^X;
            std::vector<Mask> candidates,anchors;
            for (int a=0;a<n;a++) if (a!=x) {
                candidates.push_back((Mask(1)<<a)|X);
                for (int d=1;a+d<n;d++) {
                    Mask t=Mask(1)<<a;
                    for (int j=a+d;j<n && j!=x;j+=d) {
                        t|=Mask(1)<<j;
                        candidates.push_back(t|X);
                        if (t!=A) candidates.push_back(t);
                        if (d>=2 && std::popcount(t)<=4) anchors.push_back(t);
                    }
                }
            }
            const Graph graph(std::move(candidates));
            for (Mask J:anchors) {
                ++count;
                List order;
                for (int i=0;i<(int)graph.sets.size();i++)
                    if (J & graph.sets[i]) {
                        Mask t=graph.sets[i];
                        if (!(t&X) && std::popcount(t)<std::popcount(J) && !(t&(t>>1))) continue;
                        order.push_back(i);
                    }
                if ((int)order.size() <= target) continue;
                if (graph.colors(order,target) <= target) continue;
                ++fallback;
                int bound=graph.fallback(order,target);
                if (bound>target) {
                    std::cerr << "unresolved n=" << n << " x=" << x << " J=" << J << " bound=" << bound << " target=" << target << std::endl;
                    return 1;
                }
            }
        }
        std::cout << n << " instances=" << count << " fallback=" << fallback << std::endl;
        all+=count;
    }
    std::cout << "Complete. Cases " << all << std::endl;
}
