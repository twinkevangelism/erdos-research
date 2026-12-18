// Finite inequalities for UNALIGNED.md. The label sieve and tail
// arithmetic follow straddling.cpp, with interval capacities here.
#include <algorithm>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;

using I = long long;
constexpr int N = 500;
I tri(I x) { return x < 1 ? 0 : x*(x+1)/2; }
I pairs(I x) { return tri(x-1); }
I capacity(int l, int r, int k) {
    int w=l+r;
    return tri(w-k+1)-tri((w-1)/2-k+1)-tri(w/2-k+1);
}
vector<int> powers;
vector<int> divisors[N];
void init() {
    for (int d=1; d<N; ++d)
        for (int t=d; t<N; t+=d) divisors[t].push_back(d);
    for (int d=2; d<N; ++d) {
        int p=divisors[d][1], x=d;
        while (x%p==0) x/=p;
        if (x==1) powers.push_back(d);
    }
}
struct Labels {
    int p,q;
    vector<int> steps;
};
vector<Labels> choices(int D) {
    vector<Labels> out;
    for (int p:powers) {
        if (p>D) break;
        for (int q:powers) {
            if (q>D) break;
            if (q<p || (q!=p && gcd(p,q)>1)) continue;
            Labels z{p,q,{}};
            for (int d=p; d<=D; ++d) {
                bool ok = d%p==0 || d%q==0;
                if (!ok && p!=q)
                    for (int x:powers) {
                        if (x>d) break;
                        if (x>q && d%x==0 && gcd(x,p*q)==1) { ok=true; break; }
                    }
                if (ok) z.steps.push_back(d);
            }
            out.push_back(z);
        }
    }
    return out;
}

// Tail. Directed rounding in units of 10^-9. All inputs are nonnegative.
constexpr I scale=1000000000;
I ratio(I x, I y, int factor, bool up) {
    using W = __int128;
    const W den = W(y)*y*factor;
    return (W(x)*x*scale+(up ? den-1 : 0))/den;
}
void tail() {
    auto loss=[](I p) { return ratio(N-3*p,N*p,2,false); };
    auto list=choices(16);
    I slack=scale;
    for (auto &[p,q,steps]:list) {
        I room=loss(p), cost=0;
        if (p!=q) room+=loss(q)-ratio(1,p*q,2,true);
        for (I d:steps) {
            cost+=min(ratio(N+2*d,N*d,4,true),
                      ratio(16*N+48*d-N*d,16*N*d,2,true));
        }
        if (cost>room) { cerr<<"failed tail "<<p<<" "<<q<<"\n"; exit(1); }
        slack=min(slack,room-cost);
    }
    cout<<"tail label cases "<<list.size()<<", minimum slack in billionths "<<slack<<"\n";
}
I allAP(int m) {
    I v=max(m,3);
    for (int d=1; 2*d<=m; ++d) {
        I t=m/d+2;
        v+=t*t/4-3;
    }
    return v;
}
I good(int a,int b,int d) { return a/d+a/(2*d)+b/(2*d); }
I loss(int a,int b,int d) { return pairs(a/d+b/d)+a/(2*d); }

bool rough(int m,int k,const vector<Labels>& list) {
    int D=m/(k-1);
    vector<I> cost(D+1);
    for (int d=2; d<=D; ++d) {
        int w=m/d+1;
        cost[d]=capacity(w/2,w-w/2,k);
    }
    for (auto &[p,q,steps]:list) {
        I room=m+1-k-m/4+pairs(m/p-1);
        if (p!=q) room+=pairs(m/q-1)-pairs(m/(p*q));
        for (int d:steps) room-=cost[d];
        if (room<0) return false;
    }
    return true;
}

bool refined(int a, int b, int k, const vector<Labels>& list) {
    int m=a+b, D=m/(k-1);
    vector<I> cost(D+1);
    for (int d=2; d<=D; ++d) {
        int l=a/d, r=b/d, L=l+(a%d!=0), R=r+(b%d!=0);
        cost[d]=a%d+b%d>=d ? capacity(L,R,k)
                             : max(capacity(L,r,k),capacity(l,R,k));
    }
    for (auto &[p,q,steps]:list) {
        I room=m+1-k-a/2+loss(a,b,p);
        I bonus=good(a,b,1)-good(a,b,p)-3*k;
        if (p!=q) {
            room+=loss(a,b,q)-loss(a,b,p*q);
            bonus+=good(a,b,p*q)-good(a,b,q);
        }
        room+=max(I(0),bonus);
        for (int d:steps) room-=cost[d];
        if (room<0) return false;
    }
    return true;
}


long long explicitJ=0, coupledCount=0, splitCount=0;

int labels(int y,int side,int other,const vector<int>& J) {
    int sign=y<0 ? -1 : 1;
    y=abs(y);
    int total=0;
    for (int h:divisors[y]) {
        bool earlier=false;
        for (int z:J)
            if (z*sign>0 && abs(z)<y && z%h==0) earlier=true;
        if (earlier) continue;
        int d=y/h;
        if (d<2) continue;
        for (int p:divisors[d]) if (divisors[p].size()==2)
            total+=(other>=p*h)+(side>=y+p*h);
        for (int p:divisors[h]) if (divisors[p].size()==2 && p<=divisors[d][1]) {
            bool otherPrime=false;
            for (int q:divisors[d])
                if (divisors[q].size()==2 && q!=p) otherPrime=true;
            total+=otherPrime;
        }
    }
    return total;
}

// Couple covered bad pairs meeting J to the rooted AP rectangle at each step.
bool coupled(int a,int b,const vector<int>& J,const vector<int>& cost) {
    ++coupledCount;
    int m=a+b,k=J.size(),D=m/(k-1);
    auto hit=[&](int t){return find(J.begin(),J.end(),t)!=J.end();};
    I total=pairs(m)-pairs(m-k);
    for (int z:J) total+=z<0 ? labels(z,a,b,J) : labels(z,b,a,J);
    for (int u=1;u<=max(a,b);++u) {
        if (u<=min(a,b) && (hit(-u)||hit(u))) --total;
        if (2*u<=a && (hit(-2*u)||hit(-u))) --total;
        if (2*u<=b && (hit(u)||hit(2*u))) --total;
    }
    for (int d=1;d<=m;++d) {
        int l=a/d,r=b/d,lh=l+1,rh=r+1;
        for (int z:J) if (z%d==0) {
            if (z<0) lh=min(lh,-z/d);
            else rh=min(rh,z/d);
        }
        int best=d<=D ? cost[d] : 0;
        if (lh<=l || rh<=r) {
            int C[76][76]={};
            for (int x=-l;x<=r;++x) if (x)
                for (int y=x+1;y<=r;++y)
                    if (y && (hit(x*d)||hit(y*d)) && x!=-y && x*2!=y &&
                            y*2!=x && gcd(x,y)==1) ++C[max(0,-x)][max(0,y)];
            for (int L=0;L<=l;++L) for (int R=0;R<=r;++R) {
                C[L][R]+=(L?C[L-1][R]:0)+(R?C[L][R-1]:0)-(L&&R?C[L-1][R-1]:0);
                best=max(best,(L+1)*R-min(L+1,lh)*(min(R+1,rh)-1)-C[L][R]);
            }
        }
        total+=best;
    }
    return total<=1+pairs(m+1);
}

// second is the additional endpoint of a second pair, or zero when absent.
bool testJ(int a,int b,const vector<int>& J,bool split=false,int second=0,int index=0) {
    if (split) ++splitCount;
    int m=a+b,k=J.size(),D=m/(k-1);
    vector<int> cost(D+1);
    I charged=pairs(m)-pairs(m-k);
    for (int d=1;d<=m;++d) {
        int l=a/d+1,r=b/d+1,l0=l,r0=r;
        for (int t:J) if (t%d==0) {
            if (t<0) l0=min(l0,-t/d);
            else r0=min(r0,t/d);
        }
        int best=l*(r-1)-l0*(r0-1);
        if (second) {
            best=0;
            for (int left=0;left<l;++left) for (int right=1;right<r;++right) {
                auto has=[&](int z){return z%d==0 && z>=-left*d && z<=right*d;};
                if ((has(J[0])||has(J[1])) && (has(second)||has(J[index]))) ++best;
            }
        }
        if (d<=D) for (int t:J) if (t%d) {
            int j=(t%d+d)%d;
            int L=(a+j)/d,R=(b+d-j)/d,w=L+R;
            vector<int> sum(w+1);
            for (int x=0;x<w;++x) {
                int y=w;
                for (int s:J) if ((s-j)%d==0 && L+(s-j)/d>=x)
                    y=min(y,L+(s-j)/d);
                y=max({y,x+k-1,L});
                if (second) {
                    int yy=w;
                    for (int s:{second,J[index]}) if ((s-j)%d==0 && L+(s-j)/d>=x)
                        yy=min(yy,L+(s-j)/d);
                    y=max(y,yy);
                } else if (split && y==x+1 && (J[1]-J[0]!=d || J[0]!=j+d*(x-L))) ++y;
                if (y>=w) continue;
                for (int z=x;z<w;++z) sum[z]+=w-max(y,z);
            }
            cost[d]=max(cost[d],*max_element(sum.begin(),sum.end()));
        }
        if (d<=D) best=max(best,cost[d]);
        charged+=best;
    }
    if (charged<=1+pairs(m+1)) return true;
    return coupled(a,b,J,cost);
}

int main() {
    init();
    tail();
    vector<vector<Labels>> cache(N);
    for (int n=14;n<N;++n) {
        int m=n-1;
        auto ap=allAP(m);
        for (int k=2;k<=(n+1)/2;++k) {
            if (ap+pairs(m)-pairs(m-k)<=pairs(n)+1) continue;
            int D=m/(k-1);
            if (cache[D].empty()) cache[D]=choices(D);
            auto &list=cache[D];
            if (rough(m,k,list)) continue;
            for (int a=0;a<=m;++a) {
                int b=m-a;
                if (refined(min(a,b),max(a,b),k,list)) continue;
                if (m>=76) {cerr<<"Unexpected explicit order "<<n<<'\n';return 1;}
                for (int d=2;d<=D;++d) for (int u=-a;u+(k-1)*d<=b;++u) {
                    if (u%d==0 || u+(k-1)*d<1) continue;
                    ++explicitJ;
                    vector<int> J;
                    for (int j=0;j<k;++j) J.push_back(u+j*d);
                    if (testJ(a,b,J)) continue;
                    if (k==2) {
                        bool ok=testJ(a,b,J,true);
                        for (int z=-a;ok && z<=b;++z) if (z && z!=J[0] && z!=J[1])
                            for (int i=0;i<2;++i) {
                                if (J[0]<0 && z>0 && J[i]>0) continue;
                                if (max(z,J[i])<1 || z%abs(z-J[i])==0) continue;
                                if (!testJ(a,b,J,true,z,i)) ok=false;
                            }
                        if (ok) continue;
                    }
                    cerr<<"failed n,k,a,d,u "<<n<<' '<<k<<' '<<a<<' '<<d<<' '<<u<<'\n';
                    return 1;
                }
            }
        }
    }
    cout<<"Explicit J "<<explicitJ<<", pair branches "<<splitCount
        <<", coupled bounds "<<coupledCount<<'\n';
}
