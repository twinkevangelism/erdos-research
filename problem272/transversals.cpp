// Integer checks for TRANSVERSALS.md. Requires a C++20 compiler.
#include <algorithm>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using Mask=uint64_t;
int choose2(int n) { return n*(n-1)/2; }
int tri(int n) { return n<1 ? 0 : n*(n+1)/2; }
void require(bool ok, const char* message) {
    if (!ok) { cerr<<message<<'\n'; exit(1); }
}
void long_checks() {
    vector<int> primes;
    for (int n=0; n<500; ++n) {
        if (n>=2 && none_of(primes.begin(),primes.end(),
                             [&](int p){return n%p==0;})) primes.push_back(n);
        int low=choose2(n);
        for (int p:primes) low-=choose2((n+p-1)/p);
        int gap=n*n/4+n+1-low;
        require(gap<=23,"aligned gap");
        int w=n+2;
        int demand=tri(w-5)-tri((w-1)/2-5)-tri(w/2-5);
        if (n>80) {
            require(low>=demand,"unaligned sieve"); continue;
        }
        for (int a=0; a<=n; ++a) {
            int b=n-a,K=0,Q[82][82]={};
            for (int x=-a; x<=b; ++x) if (x)
                for (int y=x+1; y<=b; ++y) if (y && gcd(x,y)==1) {
                    ++K;
                    if (y>0 && x!=-y && x*2!=y && y*2!=x) Q[x+a+1][y]=1;
                }
            require(K>=demand,"unaligned short line");
            if (n<13 || n>=46) continue;
            // Directly evaluate (1) of ALIGNED.md with p=1.
            for (int i=1; i<=n+1; ++i) for (int j=1; j<=b; ++j)
                Q[i][j]+=Q[i-1][j]+Q[i][j-1]-Q[i-1][j-1];
            auto box=[&](int lx,int rx,int ly,int ry) {
                if (lx>rx || ly>ry) return 0;
                return Q[rx+a+1][ry]-Q[lx+a][ry]-Q[rx+a+1][ly-1]+Q[lx+a][ly-1];
            };
            for (int L=1; L<b; ++L) for (int R=max(L,2); R<=b; ++R)
                for (int t=L-1; t<=b; ++t) {
                    int extra=box(-a,b,max(L,t+1),R)+box(L,R,max(R,t)+1,b);
                    int cells=L*(b-R+1)+(a+1)*(t-L+1)-(L==1 && t>=1);
                    require(cells+extra-K+n/2+1<=n+1,"aligned step one");
                }
        }
    }
}

Mask bit(int x) { return Mask(1)<<x; }
bool compatible(Mask x,Mask y) {
    Mask m=x&y;
    if (!m) return false;
    if (popcount(m)<=2) return true;
    int a=countr_zero(m); m&=m-1;
    int d=countr_zero(m)-a;
    while (m) {
        a+=d;
        if (countr_zero(m)!=a) return false;
        m&=m-1;
    }
    return true;
}

// Count disjoint incompatible pairs. No optimality assumption is needed.
int upper(const vector<Mask>& T,const vector<Mask>& E,int target) {
    int bound=int(T.size()+E.size());
    if (bound<=target) return bound;
    vector<int> mate(E.size(),-1),seen(E.size(),-1);
    auto augment=[&](auto&& go,int i,int id)->bool {
        for (int j=0;j<int(E.size());++j) if (seen[j]!=id && !compatible(T[i],E[j])) {
            seen[j]=id;
            if (mate[j]<0 || go(go,mate[j],id)) {mate[j]=i;return true;}
        }
        return false;
    };
    for (int i=0;i<int(T.size());++i) if (augment(augment,i,i)) {
        if (--bound<=target) return bound;
    }
    for (int i=0;i<int(E.size());++i) if (mate[i]<0)
        for (int j=i+1;j<int(E.size());++j) if (mate[j]<0 && !compatible(E[i],E[j])) {
            mate[i]=mate[j]=0; --bound; break;
        }
    return bound;
}

constexpr int MAXN=100;
long long starts=0,flows=0,residues=0,witnesses=0;
int max_n=0,max_match=0,max_residue=0;
void check_J(int n,int c,int k,int z,int st) {
    ++starts;
    max_n=max(max_n,n);
    int end=z+(k-1)*st,H=choose2(n)+1;
    auto hit=[&](int x) {return z<=x && x<=end && (x-z)%st==0;};
    int allowed=choose2(n-1)-choose2(n-1-k);
    auto remove=[&](int x,int y) {if (x>=0 && y<n && (hit(x)||hit(y))) --allowed;};
    for (int d=1;d<n;++d) {
        remove(c-d,c+d); remove(c-2*d,c-d); remove(c+d,c+2*d);
    }
    int total[MAXN]={},small[6][MAXN]={};
    for (int d=1;d<n;++d) {
        int best[MAXN]={};
        // Every AP member meets J, so its residue occurs in J.
        for (int point=z;point<=end;point+=st) {
            int start=point%d,delta[MAXN+1]={};
            for (int l=start;l<=end;l+=d) {
                int first=l;
                while (first<n && !hit(first)) first+=d;
                if (first>=n) break;
                int r=max(first,l+(k-1)*d);
                if (l<=c && (c-l)%d==0) r=min(r,max({l+d,first,c}));
                if (r>=n) continue;
                // All r,r+d,... in range give candidates on the line.
                delta[l]+=(n-1-r)/d+1;
                for (int y=r;y<n;y+=d) --delta[y+1];
            }
            int v=0;
            for (int w=0;w<=end;++w) {v+=delta[w];best[w]=max(best[w],v);}
            if (st%d==0) break;
        }
        for (int w=z;w<=end;++w) {
            total[w]+=best[w];
            if (d<=5) small[d][w]=best[w];
        }
    }
    for (int w=z;w<=end;++w) {
        if (total[w]+allowed<=H) continue;
        require(n<=63,"mask size");
        ++flows;
        max_match=max(max_match,n);
        Mask J=0;
        for (int x=z;x<=end;x+=st) J|=bit(x);
        vector<Mask> T;
        for (int x=0;x<n;++x) if (x!=c)
            for (int y=x+1;y<n;++y) if (y!=c && (hit(x)||hit(y))
                && x+y!=2*c && 2*x!=c+y && 2*y!=c+x
                && min(c,x)<=w && w<=max(c,y))
                    T.push_back(bit(x)|bit(c)|bit(y));
        auto candidates=[&](int last,int mod,int residue) {
            vector<Mask> E;
            for (int d=1;d<=last;++d) for (int l=0;l<=w;++l)
                if ((l-residue)%gcd(d,mod)==0) {
                    Mask row=bit(l);
                    for (int r=l+d;r<n;r+=d) {
                        row|=bit(r);
                        if (r>=w && (row&J) && ((row&bit(c)) || popcount(row)>=k))
                            E.push_back(row);
                    }
                }
            return E;
        };
        auto one=candidates(1,1,0);
        require(int(one.size())==small[1][w],"step one count");
        int lim=H-total[w]+small[1][w];
        if (upper(T,one,lim)<=lim) continue;
        max_residue=max(max_residue,n);
        for (int d=2;d<=5;++d) lim+=small[d][w];
        for (int q=0;q<60;++q) if ((z-q)%gcd(st,60)==0) {
            ++residues;
            auto E=candidates(5,60,q);
            if (upper(T,E,lim)<=lim) continue;
            auto all=candidates(n-1,60,q);
            vector<Mask> choices=T;
            choices.insert(choices.end(),all.begin(),all.end());
            for (Mask U:choices) if (!(U&bit(w))) {
                ++witnesses;
                vector<Mask> left,right;
                for (Mask S:T) if (S==U || compatible(S,U)) left.push_back(S);
                for (Mask S:all) if (S==U || compatible(S,U)) right.push_back(S);
                if (upper(left,right,H)>H) {
                    cerr<<"failed n,c,k,z,st,w,q,U "<<n<<' '<<c<<' '<<k<<' '
                        <<z<<' '<<st<<' '<<w<<' '<<q<<' '<<U<<'\n';
                    exit(1);
                }
            }
        }
    }
}

int main() {
    long_checks();
    for (int n=14;n<500;++n) {
        int AP=n-1;
        for(int d=1;2*d<n;++d) {
            int t=(n-1)/d+2;
            AP+=t*t/4-3;
        }
        for(int k=2;k<=5;++k) {
            if (AP+choose2(n-1)-choose2(n-1-k)<=choose2(n)+1) continue;
            require(n<=MAXN,"line bounds");
            for (int c=0;2*c<n;++c) for (int d=1;d*(k-1)<n;++d)
                for (int z=0;z+(k-1)*d<n;++z) {
                    if (z<=c && c<=z+(k-1)*d && (c-z)%d==0) continue;
                    check_J(n,c,k,z,d);
                }
        }
    }
    cout<<"Shortest avoiders "<<starts<<", through order "<<max_n<<'\n';
    cout<<"Matching cases "<<flows<<", through order "<<max_match<<'\n';
    cout<<"Residue checks "<<residues<<", through order "<<max_residue<<'\n';
    cout<<"Witness checks "<<witnesses<<'\n';
}
