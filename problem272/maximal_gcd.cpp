// Finite inequalities for MAXIMAL_GCD.md. No inputs or floating point.
#include <algorithm>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;

constexpr int M = 152;
constexpr int impossible = -1000000;
int ex[501], upper[M+1][M+1][M+1];
long long cases = 0, masks = 0, detailed = 0, explicit_J = 0;
vector<int> primes;

void check(bool ok, const char* message) {
    if (!ok) {
        cerr << message << '\n';
        exit(1);
    }
}
int choose2(int x) { return x*(x-1)/2; }
bool bad(int x, int y) { return x != -y && x*2 != y && y*2 != x; }
bool central(int p, int y) {
    for (int q : primes) {
        if (q > y/p) break;
        if (q > p && y%(p*q)==0) return true;
    }
    return false;
}
int cells(int a,int b,int L,int R,int t) {
    return L*(b-R+1)+(a+1)*(t-L+1)-(L==1 && t>=1);
}
void sieve() {
    for (int p=2;p<=500;++p)
        if (none_of(primes.begin(),primes.end(),[&](int q){return p%q==0;}))
            primes.push_back(p);
    for (int L=1;L<=500;++L) for (int p:primes) {
        ex[L] += L%p==0;
        ex[L] += central(p, ((L+p-1)/p)*p);
    }
    int best=0;
    for (int m=0;m<500;++m) {
        int C=choose2(m);
        for (int p:primes) C-=choose2((m+p-1)/p);
        int e=*max_element(ex+1,ex+m+2);
        if (m*m/4+m+1+e<=C) continue;
        check(m<=61,"three-block cutoff");
        for (int a=0;a<=m;++a) for (int t=0;t+a<=m;++t) {
            int r=m-a-t, K=choose2(m);
            for (int p:primes) K-=choose2(a/p+t/p+(r+p-1)/p);
            for (int L=1;L<=t+1;++L) {
                // Q may also count pairs in [L,t] times [R+1,b].
                int overlap=(t-L+1)*r;
                int D=cells(a,r,L,0,t)+overlap+a*min(L-1,r)+ex[L]-K;
                best=max(best,D);
            }
        }
    }
    check(best<=15,"three-block bound");
    cout << "Maximum three-block bound " << best << '\n';
}

// Exact local estimate with R >= p. Unchecked ranges have excess <= 0.
void local(int a,int b) {
    int N=a+b,K=0,Q[M+3][M+3]={};
    for (int x=-a;x<=b;++x) if (x)
        for (int y=x+1;y<=b;++y) if (y && gcd(x,y)==1) {
            ++K;
            if (y>0 && bad(x,y)) Q[x+a+1][y]=1;
        }
    for (int i=1;i<=N+1;++i) for (int j=1;j<=b;++j)
        Q[i][j]+=Q[i-1][j]+Q[i][j-1]-Q[i-1][j-1];
    auto box=[&](int l,int r,int s,int t) {
        if (l>r || s>t) return 0;
        return Q[r+a+1][t]-Q[l+a][t]-Q[r+a+1][s-1]+Q[l+a][s-1];
    };
    for (int L=1;L<b;++L) for (int R=L;R<=b;++R) {
        int last=N<=100 ? b : min(R-1,61-a-b+R);
        for (int t=L-1;t<=last;++t) {
            ++cases;
            int extra=box(-a,b,max(L,t+1),R)+box(L,R,max(R,t)+1,b);
            int mixed=min(box(-a,-1,1,L-1),box(-a,-1,max(R,t)+1,b));
            int D=cells(a,b,L,R,t)+extra+mixed+ex[L]-K;
            upper[a][b][R]=max(upper[a][b][R],D);
        }
    }
    for (int p=b-1;p>=1;--p)
        upper[a][b][p]=max(upper[a][b][p],upper[a][b][p+1]);
    check(upper[a][b][1]<=15,"local bound");
}

// Primitive bad pairs incident with the specified positive set, plus
// exceptional labels. Remove pairs covered by the rooted AP attaining t.
void incident(int a,int b,const vector<pair<int,int>>& pairs,
              const vector<int>& hits, int cap[]) {
    int total=0,covered[M+1]={};
    for (auto [x,y]:pairs)
        if (binary_search(hits.begin(),hits.end(),x) ||
            binary_search(hits.begin(),hits.end(),y)) {
            ++total;
            if (x>0) ++covered[y];
        }
    for (int p:primes) {
        if (p>b) break;
        if (hits.front()%p==0) total+=(a>=p)+(b>=hits.front()+p);
        for (int y:hits) if (y%p==0) {
            total+=central(p,y);
            break;
        }
    }
    for (int t=0;t<=b;++t) {
        total-=covered[t];
        cap[t]=min(cap[t],total);
    }
}

int refined(int A,int B,const vector<int>& D,int l,int k,int v,
            int j0=0,int u0=0) {
    if (j0) ++explicit_J; else ++detailed;
    int n=A+B+1,sum=0,ap=0;
    for (int d=1;d<=max(B,A);++d) {
        int a=A/d,b=B/d,p=1;
        for (int j:D) p=max(p,j/gcd(j,d));
        if (!binary_search(D.begin(),D.end(),d)) {
            if (p<=b) ap+=(a+1)*(b-p+1)-(p==1);
            sum-=(b>=2 && p>2)+(a>=1 && b>=1 && p>1);
            continue;
        }
        if (p>b || b<k) return impossible;
        vector<int> hits;
        if (j0) {
            for (int i=0;i<k;++i)
                if ((u0+i)*j0%d==0) hits.push_back((u0+i)*j0/d);
        } else for (int u=1;u<=b;++u) hits.push_back(u);
        if (hits.empty()) return impossible;

        int K=0,cap[M+1]={};
        vector<pair<int,int>> pairs;
        for (int x=-a;x<=b;++x) if (x)
            for (int y=x+1;y<=b;++y) if (y && gcd(x,y)==1) {
                ++K;
                if (bad(x,y)) pairs.emplace_back(x,y);
            }
        for (int t=0;t<=b;++t)
            for (auto [x,y]:pairs) cap[t]+=!(x>0 && y<=t);
        for (int j:D) if (j%d==0) {
            vector<int> grid;
            for (int u=j/d;u<=b;u+=j/d) grid.push_back(u);
            incident(a,b,pairs,grid,cap);
        }
        if (j0 && j0%d==0) incident(a,b,pairs,hits,cap);

        int loc=impossible,ac=0;
        for (int L=1;L<=b-k+1;++L) for (int R=max({p,L,k});R<=b;++R) {
            if (R/(l/d)-(L-1)/(l/d)<v) continue;
            bool feasible=L<=hits.back() && R>=hits.front();
            for (int j:D) {
                int w=j/gcd(d,j);
                if (L>b/w*w) feasible=false;
            }
            if (j0==d && (L<u0 || R>u0+k-1)) feasible=false;
            if (!feasible) continue;
            int I=0;
            for (int u=1;u<=L;++u) {
                auto it=lower_bound(hits.begin(),hits.end(),u);
                if (it==hits.end()) continue;
                int r=max({R,u+k-1,*it});
                for (int j:D) {
                    int w=j/gcd(d,j);
                    r=max(r,(u+w-1)/w*w);
                }
                I+=max(0,b-r+1);
            }
            if (!I) continue;
            int h=max({L,p,hits.front()});
            for (int t=L-1;t<=b;++t) {
                if (t>=L && t<h) continue;
                int act=I+(a+1)*max(0,t-h+1)-(h==1 && t>=1);
                ac=max(ac,act);
                int bound=min(I,act+cap[t>=L?t:0]-K);
                if (bound<=loc) continue;
                int Q=0,S=0,T=0;
                for (auto [x,y]:pairs) {
                    Q+=(y>t && ((y>=L && y<=R)||(x>=L && x<=R)));
                    S+=(x<0 && y>0 && y<L);
                    T+=(x<0 && y>max(R,t));
                }
                int cost=cells(a,b,L,R,t)+Q+ex[L]+min(S,T)-K;
                loc=max(loc,min(bound,cost));
            }
        }
        if (loc==impossible) return impossible;
        sum+=loc;
        ap+=ac;
    }
    return v+min(sum,ap-choose2(n-1-k));
}

void enumerate(int A,int B,int P,int ap) {
    check(P<=16,"mask size");
    int n=A+B+1;
    for (int mask=0;mask<(1<<(P-1));++mask) {
        ++masks;
        vector<int> D;
        int l=1;
        for (int d=1;d<=P;++d) if (d==P || ((mask>>(d-1))&1)) {
            D.push_back(d);
            l=lcm(l,d);
        }
        int e=0;
        bool ok=true;
        for (int d:D) {
            int p=1;
            for (int j:D) p=max(p,j/gcd(j,d));
            if (p>B/d) {ok=false;break;}
            e+=upper[A/d][B/d][p];
        }
        if (!ok || e+B/l<=n) continue;
        for (int k=2;k<=B/P;++k) for (int v=max(0,n+1-e);v<=min(k,B/l);++v) {
            if (ap+v<=n+choose2(n-1-k)) continue;
            if (refined(A,B,D,l,k,v)<=n) continue;
            for (int j:D) for (int u=1;u+k-1<=B/j;++u) {
                if (refined(A,B,D,l,k,v,j,u)>n) {
                    cerr<<"A B P mask k v j u: "<<A<<' '<<B<<' '<<P<<' '
                        <<mask<<' '<<k<<' '<<v<<' '<<j<<' '<<u<<'\n';
                    exit(1);
                }
            }
        }
    }
}

int main() {
    sieve();
    for (int b=2;b<=M;++b) for (int a=0;a+b<=M;++a) local(a,b);
    cout<<"Local tuples "<<cases<<'\n';
    long long triples=0,finite=0;
    for (int n=14;n<500;++n) {
        int C=n-1;
        for (int d=1;2*d<n;++d) {
            int w=(n-1)/d+2;
            C+=w*w/4-3;
        }
        for (int B=4;B<n;++B) for (int P=2;2*P<=B;++P) {
            ++triples;
            int A=n-1-B,k=B/P;
            if (k+15*P<=n || C<=choose2(n-1-k)+n) continue;
            int ap=0;
            for (int d=1;d<=B;++d) {
                int a=A/d,b=B/d,p=P/gcd(P,d);
                if (p>b) continue;
                int U=(a+1)*(b-p+1)-(p==1);
                if (d<=P) for (int L=1;L<b;++L) {
                    int h=max(L,p);
                    U=max(U,(L+a+1)*(b-h+1)-(h==1)-(L==h));
                }
                ap+=U;
            }
            if (k+ap<=n+choose2(n-1-k)) continue;
            check(n-1<=M,"finite order cutoff");
            int e=0;
            for (int d=1;d<=P;++d) {
                int p=P/gcd(P,d);
                if (p<=B/d) e+=upper[A/d][B/d][p];
            }
            if (k+e<=n) continue;
            ++finite;
            enumerate(A,B,P,ap);
        }
    }
    cout<<"Global triples "<<triples<<", refined "<<finite<<", masks "<<masks
        <<", detailed "<<detailed<<", explicit J "<<explicit_J<<'\n';
}
