// Two transversal pairs with a common centre. See LEAVES.md.
#include <algorithm>
#include <bit>
#include <iostream>
#include <vector>
#include <stdexcept>
using namespace std;
using Mask=unsigned;
int n;
Mask full;
vector<char> ap;
vector<Mask> catalogue;
Mask one(int i) {return 1u<<i;}
using Classes=vector<vector<Mask>>;

void add(Classes& groups, Mask a){
    for(auto& colour:groups){
        bool ok=true;
        for(Mask b:colour) if(ap[a&b]){ok=false;break;}
        if(ok){colour.push_back(a);return;}
    }
    groups.push_back({a});
}

int centre(int c){
    Mask root=one(c);
    vector<vector<Mask>> lists(full+1);
    vector<Mask> traces,rooted;
    for (Mask a:catalogue)
        if (a&root) rooted.push_back(a);
        else traces.push_back(a);
    // For rows of size >=4 and each y in the trace on B, every row point z
    // must belong to a contained progression through c and y.
    for (Mask a=1; a<=full; ++a) if ((a&root) && popcount(a)>=3) {
        Mask valid=a^root;
        if (!ap[a] && popcount(a)>=4) {
            Mask covered[17]={};
            for (Mask p:rooted) if ((p&a)==p)
                for (Mask u=p;u;u&=u-1) covered[countr_zero(u)]|=p;
            for (int y=0;y<n;++y) if (covered[y]!=a) valid&=~one(y);
        }
        if (!valid) continue;
        Mask outside=full^a;
        for (Mask t:traces) if ((valid&t)==t) {
            for (Mask u=outside;;u=(u-1)&outside) {
                if (popcount(t|u)>=2) lists[t|u].push_back(a);
                if (!u) break;
            }
        }
    }
    vector<pair<int,Mask>> feasible;
    for(Mask b=1;b<=full;++b) if(!(b&root) && popcount(b)>=2){
        auto& v=lists[b];
        sort(v.begin(),v.end(),[](Mask x,Mask y){
            return popcount(x)!=popcount(y) ? popcount(x)<popcount(y) : x<y;
        });
        Classes cls;
        for(Mask a:v)add(cls,a);
        feasible.push_back({int(cls.size()),b});
    }
    // Each avoider has its own cap on rooted members of size >=3.
    // Sort by decreasing cap, then decreasing avoider mask.
    sort(feasible.rbegin(),feasible.rend());
    int cases=0, high=0, refinements=0, failed=0;
    for(Mask l:catalogue){
        if((l&root) || popcount(l)<2 || (l&(l>>1))) continue;
        Classes cls;
        int bound=0;
        for(auto [b,B]:feasible){
            if((B&l)!=l)continue;
            add(cls,B);
            int current=b+int(cls.size())+popcount(l);
            // The prefix proves a bound for a family whose last
            // avoider is B. Recolour the whole threshold if needed.
            if(current>1+n*(n-1)/2){
                ++refinements;
                vector<Mask> subset;
                for(auto [u,V]:feasible) if(u>=b && (V&l)==l) subset.push_back(V);
                sort(subset.begin(),subset.end());
                Classes order;
                for(Mask v:subset)add(order,v);
                current=min(current,b+int(order.size())+popcount(l));
            }
            bound=max(bound,current);
        }
        ++cases;
        if(bound>1+n*(n-1)/2)++failed;
        high=max(high,bound);
    }
    if(failed) throw runtime_error("unresolved core");
    cout<<n<<" centre "<<c+1<<" checked "<<cases<<" failed "<<failed<<" cap "<<high<<" refined "<<refinements<<endl;
    return cases;
}
int main(){
    const int expected[]={767,1059,1267,1682};
    for(n=14;n<=17;++n){
        full=one(n)-1;
        ap.assign(full+1,0); catalogue.clear();
        for(int i=0;i<n;++i)for(int d=1;d<=n;++d){
            Mask a=0;
            for(int j=i;j<n;j+=d){
                a|=one(j);
                ap[a]=1;
            }
        }
        for(Mask s=1;s<=full;++s)if(ap[s])catalogue.push_back(s);
        int total=0;
        for(int c=(n-1)/2;c>=0;--c)total+=centre(c);
        if(total!=expected[n-14])throw runtime_error("unexpected core count");
        cout<<n<<" passed for "<<total<<" choices"<<endl;
    }
}
