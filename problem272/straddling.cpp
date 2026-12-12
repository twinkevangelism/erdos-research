// Finite inequalities for STRADDLING.md. Compile with g++ -std=c++20 -O2.
#include <algorithm>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;

using I = long long;
constexpr int N = 5000;
I tri(I x) { return x < 1 ? 0 : x*(x+1)/2; }
I pairs(I x) { return tri(x-1); }
I cross(int l, int r, int k) {
    return tri(l+r-k+1)-tri(l-k+1)-tri(r-k+1);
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
    auto list=choices(26);
    I slack=scale;
    for (auto &[p,q,steps]:list) {
        I room=loss(p), cost=0;
        if (p!=q) room+=loss(q)-ratio(1,p*q,2,true);
        for (I d:steps) {
            cost+=min(ratio(N+d,N*d,4,true),
                      ratio(26*N+78*d-N*d,26*N*d,2,true));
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
int slots(int t, int side, int other) {
    int x=0;
    for (int h:divisors[t]) for (int e:divisors[t]) if (h<e)
        x+=e%h ? 1 : int(t+e<=side)+int(e<=other);
    return x;
}
I good(int a,int b,int d) { return a/d+a/(2*d)+b/(2*d); }
I loss(int a,int b,int d) { return pairs(a/d+b/d)+a/(2*d); }

bool rough(int m,int k,const vector<Labels>& list) {
    int D=m/(k-1);
    vector<I> cost(D+1);
    for (int d=2; d<=D; ++d) {
        int w=m/d+1;
        cost[d]=cross(w/2,w-w/2,k);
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
        cost[d]=a%d+b%d>=d ? cross(L,R,k)
                             : max(cross(L,r,k),cross(l,R,k));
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

// For a given J, maximize separately over residue lines at each step.
bool explicitJ(int a,int b,const vector<int>& J,const vector<Labels>& list) {
    int m=a+b, k=int(J.size()), D=m/(k-1);
    I target=1+pairs(m+1);
    I charged=pairs(m)-pairs(m-k);
    for (int t:J) charged+=t<0 ? slots(-t,a,b) : slots(t,b,a);
    vector<I> costs(D+1);
    for (int d=1; d<=m; ++d) {
        int l=a/d+1,r=b/d+1,l0=l,r0=r;
        for (int t:J) if (t%d==0) {
            if (t<0) l0=min(l0,-t/d);
            else r0=min(r0,t/d);
        }
        I best=I(l)*r-I(l0)*r0;
        if (d<=D) {
            for (int t:J) if (t%d) {
                int j=(t%d+d)%d;
                int L=(a+j)/d,R=(b+d-j)/d, x=L,y=R;
                for (int s:J) if ((s-j)%d==0) {
                    if (s<0) x=min(x,(j-s)/d-1);
                    else y=min(y,(s-j)/d);
                }
                costs[d]=max(costs[d],cross(L,R,k)-cross(x,y,k));
            }
            best=max(best,costs[d]);
        }
        charged+=best;
    }
    if (charged<=target) return true;

    // If needed, distinguish no other two-term avoider and one specified such pair.
    vector<int> seconds{0};
    if (k==2) {
        for (int t=-a; t<=b; ++t)
            if (t && t!=J[0] && t!=J[1]) seconds.push_back(t);
    }
    for (int t:seconds) {
        vector<I> adjusted=costs;
        int pairLimit=k;
        if (k==2) {
            pairLimit=t ? 1 : 2;
            for (int d=2; d<=D; ++d) {
                I best=0;
                for (int h:J) if (h%d) {
                    I count=0;
                    int j=(h%d+d)%d;
                    int L=(a+j)/d,R=(b+d-j)/d;
                    // Every crossing interval is determined by the two extents.
                    for (int l=1; l<=L; ++l) for (int r=1; r<=R; ++r) {
                        auto hit=[&](int z) { return (z-j)%d==0 && j-l*d<=z && z<=j+(r-1)*d; };
                        if (!hit(J[0]) && !hit(J[1])) continue;
                        if (!t && l+r==2 && !(hit(J[0]) && hit(J[1]))) continue;
                        if (t && !hit(t) && !hit(J[t<0 ? 1 : 0])) continue;
                        ++count;
                    }
                    best=max(best,count);
                }
                adjusted[d]=best;
            }
        }
        for (auto &[p,q,steps]:list) {
            if (!binary_search(steps.begin(),steps.end(),J[1]-J[0])) continue;
            if (all_of(J.begin(),J.end(),[&](int t){return t%p==0;}) || all_of(J.begin(),J.end(),[&](int t){return t%q==0;})) continue;
            I room=m+1-pairLimit-a/2+loss(a,b,p);
            if (p!=q) room+=loss(a,b,q)-loss(a,b,p*q);
            auto add=[&](int u,int v) {
                if (u < -a || v>b || (u%p==0 && v%p==0) || (u%q==0 && v%q==0)) return;
                for (int t:J) if (t==u || t==v) return;
                ++room;
            };
            for (int d=1; d<=b; ++d) { add(-d,d); add(-2*d,-d); add(d,2*d); }
            for (int d:steps) room-=adjusted[d];
            if (room<0) return false;
        }
    }
    return true;
}

int main() {
    init();
    tail();
    I nshort=0,nrough=0,nlocal=0,nexplicit=0,nfail=0;
    int tau=0, maxD=0, maxLocal=0, maxExplicit=0;
    vector<vector<Labels>> cache(N);
    for (int n=2; n<N; ++n) {
        int m=n-1;
        tau=max(tau,int(divisors[m].size()));
        if (n<3) continue;
        I ap=allAP(m), target=1+pairs(n);
        for (int k=2; k<=(n+1)/2; ++k) {
            if (ap+pairs(m)-pairs(m-k)+I(k)*tau*(tau-1)<=target) {
                ++nshort; continue;
            }
            int D=m/(k-1);
            maxD=max(maxD,D);
            if (D>200) { cerr<<"unexpected D "<<D<<"\n"; return 1; }
            if (cache[D].empty()) cache[D]=choices(D);
            auto &list=cache[D];
            if (rough(m,k,list)) { ++nrough; continue; }
            ++nlocal;
            maxLocal=max(maxLocal,n);
            for (int a=1; a<=m/2; ++a) {
                int b=m-a;
                if (n==7 && a==1 && k==2) continue; // proved separately in the note
                vector<int> fees;
                for (int t=1; t<=a; ++t) fees.push_back(slots(t,a,b));
                for (int t=1; t<=b; ++t) fees.push_back(slots(t,b,a));
                sort(fees.rbegin(),fees.rend());
                I E=accumulate(fees.begin(),fees.begin()+k,I(0));
                if (ap+pairs(m)-pairs(m-k)+E<=target || refined(a,b,k,list)) continue;
                maxExplicit=max(maxExplicit,n);
                for (int d=2; d<=D; ++d) {
                    int span=(k-1)*d;
                    for (int u=max(1,span-b); u<=min(a,span-1); ++u) if (u%d) {
                        vector<int> J;
                        for (int i=0; i<k; ++i) J.push_back(i*d-u);
                        ++nexplicit;
                        if (!explicitJ(a,b,J,list)) {
                            if (++nfail<=10) cerr<<"failed n,k,a,d,u "<<n<<" "<<k<<" "<<a<<" "<<d<<" "<<u<<"\n";
                        }
                    }
                }
            }
        }
    }
    cout<<"(n,k) by test: short "<<nshort<<", modular "<<nrough<<", local "<<nlocal
        <<"\nexplicit J "<<nexplicit<<", failures "<<nfail
        <<"\nmax D after short test "<<maxD<<", last local n "<<maxLocal
        <<", last explicit n "<<maxExplicit<<"\n";
    return nfail ? 1 : 0;
}
