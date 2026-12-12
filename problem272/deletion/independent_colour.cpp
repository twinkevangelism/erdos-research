#include <algorithm>
#include <bit>
#include <cstdint>
#include <iostream>
#include <random>
#include <vector>
#include <numeric>
using namespace std;
using word=uint64_t;
bool ap(word x){
    if(!x)return false;
    if(popcount(x)<3)return true;
    x>>=countr_zero(x);
    int step=countr_zero(x-1);
    return (x>>step)==(x^bit_floor(x));
}
int color(vector<int> ids, int target, const vector<vector<word>>& incompatible) {
    // Greedy assignment by candidate. For each vertex, intersect its
    // incompatibility set with the allowed list of its selected color.
    vector<vector<word>> allowed;
    int rem=ids.size();
    for(int id:ids){
        if(int(allowed.size())+rem<=target)return 1;
        --rem;
        int c=0;
        while(c<int(allowed.size())&&!(allowed[c][id/64]&(word(1)<<(id%64))))++c;
        if(c==int(allowed.size()))allowed.push_back(incompatible[id]);
        else for(int i=0;i<int(allowed[c].size());i++)allowed[c][i]&=incompatible[id][i];
        if(int(allowed.size())>target)return 0;
    }
    return 1;
}
int main(){
    mt19937 gen(272);
    int cases=0, fallback=0;
    for(int n=15;n<=45;n++){
        int goal=n*(n-1)/2;
        vector<word> allaps;
        for(int a=0;a<n;a++){
            allaps.push_back(word(1)<<a);
            for(int b=a+1;b<n;b++)for(int k=1;k<=b-a;k++)if((b-a)%k==0){
                word p=0;
                for(int j=0;j<=k;j++)p|=word(1)<<(a+j*(b-a)/k);
                allaps.push_back(p);
            }
        }
        sort(allaps.begin(),allaps.end());
        if(n<=18){
            int seen=0;
            for(word p=1;p<(word(1)<<n);p++)if(ap(p)){
                if(allaps[seen++]!=p)return 4;
            }
            if(seen!=int(allaps.size()))return 5;
        }
        for(int x=0;x<(n+1)/2;x++){
            word X=word(1)<<x, A=(word(1)<<n)-1-X;
            vector<word> rows, anchors;
            for(word p:allaps)if((p&X)==0){
                rows.push_back(p+X);
                if(popcount(p)>=2){
                    if(p!=A)rows.push_back(p);
                    if(popcount(p)<=4&&int(bit_width(p))-countr_zero(p)>popcount(p))anchors.push_back(p);
                }
            }
            sort(rows.begin(),rows.end(),[](word a,word b){
                return popcount(a)==popcount(b)? a<b : popcount(a)>popcount(b);
            });
            int N=rows.size();
            vector<vector<word>> forbid(N,vector<word>((N+63)/64));
            for(int i=0;i<N;i++)for(int j=0;j<i;j++)if(!ap(rows[i]&rows[j])){
                forbid[i][j/64]|=word(1)<<(j%64);
                forbid[j][i/64]|=word(1)<<(i%64);
            }
            vector<int> minlen(N);
            for(int i=0;i<N;i++){
                auto p=rows[i];
                minlen[i]=((p&X)||int(bit_width(p))-countr_zero(p)==popcount(p)) ? 100:popcount(p);
            }
            for(word J:anchors){
                cases++;
                vector<int> ids;
                for(int i=0;i<N;i++)if((rows[i]&J)&&minlen[i]>=popcount(J))ids.push_back(i);
                if(color(ids,goal,forbid))continue;
                ++fallback;
                vector<int> cost(N);
                for(int i:ids)for(int j:ids)if(ap(rows[i]&rows[j]))++cost[i];
                bool ok=false;
                for(int t=0;t<500&&!ok;t++){
                    vector<int> key(N);
                    for(int i:ids)key[i]=int(gen()%200)+(t%12)*cost[i];
                    sort(ids.begin(),ids.end(),[&](int a,int b){return key[a]>key[b];});
                    ok=color(ids,goal,forbid);
                }
                if(!ok){cerr<<"unresolved n="<<n<<" x="<<x<<" J="<<J<<endl;return 1;}
            }
        }
        cout<<n<<" cumulative "<<cases<<" fallback "<<fallback<<endl;
    }
}
