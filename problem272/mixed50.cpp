// Finite mixed-avoider check for orders 50..73.
#include <algorithm>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
#include <map>
#include <array>
using namespace std;
constexpr int N=74;
int tri(int t){return t<1?0:t*(t+1)/2;}
int pairs(int t){return tri(t-1);}
vector<int> powers;
void prepare(){
 for(int n=2;n<N;++n){
   int p=2;
   while(n%p)++p;
   int f=n;
   while(f%p==0)f/=p;
   if(f==1)powers.push_back(n);
 }
}
bool possible(int p,int d){
 for(int q:powers){
    if(q>d)break;
    if(q>=p && d%q==0)return true;
 }
 return false;
}
int cap(int m,int d,int k){
 int w=m/d+1;
 return tri(w-k+1)-tri((w-1)/2-k+1)-tri(w/2-k+1);
}
bool bad(int x,int y){return x!=-y && x!=2*y && 2*x!=y;}
int positive(int ell,int b,int q){
 int ans=0;
 for(int h=2;h<=ell;++h)if(h%q){
  int f=ell/h+1,y=h*f;
  if(y>b)continue;
  if(y%q==0)
    for(int v=q;v<=ell;v+=q)ans+=gcd(h,v)==1;
  for(int g=h+1;g<=f;++g)
    ans+=f%g==0 && gcd(h,g)==1 && g%q;
 }
 return ans;
}
map<array<int,3>,int> memo;
long long cells=0;
// Maximize over all positive-side cores, even if the actual length minimum is larger than two.
int active(int a,int b,int q){
 array<int,3> key{a,b,q};
 auto it=memo.find(key);if(it!=memo.end())return it->second;
 int Q[N+1][N+1]={},cost=0;
 for(int x=-a;x<=b;++x)if(x)for(int y=x+1;y<=b;++y)if(y && gcd(x,y)==1){
   ++cost;
   if(y>0 && bad(x,y))Q[x+a+1][y]=1;
 }
 for(int i=1;i<=a+b+1;++i)for(int j=1;j<=b;++j)
   Q[i][j]+=Q[i-1][j]+Q[i][j-1]-Q[i-1][j-1];
 auto box=[&](int l,int r,int s,int t){
  if(l>r || s>t)return 0;
  return Q[r+a+1][t]-Q[l+a][t]-Q[r+a+1][s-1]+Q[l+a][s-1];
 };
 int upper=0;
 for(int L=1;L<b;++L){
   int ell=L-1,extra=positive(ell,b,q);
   int S=box(-a,-1,1,ell);
   for(int R=max(2,L);R<=b;++R){
     int I=L*(b-R+1)-(L==R);
     if(I<=upper)continue;
     for(int t=ell;t<=b;++t){
       ++cells;
       int C=L*(b-R+1)+(a+1)*(t-ell)-(L==1 && t>=1);
       int hit=box(-a,b,max(L,t+1),R)+box(L,R,max(R,t)+1,b);
       int neg=t<R?S:min(S,a*(b-t)+a);
       int e=C+hit+neg+(t==ell?extra:0)-cost;
       upper=max(upper,min(I,e));
       if(I<=upper)break;
     }
   }
 }
 return memo[key]=upper;
}
// Compare AP and local excess upper bounds, retaining the choice of residue at each step.
int test(int n,int p,int k,int P,int B,long long& weighted){
 int m=n-1,A=m-B,mod=p/gcd(p,P);
 int v=min(k,(B/P+mod-1)/mod);
 int target1=n+pairs(m-k)-v,target2=n+pairs(A/p+B/p)-v;
 int ap=0,total=0;
 int dual[8]={};
 int weights[8][2]={{2,1},{4,1},{8,1},{16,1},{1,1},{1,2},{1,4},{1,8}};
 for(int d=1;d<=m;++d){
    int u=possible(p,d) && P%d?cap(m,d,k):0;
    int rc=0,local=0;
    if(d%p){
       int a=A/d,b=B/d,h=P/gcd(P,d);
       if(h<=b)rc=(a+1)*(b-h+1)-(h==1);
       if(d<=P && h<=b && k<=b){
          int q=p/gcd(p,d);
          local=min(active(a,b,q),tri(b-k+1));
          for(int L=1;L+k-1<=b;++L){int R=max({h,L,k});
           rc=max(rc,L*(b-R+1)-tri(L+k-1-R)+(a+1)*(b-max(h,L)+1)-(h==1 && L==1));}
       }
    }
    ap+=max(u,rc); total+=max(u,local);
    for(int j=0;j<8;++j){
       int f=weights[j][0],g=weights[j][1];
       dual[j]+=max((f+g)*u,f*rc+g*local);
    }
 }
 int best=min(ap-target1,total-target2);
 if(best>0)++weighted;
 for(int j=0;j<8;++j){
   int f=weights[j][0],g=weights[j][1];
   best=min(best,(dual[j]-f*target1-g*target2)/(f+g));
 }
 return best;
}
int main(){
 prepare();
 long long passed=0,weighted=0;
 for(int n=50;n<N;++n){
   int m=n-1;
   int Amax=m;for(int d=1;2*d<=m;++d)Amax+=(m/d+2)*(m/d+2)/4-3;
   for(int k=2;2*(k-1)<=m;++k)if(Amax>n+pairs(m-k))for(int p:powers){
     if(p*(k-1)>m)break;
     for(int P=1;P*k<=m;++P)if(P%p)
     for(int B=P*k;B<=m;++B){
       int gap=test(n,p,k,P,B,weighted);
       if(gap>0){cerr<<"Unresolved "<<n<<' '<<p<<' '<<k<<' '<<P<<' '<<B<<endl;exit(1);}
       ++passed;
     }
   }
 }
 cout<<"Passed "<<passed<<" weighted "<<weighted<<" local "<<memo.size()<<" cells "<<cells<<endl;
}
