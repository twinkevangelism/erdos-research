// Integer checks for the aligned-avoider bound. No input files.
#include <algorithm>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;

constexpr int M = 80;
int upper[M+1][M+1][M+1]; // scaled a,b,p
int U[M+1][M+1];          // maximum over a
int gap_bound[500];
long long cases = 0;
void require(bool ok, const char* message) {
    if (!ok) {
        cerr << message << '\n';
        exit(1);
    }
}
int choose2(int n) { return n*(n-1)/2; }
void sieve() {
    vector<int> primes;
    for (int n=0; n<500; ++n) {
        if (n>=2 && none_of(primes.begin(),primes.end(),
                             [&](int p){return n%p==0;})) primes.push_back(n);
        int low=choose2(n);
        for (int p:primes) low-=choose2((n+p-1)/p);
        int gap=n*n/4+n+1-low;
        gap_bound[n]=gap;
        require(gap<=n+2,"weak coprime estimate failed");
        if (gap>0) require(n<=61 && n+2*gap-1<=M,"finite cutoffs failed");
    }
}
void local_test(int a,int b,int p) {
    int K=0, Q[M+2][M+2]={};
    for (int x=-a; x<=b; ++x) if (x)
        for (int y=x+1; y<=b; ++y) if (y && gcd(x,y)==1) {
            ++K;
            if (y>0 && (y%p==0 || (x>0 && x%p==0)) &&
                x!=-y && x*2!=y && y*2!=x) Q[x+a+1][y]=1;
        }
    for (int i=1; i<=a+b+1; ++i)
        for (int j=1; j<=b; ++j)
            Q[i][j]+=Q[i-1][j]+Q[i][j-1]-Q[i-1][j-1];
    auto box=[&](int lx,int rx,int ly,int ry) {
        if (lx>rx || ly>ry) return 0;
        return Q[rx+a+1][ry]-Q[lx+a][ry]-Q[rx+a+1][ly-1]+Q[lx+a][ly-1];
    };
    int val=0;
    for (int L=1; L<b; ++L) for (int R=max(L,p); R<=b; ++R)
        for (int t=max(L,p)-1; t<=b; ++t) {
            ++cases;
            int extra=box(-a,b,max(L,t+1),R)+box(L,R,max(R,t)+1,b);
            int cells=L*(b-R+1)+(a+1)*(t-max(L,p)+1);
            if (p==1 && L==1 && t>=1) --cells; // rooted pair [0,1]
            val=max(val,cells+extra-K);
        }
    upper[a][b][p]=val;
    U[b][p]=max(U[b][p],val);
    if (p==1) require(val<=b+1,"largest step estimate failed");
    else if (val) require(b<=22 && p<=13,"small step support failed");
}
int main() {
    sieve();
    for (int b=2; b<=M; ++b) for (int a=0; a+b<=M; ++a)
        for (int p=1; p<=b; ++p) local_test(a,b,p);
    cout<<"Local cases "<<cases<<'\n';
    int cap=0;
    for (int p=2; p<=13; ++p) {
        int mx=0,phi=0;
        for (int b=p; b<=22; ++b) mx=max(mx,U[b][p]);
        for (int k=1; k<p; ++k) if (gcd(k,p)==1) ++phi;
        cout<<"p "<<p<<" maximum "<<mx<<'\n';
        cap+=phi*mx;
    }
    cout<<"Total cap "<<cap<<'\n';
    int checks=0,fine=0;
    for (int P=2; 2*P-4<cap; ++P)
        for (int B=2*P; B<23*(P-1); ++B) {
            int allowance=2*(B/P)+1;
            for (int d=1; d<P; ++d) {
                int b=B/d,p=P/gcd(P,d);
                if (b<=22 && p<=b) allowance+=U[b][p];
            }
            ++checks;
            for (int A=max(0,13-B); A+B+1<allowance; ++A) {
                require(A+B<=M,"uncovered support size");
                int estimate=B/P;
                for (int d=1; d<=P; ++d) {
                    int b=B/d,p=P/gcd(P,d);
                    if (p<=b) estimate+=upper[A/d][b][p];
                }
                ++fine;
                if (estimate>A+B+1) {
                    cerr<<"failed A,B,P "<<A<<' '<<B<<' '<<P<<'\n';
                    return 1;
                }
            }
        }
    cout<<"Global comparisons "<<checks<<", refined cases "<<fine<<'\n';
}
