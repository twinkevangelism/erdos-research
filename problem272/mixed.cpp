#include <algorithm>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using I = long long;
constexpr int N=5000;
I tri(I n){return n<=0 ? 0 : n*(n+1)/2;}
I pairs(I n){return tri(n-1);}
vector<int> primes, powers;
void prepare(){
 for(int n=2;n<N;++n){
   int p=2;
   while(n%p)++p;
   if(p==n)primes.push_back(n);
   int f=n;
   while(f%p==0)f/=p;
   if(f==1)powers.push_back(n);
 }
}
// D0 counts the ordered h,g labels. D1 bounds the h,v labels.
I D0(int t){
 I ans=0;
 for(int h=2;h*h<=t;++h){
    int f=t/h+1;
    for(int g=h+1;g<=f;++g)ans+=(f%g==0 && gcd(h,g)==1);
 }
 return ans;
}
I D1(int t,int q){
 I ans=0;
 for(int h=2;h<=t;++h)
   if(h%q && (t/h+1)*h%q==0)
     for(int v=q;v<=t;v+=q)ans+=gcd(h,v)==1;
 return ans;
}
I K(int m,int t=-1,int a=0){
 auto upper=[&](int p){return t<0 ? (m+p-1)/p : t/p+a/p+(m-t-a+p-1)/p;};
 auto lower=[&](int p){return t<0 ? m/p-2 : t/p+a/p+(m-t-a)/p;};
 I ans=pairs(m);
 for(int p:primes){
    if(p>=m)break;
    ans-=pairs(upper(p));
    for(int q:primes){
       if(q>29 || p*q>m)break;
       if(q<=p)continue;
       I aux=pairs(lower(p*q));
       for(int r:primes){
         if(r>29 || p*q*r>=m)break;
         if(r>q)aux-=pairs(upper(p*q*r));
       }
       ans+=max(0LL,aux);
    }
 }
 return ans;
}
I loss[2][N]={};
void local(){
 I peak[2]={},tail=0;
 vector<I> D[2];
 for(int t=0;t<N;++t){
   I c=D0(t);
   D[0].push_back(c+(t<800?D1(t,2):154LL*t*t/1000+8*t));
   D[1].push_back(c+(t<450 ? max({D1(t,3),D1(t,4),D1(t,5),D1(t,7),D1(t,8),D1(t,9),D1(t,11),I(t)*(t/13)}) : I(t)*t/7));
 }
 for(int m=0;m<N;++m){
   I k=K(m);
   for(int i=0;i<2;++i){
      if(I(m)+1+m*m/4-k>peak[i]) for(int t=0;t<=m;++t)
        for(int a=0;a+t<=m;++a)peak[i]=max(peak[i],I(m)+1+t*(m-t)-K(m,t,a));
      for(int t=0;t<=m;++t){
        I x=I(m)+1+t*(m-t)+D[i][t];
        for(int a=0;a+t<=m && x-k-(a/2)*(t/2)>peak[i];++a)
          peak[i]=max(peak[i],x-(a/2)*(t/2)-K(m,t,a));
      }
      loss[i][m]=peak[i];
   }
   if(m<100){
     I k1=pairs(m);
     for(int p:primes)if(p<=m)k1-=pairs(m/p);
     tail=max(tail,I(m+1)*(m+1)/4+m+1-k1);
     for(int i=0;i<2;++i)loss[i][m]=max(peak[i],tail);
   }
 }
 cout<<"Local losses "<<peak[0]<<' '<<peak[1]<<" rooted tail "<<tail<<endl;
 for(int i=0;i<2;++i)for(int m=100;m<N;++m)loss[i][m]=max(loss[i][m],tail);
}
I cap(int m,int d,int k){
 int w=m/d+1;
 return tri(w-k+1)-tri((w-1)/2-k+1)-tri(w/2-k+1);
}
I all(int m,int d){I w=m/d+2;return w*w/4-3;}
bool possible(int p,int d){
 for(int q:powers){
    if(q>d)break;
    if(q>=p && d%q==0)return true;
 }
 return false;
}



// Upper bounds on both counts for a fixed largest aligned step P and right length B.
I detail(int n,int k,int p){
 int m=n-1;
 I worst=1000000000;
 for(int P=1;P*k<=m;++P)if(P%p)
 for(int B=P*k;B<=m;++B){
    int A=m-B,mod=p/gcd(p,P);
    I v=min(k,(B/P+mod-1)/mod),ap=v,total=v;
    for(int d=1;d*2<=m;++d){
       I u=possible(p,d) && P%d?cap(m,d,k):0;
       I rc=0,local=0;
       if(d%p){
          int a=A/d,b=B/d,h=P/gcd(P,d);
          if(h<=b)rc=I(a+1)*(b-h+1)-(h==1);
          if(d<=P && h<=b)for(int L=1;L+k-1<=b;++L){
            int R=max({h,L,k});
            int z=max(0,L+k-1-R);
            I intervals=I(L)*(b-R+1)-tri(z);
            rc=max(rc,intervals+I(a+1)*(b-max(h,L)+1)-(h==1 && L==1));
            local=max(local,min(loss[p/gcd(p,d)>2][a+b],intervals));
          }
       }
       ap+=max(u,rc); total+=max(u,local);
    }
    if(ap>n+pairs(m-k))worst=min(worst,n+pairs(A/p+B/p)-total);
 }
 return worst;
}
void finite(){
 int passed=0,refined=0,maxd=0;
 I slack=1000000000;
 for(int n=74;n<N;++n){
   int m=n-1;
   I A=m;
   for(int d=1;d*2<=m;++d)A+=all(m,d);
   int k0=2;
   while(k0<=m && A<=n+pairs(m-k0))++k0;
   if(k0<3){cerr<<"Unresolved two-term avoider at "<<n<<endl;exit(1);}
   for(int p:powers){
     if(p>m/(k0-1))break;
     I B=A;
     for(int d=p;d*2<=m;d+=p)B-=all(m,d);
     for(int k=k0;k<=m/p+1;++k){
       int D=m/(k-1);
       I U=0,H=0;
       for(int d=1;d<=D;++d){
         if(d%p==0)U+=cap(m,d,k);
         I v=possible(p,d)?cap(m,d,k):0;
         if(d*k<=m && d%p!=0)v=max(v,min(loss[p/gcd(p,d)>2][m/d],tri(m/d-k+1)));
         H+=v;
       }
       if(B-m+k+U<=n+pairs(m-k))continue;
       I room=n-k+pairs(m/p-1)-H;
       if(room<0){++refined;room=detail(n,k,p);}
       slack=min(slack,room);
       if(room<0){cerr<<"Failure "<<n<<" p="<<p<<" k="<<k<<" room="<<room<<endl;exit(1);}
       ++passed;
       maxd=max(maxd,D);
     }
   }
 }
 cout<<"Global passed "<<passed<<" refined "<<refined<<" max D "<<maxd<<" minimum slack "<<slack<<endl;
}
// Integer arithmetic on billionths, always rounding against the desired inequality.
constexpr I scale=1000000000;
I up(I a,I b){return (a*scale+b-1)/b;}
I down(I a,I b){return a*scale/b;}
void check(bool b){if(!b){cerr<<"Tail inequality failed"<<endl;exit(1);}}
void tails(){
 I quad=down(1,2)-up(1,2000),lin=up(1,2);
 for(I p:primes)if(p<=1000)quad-=up(1,2*p*p);
 for(I p:primes)if(p<=29)for(I q:primes)if(q>p && q<=29){
   quad+=down(1,2*p*p*q*q);
   lin+=up(7,2*p*q);
   for(I r:primes)if(r>q && r<=29){
     quad-=up(1,2*p*p*q*q*r*r);
     lin+=up(1,2*p*q*r);
   }
 }
 check(quad>=up(302,1000) && lin<=4*scale);
 I sum=up(1,17);
 for(I j=2;j<=16;j+=2)sum+=up(1,j*(j-1));
 check(sum*16<=75*down(154,1000));
 I zeta=up(2,41);
 for(I j=1;j<=20;++j)zeta+=up(1,j*j);
 check(zeta<=down(1645,1000));
 check(up(1645,4000)+up(12,N)<down(4552LL*4552,2LL*N*N));
 check(loss[0][N-1]<=131 && loss[1][N-1]<=131);
 I smallest=scale;
 for(I p:powers)if(p<=11){
   I room=down((N-3*p)*(N-3*p),2*N*p*N*p)-up(11*131,N*N);
   for(I d=p;d<=11;++d){
     I x=N+2*d,y=N-442*d;
     room-=min(up(x*x,4*N*d*N*d),up(y*y,2*N*d*N*d));
   }
   check(room>=0);
   smallest=min(smallest,room);
 }
 cout<<"Minimum tail slack in billionths "<<smallest<<endl;
}
int main(){
 prepare();local();tails();finite();
}
