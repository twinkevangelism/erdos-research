// Deterministic finite inequalities for the single-deletion theorem.
#include <algorithm>

#include <iostream>
#include <numeric>
// See DELETION.md for the counts, ranges and proof of sufficiency.
// Every failed estimate is refined, or passed to the separate colour test.
// There is no random sampling, floating-point comparison or timeout.
using namespace std;
constexpr int N=160;
bool cop[N][N];
long long tri(long long t) {return t>0?t*(t+1)/2:0;}
long long mid(int l,int k) {
    // All intervals of length >= k through a median in a run of length l.
    return tri(l-k+1)-tri(l/2-k+1)-tri((l-1)/2-k+1);
}
int main(){
    for(int i=1;i<N;i++)for(int j=1;j<N;j++)cop[i][j]=gcd(i,j)==1;
    int bad=0,last=0,local_checks=0;
    long long cases=0,rough=0,refined=0;
    for(int n=15;n<5000;n++){
        const int m=n-1;
        // Worst case endpoint extensions for all x.
        int ext=0;
        for(int d=1;3*d<=m;d++)ext+=m/d-2;
        for(int k=2;2*(k-1)<=m;k++){
            ++cases;
            long long cap=0;
            for(int d=2;d*(k-1)<=m;d++)cap+=mid(m/d+1,k);
            int b=m-k;
            if(cap+ext <= (b-1)*(b-1)/4)continue;
            ++rough;
            last=n;
            if(n>=N){cerr<<"Range too large "<<n<<endl;return 1;}
            if(n<=45 && k<=4)continue; // separate colouring
            for(int x=1;x<=n;x++){
                // Refine each step by the longest available run after deleting x.
                int T=0, R=n-x;
                for(int d=2;d*(k-1)<=m;d++){
                    int l=0;
                    for(int i=1;i<=d;i++){
                        if((x-i)%d==0)l=max({l,(x-i)/d,(n-x)/d});
                        else l=max(l,1+(n-i)/d);
                    }
                    T+=mid(l,k);
                }
                int t=min(b,R);
                int loss=b*(b-1)/2-t*t/4;
                auto extra=[](int r){
                    int v=0;
                    for(int d=1;3*d<=r;d++)v+=r/d-2;
                    return v;
                };
                if(T+extra(x-1)+extra(R)<=loss)continue;
                for(int a=2;a*(k-1)<=m;a++)
                for(int y=1;y+a*(k-1)<=n;y++){
                    auto hit=[&](int w){return w>=y&&w<=y+a*(k-1)&&(w-y)%a==0;};
                    if(hit(x))continue;
                    ++refined;
                    // Bound for the extra resources needed at each interval pivot p.
                    // p=n represents the empty interval class as well.
                    int D[N]={};
                    int local=T;
                    // In each signed step, count primitive pairs through J.
                    // Subtract potential flanking reservations at each pivot.
                    // Take the maximum deficiency over every attained extent.
                    for(int s:{-1,1}){
                        int side=s==1?R:x-1;
                        for(int d=1;3*d<=side;d++){
                            int first=0, count=0, deficit[N]={},cross[N]={};
                            for(int j=1;j*d<=side;j++){
                                int v=x+s*j*d;
                                if(!first&&hit(v))first=j;
                                if(!first||j<3)continue;
                                for(int i=1;i<j;i++)if(cop[i][j]&&(hit(v)||hit(x+s*i*d))){
                                    ++count;
                                    if(s==1&&j>i+1)for(int p=x+i*d+1;p<v;p++)cross[p]++;
                                }
                                for(int p=x+1;p<=n;p++)
                                    deficit[p]=max(deficit[p],j-max(first,3)+1-count+cross[p]);
                            }
                            for(int p=x+1;p<=n;p++)D[p]+=deficit[p];
                        }
                    }
                    // If x=n and there is no interval use reflection, x=1.
                    for(int p=x+1;p<=n;p++){
                        int l=0,r=0;
                        for(int i=x+1;i<=n;i++)if(!hit(i)){
                            l+=i<p;
                            r+=i>p;
                        }
                        int avail=b*(b-1)/2-l*r;
                        if(x+1<p&&p<n&&!hit(p-1)&&!hit(p+1))++avail;
                        if(local+D[p]>avail && local==T){
                            ++local_checks;
                            // A further restriction uses the actual location of J.
                            // Every unrooted AP of a given step contains a
                            // common term z on that step and must meet J.
                            local=0;
                            for(int d=2;d*(k-1)<=m;d++){
                                int f[N]={};
                                for(int u=1;u<=n;u++){
                                    bool meets=false;
                                    for(int v=u;v<=n&&v!=x;v+=d){
                                        if(hit(v))meets=true;
                                        if(meets&&v>=u+(k-1)*d)
                                            for(int z=u;z<=v;z+=d)++f[z];
                                    }
                                }
                                local+=*max_element(f+1,f+n+1);
                            }
                        }
                        if(local+D[p]>avail){
                            if(bad<14)cout<<"fail "<<n<<" "<<k<<" "<<x<<" "<<a<<" "<<y<<" "<<p<<" "<<local+D[p]-avail<<endl;
                            ++bad;
                        }
                    }
                }
            }
        }
    }
    cout<<"cases "<<cases<<" coarse exceptions "<<rough<<" last "<<last<<" refined "<<refined<<" final checks "<<local_checks<<" failures "<<bad<<endl;
    return bad?1:0;
}
