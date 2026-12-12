#include <algorithm>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;

// Number of intervals through a median in a run. At length t
// exactly min(t,L-t+1) starts include that median.
int run(int L,int k){
    if(k>L)return 0;
    int a=min(L/2,k-1),b=L-k+1;
    if(k>L/2) return b*(b+1)/2;
    return (L+1)*(L+1)/4-a*(a+1)/2;
}

int extra(int s){
    int ans=0;
    for (int j=3;j<=s;++j)ans+=s/j;
    return ans;
}

int main(){
    long long arithmetic=0, refine=0, localChecks=0, exactChecks=0, graph=0;
    for(int n=15;n<5000;n++){
        int m=n-1, allExtras=extra(m);
        if(n<=45){
            for(int k=2;k<=4;k++)
                for(int d=2;(k-1)*d<n;d++)
                    for(int a=0;a+(k-1)*d<n;a++){
                        int extensions=(n+1)/2;
                        for(int j=0;j<k;j++)
                            if(2*(a+j*d)<n)--extensions;
                        graph+=extensions;
                    }
        }
        for(int k=2;k<=(n+1)/2;k++){
            if(n<=45&&k<=4)continue;
            arithmetic++;
            int outside=m-k;
            const int free0=outside*(outside-1)/2-outside*outside/4;
            int fast=0;
            for(int d=2;d*(k-1)<n;d++)fast+=run(1+m/d,k);
            if(fast+allExtras<=free0)continue;
            if(n>159){cout<<"large failure "<<n<<" "<<k<<endl;return 1;}
            ++refine;
            for(int x=0;x<n-1;x++){ // x=n-1 has no right side, reflect
                int cap=0;
                for(int d=2;d*(k-1)<n;d++){
                    int best=0;
                    for(int u=0;u<n;u++)if(u!=x&&(u<d||u-d==x)){
                        int L=0;
                        for(int i=u;i<n&&i!=x;i+=d)++L;
                        best=max(best,run(L,k));
                    }
                    cap+=best;
                }
                int rem=min(outside,m-x);
                int unreserved=outside*(outside-1)/2-rem*rem/4;
                if(cap+extra(x)+extra(m-x)<=unreserved)continue;
                for(int d0=2;(k-1)*d0<n;d0++)for(int a=0;a+(k-1)*d0<n;a++){
                    vector<char> in(n,false);
                    for(int j=0;j<k;j++)in[a+d0*j]=true;
                    if(in[x])continue;
                    ++localChecks;
                    // Bound one-sided APs by how many could meet J, charging no pairs initially.
                    int deficit0=0;
                    for(int sign:{1,-1})for(int d=1;d*3<=(sign>0 ? m-x : x);d++){
                        bool hits=false;
                        for(int v=x+d*sign,j=1;0<=v&&v<n;v+=d*sign,j++){
                            if(in[v])hits=true;
                            if(j>=3&&hits)++deficit0;
                        }
                    }
                    if(cap+deficit0<=unreserved)continue;
                    int localcap=-1;
                    for(int p=x+1;p<n;p++){
                        int avail=0;
                        for(int u=0;u<n;u++)if(!in[u]&&u!=x)
                        for(int v=u+1;v<n;v++)if(!in[v]&&v!=x){
                            if(x<u&&u<p&&p<v&&v-u>=3)continue;
                            avail++;
                        }
                        if(cap+deficit0<=avail)continue;
                        if(localcap<0){
                            localcap=0;
                            // Count from common terms, extending left and right independently.
                            for(int d=2;(k-1)*d<n;d++){
                                int best=0;
                                for(int term=0;term<n;term++)if(term!=x){
                                    int hits=0;
                                    bool left=false;
                                    for(int u=term;u>=0&&u!=x;u-=d){
                                        left=left||in[u];
                                        bool both=left;
                                        for(int v=term;v<n&&v!=x;v+=d){
                                            both=both||in[v];
                                            if(both&&v-u>=d*(k-1))hits++;
                                        }
                                    }
                                    best=max(best,hits);
                                }
                                localcap+=best;
                            }
                        }
                        if(localcap+deficit0<=avail)continue;
                        ++exactChecks;
                        int D=0;
                        for(int sign:{1,-1})for(int d=1;d*3<=(sign>0 ? m-x : x);d++){
                            int maxd=0;
                            int length=(sign>0 ? m-x : x)/d;
                            for(int j=3;j<=length;j++){
                                int demand=0,supply=0;
                                bool seen=false;
                                for(int i=1;i<=j;i++){
                                    int v=x+sign*i*d;
                                    seen=seen||in[v];
                                    if(i>=3&&seen)++demand;
                                    for(int h=1;h<i;h++){
                                        int u=x+sign*h*d;
                                        if(i==2 || !(in[v]||in[u]) || gcd(h,i)>1) continue;
                                        if(x<u&&u<p&&p<v&&i>h+1)continue;
                                        ++supply;
                                    }
                                }
                                maxd=max(maxd,demand-supply);
                            }
                            D+=maxd;
                        }
                        if(localcap+D>avail){
                            cout<<"residual "<<n<<" "<<k<<" "<<x<<" "<<a<<" "<<d0<<" "<<p<<" "<<localcap<<"+"<<D<<">"<<avail<<endl;
                            return 1;
                        }
                    }
                }
            }
        }
    }
    cout<<"graph "<<graph<<" arithmetic "<<arithmetic<<" refined nk "<<refine<<" refined J "<<localChecks<<" exact pivots "<<exactChecks<<endl;
}
