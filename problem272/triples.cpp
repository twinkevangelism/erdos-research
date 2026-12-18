// Finite inequalities for TRIPLES.md. No external data or assertion flags.
#include <algorithm>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <initializer_list>
#include <iostream>
#include <vector>
using namespace std;

using Mask = uint64_t;
struct Interval { int first,last; Mask terms; };
Mask bit(int i) { return Mask(1)<<i; }
void require(bool ok, const char* message, int n) {
    if (!ok) {
        cerr << message << " at n=" << n << '\n';
        exit(1);
    }
}
int choose2(int n) { return n*(n-1)/2; }
long long singles=0, pairs_tested=0, cores=0, refinements=0;

void check(int n) {
    const int H=1+choose2(n), limit=3*n-8;
    const int steps=(n-1)/2;
    int basic=3;
    for (int d=1; d<=steps; ++d) {
        int side=(n-1)/d+2;
        basic+=side*side/4-3;
    }
    require(basic+4<=H,"four triples",n);
    if (basic+limit<=H) return;
    require(n<=46,"finite range",n);

    // Every AP member of length at least three has a unique step.
    vector<vector<Interval>> lines(steps+1);
    for (int d=1; d<=steps; ++d)
        for (int x=0; x+2*d<n; ++x) {
            Mask terms=bit(x)|bit(x+d);
            for (int y=x+2*d; y<n; y+=d) {
                terms|=bit(y);
                lines[d].push_back({x,y,terms});
            }
        }
    auto bound=[&](initializer_list<Mask> fixed) {
        int count=3;  // allowance for all two-point members
        for (int d=1; d<=steps; ++d) {
            int freq[46]={}, best=0;
            for (const auto& a:lines[d]) {
                bool ok=true;
                for (Mask t:fixed) {
                    Mask hit=t&a.terms;
                    if (!hit || hit==t) { ok=false; break; }
                }
                if (ok) for (int x=a.first; x<=a.last; x+=d)
                    best=max(best,++freq[x]);
            }
            count+=best;
        }
        return count;
    };

    vector<Mask> T;
    for (int a=0; a<n; ++a) for (int b=a+1; b<n; ++b)
        for (int c=b+1; c<n; ++c) if (a+c!=2*b) {
            ++singles;
            Mask t=bit(a)|bit(b)|bit(c);
            if (bound({t})+limit>H) T.push_back(t);
        }
    int size=int(T.size());
    vector<vector<int>> E(size,vector<int>(size));
    for (int i=0; i<size; ++i) for (int j=0; j<=i; ++j)
        if (T[i]&T[j]) {
            ++pairs_tested;
            int cap=bound({T[i],T[j]});
            if (cap+limit>H) E[i][j]=E[j][i]=cap;
        }

    for (int i=0; i<size; ++i) for (int j=0; j<i; ++j) {
        Mask point=T[i]&T[j];
        if (!E[i][j] || popcount(point)!=1) continue;
        vector<int> both;
        for (int k=0; k<size; ++k)
            if (E[i][k] && E[j][k]) both.push_back(k);
        if (E[i][j]+int(both.size())<=H) continue;
        for (int k:both) if (!(T[k]&point)) {
            ++cores;
            vector<int> all;
            for (int l:both) if (E[k][l]) all.push_back(l);
            const int max_size=min(limit,int(all.size()));
            if (min({E[i][j],E[i][k],E[j][k]})+max_size<=H) continue;
            if (bound({T[i],T[j],T[k]})+max_size<=H) continue;
            ++refinements;
            vector<int> caps;
            for (int l:all) caps.push_back(bound({T[i],T[j],T[k],T[l]}));
            sort(caps.begin(),caps.end());
            for (int r=1; r<=max_size; ++r)
                require(caps[caps.size()-r]+r<=H,"refined triple count",n);
        }
    }
}

int main() {
    for (int n=14; n<500; ++n) check(n);
    cout<<"Single triples "<<singles<<"\nIntersecting pairs including diagonal "
        <<pairs_tested<<"\nWitness triples "<<cores
        <<"\nSorted refinements "<<refinements<<'\n';
}
