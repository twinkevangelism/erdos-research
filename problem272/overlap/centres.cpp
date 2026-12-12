// Exact maximum number of members through a centre c in the presence
// of one k-element member B avoiding c. See README.md for the proof.
#include <algorithm>
#include <bit>
#include <cassert>
#include <cstdlib>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;

using Mask = unsigned;
int n;
Mask full, root;
vector<unsigned char> ap;
struct Row {
    Mask set;
    vector<int> cost;
};
vector<Mask> pairsAtRoot;
vector<Row> pool;
vector<vector<int>> eligible;
vector<int> best;
vector<Mask> bestRoot, bestB;
vector<vector<Mask>> witness;
long long inputs=0, nodes=0, splits=0, prunes=0;
Mask bit(int i) { return 1u<<i; }
int low(Mask x) { return countr_zero(x); }
int high(Mask x) { return int(bit_width(x))-1; }
bool progression(Mask x) {
    if (!x) return false;
    if (popcount(x)<=2) return true;
    int a=low(x),b=low(x&(x-1)),d=b-a;
    Mask required=0;
    for (int j=a; j<=high(x); j+=d) required|=bit(j);
    return x==required;
}
Mask hull(Mask x) {
    int a=low(x),b=low(x&(x-1)),c=high(x),d=gcd(b-a,c-a);
    Mask h=0;
    for (int j=a;j<=c;j+=d) h|=bit(j);
    return h;
}

// Discard a row if it has a defective pair meeting B. The rooted
// triple on that pair can replace it without reducing cardinality.
void prepare(int c) {
    root=bit(c);
    Mask all=full^root;
    pairsAtRoot.clear();
    vector<Mask> needs;
    for (int i=0;i<n;++i) for (int j=0;j<i;++j) {
        Mask pair=bit(i)|bit(j);
        if ((pair&root) || ap[pair|root]) continue;
        pairsAtRoot.push_back(pair);
        needs.push_back(hull(pair|root));
    }
    pool.clear();
    eligible.assign(full+1,{});
    for (Mask s=all; s; s=(s-1)&all) if (popcount(s)>=3) {
        Mask row=s|root, forbidden=0;
        Row v{row,{}};
        for (int j=0;j<int(pairsAtRoot.size());++j) {
            Mask p=pairsAtRoot[j];
            if ((p&row)!=p) continue;
            if ((needs[j]&row)!=needs[j]) forbidden|=p;
            else v.cost.push_back(j);
        }
        Mask available=all^forbidden;
        if (!(s&available)) continue;
        int idx=int(pool.size());
        pool.push_back(v);
        for (Mask B=available; B; B=(B-1)&available)
            if (popcount(B)>=2 && ap[s&B]) eligible[B].push_back(idx);
    }
}

struct Search {
    Mask B;
    int k,base;
    vector<int> owner, matched;
    vector<uint64_t> seen;
    vector<char> use, blocked;
    uint64_t stamp=0;
    bool augment(int i) {
        if (seen[i]==stamp) return false;
        seen[i]=stamp;
        for (int j:pool[i].cost) if (use[j] && owner[j]<0) {
            owner[j]=i; matched[i]=j;
            return true;
        }
        for (int j:pool[i].cost) if (use[j] && augment(owner[j])) {
            owner[j]=i; matched[i]=j;
            return true;
        }
        return false;
    }
    Search():owner(pairsAtRoot.size()),matched(pool.size()),seen(pool.size()),
             use(owner.size()), blocked(owner.size()) {}
    void run(Mask b) {
        B=b; k=popcount(b); ++inputs;
        int m=n-1;
        base=k+(m*(m-1)-(m-k)*(m-k-1))/2;
        for (int j=0;j<int(use.size());++j) use[j]=(pairsAtRoot[j]&B)!=0;
        branch(eligible[B]);
    }
    void branch(const vector<int>& active) {
        ++nodes;
        if (base+int(active.size())<=best[k]) { ++prunes; return; }
        fill(owner.begin(),owner.end(),-1);
        int upper=base+int(active.size());
        for (int i:active) {
            matched[i]=-1; ++stamp;
            if (augment(i)) --upper;
            if (upper<=best[k]) { ++prunes; return; }
        }
        // Alternating paths from unmatched large rows give a selection
        // attaining the bound when no two selected large rows conflict.
        ++stamp;
        vector<int> take;
        for (int i:active) if (matched[i]<0) { seen[i]=stamp; take.push_back(i); }
        fill(blocked.begin(),blocked.end(),false);
        for (size_t t=0;t<take.size();++t) {
            int i=take[t];
            for (int j:pool[i].cost) if (use[j]) {
                int v=owner[j];
                if (v<0) abort();
                blocked[j]=true;
                if (seen[v]!=stamp) { seen[v]=stamp; take.push_back(v); }
            }
        }
        for (int i:take) for (int j:take)
            if (i<j && !ap[pool[i].set&pool[j].set]) {
                ++splits;
                int pivot=ap[pool[i].set] ? j : i;
                int degree=0;
                for (int v:take) if (!ap[pool[v].set]) {
                    int d=0;
                    for (int u:take) if (u!=v && !ap[pool[v].set&pool[u].set]) ++d;
                    if (d>degree) { degree=d; pivot=v; }
                }
                for (bool keep:{false,true}) {
                    vector<int> sub;
                    for (int z:active) {
                        if (keep ? (z==pivot || ap[pool[z].set&pool[pivot].set]) : z!=pivot)
                            sub.push_back(z);
                    }
                    if (sub.size()==active.size()) abort();
                    branch(sub);
                    if (best[k]>=upper) break;
                }
                return;
            }
        vector<Mask> result;
        for (int i:take) result.push_back(pool[i].set);
        for (int i=0;i<n;++i) if (bit(i)&B) result.push_back(root|bit(i));
        for (int i=0;i<n;++i) for(int j=0;j<i;++j) {
            Mask p=bit(i)|bit(j);
            if ((p&root) || !(p&B)) continue;
            auto pos=find(pairsAtRoot.begin(),pairsAtRoot.end(),p);
            if (pos==pairsAtRoot.end() || !blocked[pos-pairsAtRoot.begin()])
                result.push_back(root|p);
        }
        if (int(result.size())!=upper) abort();
        for (Mask a:result) {
            if (!(a&root) || !ap[a&B]) abort();
            for (Mask b:result) if (a!=b && !ap[a&b]) abort();
        }
        best[k]=upper; bestRoot[k]=root; bestB[k]=B; witness[k]=result;
    }
};

int main(int argc,char** argv) {
    n=argc>=2 ? atoi(argv[1]) : 15;
    if (n<3 || n>16) return 2;
    full=bit(n)-1; ap.resize(full+1);
    for (Mask s=1;s<=full;++s) ap[s]=progression(s);
    best.assign(n,-1); bestRoot.resize(n); bestB.resize(n); witness.resize(n);
    for(int c=(n-1)/2;c>=0;--c) {
        prepare(c); Search solver;
        for(Mask B=full^root; B; B=(B-1)&(full^root))
            if (popcount(B)>=2) solver.run(B);
        cerr<<"c="<<c+1<<" inputs="<<inputs<<" nodes="<<nodes
            <<" splits="<<splits<<" prunes="<<prunes<<"\n";
    }
    for(int k=2;k<n;++k) {
        cout<<n<<" "<<k<<" "<<best[k]<<" "<<low(bestRoot[k])+1<<" "<<bestB[k];
        if (argc>=3) for(Mask r:witness[k]) cout<<" "<<r;
        cout<<"\n";
    }
}
