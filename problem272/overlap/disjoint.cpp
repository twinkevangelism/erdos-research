// Finite inequalities for DISJOINT.md. Points are numbered 1,...,n.
#include <algorithm>
#include <array>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;

using Quad = array<int,4>;
constexpr int max_order = 61;
int count_ap[62][62][62], width[31];
long long cases=0, refined=0, matched=0;

void require(bool ok, int n) {
    if (!ok) {
        cerr << "Failed at order " << n << '\n';
        exit(1);
    }
}

// Enumerate divisor antichains directly. Three points in one residue
// class modulo g in [1,61] force g <= 30.
int divisor_width(int g) {
    vector<int> divs;
    for (int i=1;i<=g;++i) if (g%i==0) divs.push_back(i);
    int best=0;
    for (unsigned s=1;s<(1u<<divs.size());++s) {
        int size=0;
        bool antichain=true;
        for (unsigned i=0;i<divs.size();++i) if (s>>i&1u) {
            ++size;
            for (unsigned j=0;j<i;++j)
                if ((s>>j&1u) && divs[i]%divs[j]==0) antichain=false;
        }
        if (antichain) best=max(best,size);
    }
    return best;
}

// How many APs of length >=3 and step >=2 we can drop by requiring
// one residue per step. Only count APs meeting both transversal pairs.
int residue_loss(int n, const Quad& p) {
    int loss=0;
    for (int d=2;2*d<n;++d) {
        int freq[62]={}, total=0,best=0;
        for (int l=1;l+2*d<=n;++l) {
            int need[2]={n+1,n+1};
            for (int k=0;k<4;++k)
                if (p[k]>=l && (p[k]-l)%d==0)
                    need[k/2]=min(need[k/2],p[k]);
            int r=max({l+2*d,need[0],need[1]});
            if (r>n) continue;
            int ways=1+(n-r)/d;
            total+=ways;
            freq[l%d]+=ways;
            best=max(best,freq[l%d]);
        }
        loss+=total-best;
    }
    return loss;
}

void check(int n, const Quad& p, int ap) {
    ++cases;
    // At most two of the four possible two-element members can coexist.
    int excess=ap-2+4*(n-2)-(1+n*(n-1)/2);
    if (excess<=0) return;
    ++refined;
    excess-=residue_loss(n,p);
    if (excess<=0) return;
    ++matched;

    // Left vertices k*(n-2)+h stand for unit j=h+1 of cross pair k.
    const int slots=4*(n-2);
    vector<vector<int>> edges(slots);
    int intervals=0;
    for (int l=1;l<=n;++l) for (int r=l+2;r<=n;++r) {
        for (int k=0;k<4;++k) {
            auto [x,y]=minmax(p[k/2],p[2+k%2]);
            if (l>x || r<y) continue;
            int b=0;
            for (int z=1;z<=n;++z) if (z<l || z>r) {
                int g=gcd(y-x,abs(z-x));
                require(1<=g && g<=30,n);
                b+=width[g];
            }
            for (int h=b;h<n-2;++h) edges[k*(n-2)+h].push_back(intervals);
        }
        ++intervals;
    }
    vector<int> mate(intervals,-1),seen(intervals,-1);
    int size=0;
    for (int i=0;i<slots && size<excess;++i) {
        auto augment=[&](auto&& self,int u)->bool {
            for (int v:edges[u]) if (mate[v]<0) {
                mate[v]=u;
                return true;
            }
            for (int v:edges[u]) if (seen[v]!=i) {
                seen[v]=i;
                if (self(self,mate[v])) {
                    mate[v]=u;
                    return true;
                }
            }
            return false;
        };
        size+=augment(augment,i);
    }
    // Validate the actual disjoint charges, independent of maximality.
    vector<bool> used(slots);
    int verified=0;
    for (int v=0;v<intervals;++v) if (mate[v]>=0) {
        int u=mate[v];
        require(!used[u] && find(edges[u].begin(),edges[u].end(),v)!=edges[u].end(),n);
        used[u]=true;
        ++verified;
    }
    require(verified>=excess,n);
}

void scan(int n) {
    for (int x=1;x<=n;++x) for (int y=x+1;y<=n;++y)
        for (int g=1;g<=y-x;++g) {
            int total=0;
            for (int d=1;d<=g;++d) if (g%d==0)
                total+=(1+(x-1)/d)*(1+(n-y)/d);
            count_ap[x][y][g]=total;
        }
    auto pair_count=[](int x,int y){return count_ap[x][y][y-x];};
    for (int a=1;a<=n;++a) for (int b=a+1;b<=n;++b)
    for (int c=b+1;c<=n;++c) for (int d=c+1;d<=n;++d) {
        int adjust=count_ap[a][d][gcd(gcd(b-a,c-b),d-c)]
                  -count_ap[a][c][gcd(b-a,c-b)]-count_ap[a][d][gcd(b-a,d-b)]
                  -count_ap[a][d][gcd(c-a,d-c)]-count_ap[b][d][gcd(c-b,d-c)];
        int u=pair_count(a,b)+pair_count(c,d);
        int v=pair_count(a,c)+pair_count(b,d);
        int w=pair_count(a,d)+pair_count(b,c);
        check(n,{a,b,c,d},v+w+adjust);
        check(n,{a,c,b,d},u+w+adjust);
        check(n,{a,d,b,c},u+v+adjust);
    }
}

int main() {
    for (int g=1;g<=30;++g) width[g]=divisor_width(g);
    for (int n=14;n<=max_order;++n) scan(n);
    for (int n=max_order+1;n<160;++n) {
        int bound=4*(n-2)+2;
        for (int d=1;2*d<n;++d) {
            int side=(n-1)/d+2;
            bound+=side*side/4-3;
        }
        require(bound<=1+n*(n-1)/2,n);
    }
    cout<<"Pairings "<<cases<<", residue tests "<<refined<<", matchings "<<matched
        <<"\nOrders 62 through 159 passed\n";
}
