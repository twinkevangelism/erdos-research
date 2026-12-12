// Independent verification. Read numerical claims and witnesses from stdin.
// Generate rows by unions of progressions and bound cliques by colouring.
// No matching or arithmetic gcd-hull routine is used.
#include <algorithm>
#include <bit>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
void check(bool good) {
    if (!good) { cerr<<"Verification failed\n"; exit(1); }
}
using Set = unsigned;
int n;
Set full;
vector<char> ap;
vector<Set> catalogue;
vector<int> limit;
long long visits=0, splits=0, instances=0;
Set one(int x) { return 1u<<x; }

void data(int size) {
    check(size>=3 && size<=16);
    n=size; full=one(n)-1;
    ap.assign(full+1,0); limit.assign(n,-1);
    for (int i=0;i<n;++i) {
        ap[one(i)]=1;
        for (int d=1;d<n-i;++d) {
            Set a=one(i);
            for (int j=i+d;j<n;j+=d) {
                a|=one(j);
                ap[a]=1;
            }
        }
    }
    for (Set s=1;s<=full;++s) if (ap[s]) catalogue.push_back(s);
}

void witness(int k,int maximum,int c,Set b) {
    check(k>=2 && k<n && limit[k]<0 && 1<=c && c<=n);
    check(b<=full && popcount(b)==k && !(b&one(c-1)) && 0<maximum && maximum<=int(full));
    vector<Set> rows{b};
    Set common=b;
    for (int i=0;i<maximum;++i) {
        Set r;
        check(bool(cin>>r) && r<=full && (r&one(c-1)));
        for (Set s:rows) check(s!=r && ap[s&r]);
        rows.push_back(r); common&=r;
    }
    check(!common); limit[k]=maximum;
}

// Is every clique of this vertex set of size at most room?
bool colour(const vector<Set>& rows,int room) {
    ++visits;
    if (room<0) return false;
    if (int(rows.size())<=room) return true;
    vector<vector<Set>> groups;
    vector<Set> rest;
    for (Set v:rows) {
        bool placed=false;
        for (auto &g:groups) {
            bool ok=true;
            for (Set w:g) if (ap[v&w]) { ok=false; break; }
            if (ok) { g.push_back(v); placed=true; break; }
        }
        if (!placed) {
            if (int(groups.size())<room) groups.push_back({v});
            else rest.push_back(v);
        }
    }
    // A larger clique contains at least one of the uncoloured vertices.
    if (rest.empty()) return true;
    ++splits;
    vector<Set> left;
    for (auto &g:groups) for (Set v:g) left.push_back(v);
    for (Set v:rest) {
        vector<Set> neighbours;
        for (Set w:left) if (ap[v&w]) neighbours.push_back(w);
        if (!colour(neighbours,room-1)) return false;
        left.push_back(v);
    }
    return true;
}

void centre(int c) {
    Set root=one(c);
    vector<vector<Set>> lists(full+1);
    vector<Set> traces,rooted;
    for (Set a:catalogue)
        if (a&root) rooted.push_back(a);
        else traces.push_back(a);
    // For rows of size >=4 and each y in the trace on B, every row point z
    // must belong to a contained progression through c and y.
    for (Set a=1; a<=full; ++a) if ((a&root) && popcount(a)>=3) {
        Set valid=a^root;
        if (!ap[a] && popcount(a)>=4) {
            Set covered[16]={};
            for (Set p:rooted) if ((p&a)==p)
                for (Set u=p;u;u&=u-1) covered[countr_zero(u)]|=p;
            for (int y=0;y<n;++y) if (covered[y]!=a) valid&=~one(y);
        }
        if (!valid) continue;
        Set outside=full^a;
        for (Set t:traces) if ((valid&t)==t) {
            for (Set u=outside;;u=(u-1)&outside) {
                if (popcount(t|u)>=2) lists[t|u].push_back(a);
                if (!u) break;
            }
        }
    }
    for (Set b=1;b<=full;++b) if (!(b&root) && popcount(b)>=2) {
        ++instances;
        auto& v=lists[b];
        sort(v.begin(),v.end(),[](Set x,Set y){
            return popcount(x)!=popcount(y) ? popcount(x)<popcount(y) : x<y;
        });
        int k=popcount(b);
        if (!colour(v,limit[k]-k)) {
            cerr<<"Found larger clique at "<<c+1<<" "<<b<<"\n";
            exit(1);
        }
    }
}
int main() {
    int size,k,count,c;
    Set b;
    check(bool(cin>>size));
    data(size);
    for (int i=2;i<n;++i) {
        if (i>2) check(bool(cin>>size) && n==size);
        check(bool(cin>>k>>count>>c>>b));
        witness(k,count,c,b);
    }
    cin>>ws; check(cin.eof());
    for (int c=0;c<=(n-1)/2;++c) centre(c);
    check(instances==((n+1)/2)*((1LL<<(n-1))-n));
    cout<<"Verified n="<<n<<", "<<instances<<" cases, "<<visits
        <<" colour calls, "<<splits<<" with branching.\n";
}
