// Locate all four-term products with no prime of exponent one.
// Usage: four END ROOT_STEP THREADS [--roles | --unfiltered]
#include <algorithm>
#include <array>
#include <atomic>
#include <charconv>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string_view>
#include <syncstream>
#include <thread>
#include <vector>

using U = std::uint64_t;

U parse(std::string_view s) {
    U x;
    auto [p, ec] = std::from_chars(s.data(), s.data()+s.size(), x);
    if (ec != std::errc{} || p != s.data()+s.size() || !x)
        throw std::invalid_argument("expected a positive integer");
    return x;
}

U root(U x) {
    U r = std::min<U>(UINT32_MAX, static_cast<U>(std::sqrt(double(x))));
    while (r*r > x) --r;
    while (r < UINT32_MAX && (r+1)*(r+1) <= x) ++r;
    return r;
}

// Each positive integer with powerful odd part is a^2 b^3 or 2 a^2 b^3
// for a unique positive a and odd squarefree b. Include both coefficients.
std::vector<U> coefficients(U end) {
    U n = 1;
    while ((n+1)*(n+1) <= end/(n+1)) ++n;
    std::vector<bool> good(n+1,true);
    for (U i=3; i*i<=n; i+=2)
        for (U j=i*i; j<=n; j+=i*i) good[j]=false;
    std::vector<U> out;
    for (U b=1; b<=n; b+=2) if (good[b]) {
        U cube=b*b*b;
        out.push_back(cube);
        if (cube<=end/2) out.push_back(2*cube);
    }
    std::sort(out.begin(),out.end());
    return out;
}

// Mask bit 0 assigns x to the left interior position, bit 1 to the right.
// The represented start is x-1 or x-2, respectively.
template<unsigned... P>
auto wheel() {
    constexpr unsigned mod = ((P*P) * ...);
    std::array<unsigned char, mod> table{};
    auto valid=[](unsigned start,unsigned p) {
        unsigned exponent=0;
        for(unsigned j=0;j<4;++j) {
            const unsigned v=start+j;
            exponent += (v%p==0) + (v%(p*p)==0);
        }
        return exponent!=1;
    };
    for(unsigned x=0;x<mod;++x)
        for(unsigned j=1;j<=2;++j)
            if ((valid(mod+x-j,P) && ...)) table[x]|=j;
    return table;
}
const auto w1=wheel<3,5,7>();
const auto w2=wheel<11,13>();
const auto w3=wheel<17,19>();
const auto w4=wheel<23,29>();

// For 3 the middle pair already forces the necessary condition. Endpoints
// divisible by 3 are both multiples. For p>=5 check endpoints individually.
bool endpoint_ok(U x) {
    while (x%2==0) x/=2;
    while (x%3==0) x/=3;
    for(U d=5;d<=x/d;d+=2) {
        if(x%d) continue;
        x/=d;
        if(x%d) return false;
        while(x%d==0) x/=d;
    }
    return x==1;
}

struct Counts {
    U blocks=0, starts=0, generated=0, left=0, right=0, pairs=0, hits=0;
    void add(const Counts& a) {
        blocks+=a.blocks; starts+=a.starts; generated+=a.generated;
        left+=a.left; right+=a.right; pairs+=a.pairs; hits+=a.hits;
    }
};

// A block owns exactly the starts [lo,hi]. Enumerate both interior roles
// using [lo+1,hi+2]; only the potential interior x=hi+2 overlaps blocks.
void block(U lo,U hi,const std::vector<U>& coeff,Counts& t,bool show,bool filter) {
    std::vector<U> left,right;
    ++t.blocks;
    t.starts+=hi-lo+1;
    for(U c:coeff) {
        if(c>hi+2) break;
        const U a0=root(lo/c)+1, a1=root((hi+2)/c);
        if(a0>a1) continue;
        t.generated+=a1-a0+1;
        for(U a=a0;a<=a1;++a) {
            const U x=c*a*a;
            unsigned mask=3;
            if(filter) {
                mask=w1[x%w1.size()];
                if(mask) mask&=w2[x%w2.size()];
                if(mask) mask&=w3[x%w3.size()];
                if(mask) mask&=w4[x%w4.size()];
            }
            if((mask&1) && x<=hi+1) left.push_back(x-1);
            if((mask&2) && x>=lo+2) right.push_back(x-2);
        }
    }
    t.left+=left.size(); t.right+=right.size();
    for(auto* v:{&left,&right}) {
        std::sort(v->begin(),v->end());
        if(std::adjacent_find(v->begin(),v->end())!=v->end())
            throw std::logic_error("duplicate role");
        if(show) for(U a:*v) std::cout<<(v==&left?'L':'R')<<' '<<a<<'\n';
    }
    auto it=right.begin();
    for(U a:left) {
        while(it!=right.end() && *it<a) ++it;
        if(it==right.end()) break;
        if(*it!=a) continue;
        ++t.pairs;
        std::osyncstream(std::cout)<<"pair "<<a<<'\n';
        if(endpoint_ok(a) && endpoint_ok(a+3)) {
            ++t.hits;
            std::osyncstream(std::cout)<<"HIT "<<a<<' '<<a+3<<'\n';
        }
    }
}

int main(int argc,char** argv) try {
    if(argc!=4 && argc!=5) throw std::invalid_argument("usage: four END ROOT_STEP THREADS [--roles | --unfiltered]");
    const U end=parse(argv[1]), step=parse(argv[2]), workers=parse(argv[3]);
    const std::string_view mode=argc==5?argv[4]:"";
    if(end<4 || step>UINT32_MAX || workers>64 ||
       (argc==5 && (workers!=1 || (mode!="--roles" && mode!="--unfiltered"))))
        throw std::invalid_argument("bad bounds, thread count or mode");
    const auto coeff=coefficients(end-1);
    const U last=end-3, blocks=root(last-1)/step+1;
    std::atomic<U> next=0;
    std::vector<Counts> counts(workers);
    std::vector<std::jthread> threads;
    for(U i=0;i<workers;++i) threads.emplace_back([&,i] {
        for(U j=next++;j<blocks;j=next++) {
            const U v=j*step, w=v+step;
            const U hi=w>UINT32_MAX ? last : std::min(last,w*w);
            block(v*v+1,hi,coeff,counts[i],argc==5,mode!="--unfiltered");
        }
    });
    threads.clear(); // join every worker before reducing its counters
    Counts all;
    for(auto t:counts) all.add(t);
    if(all.starts!=last || all.blocks!=blocks) throw std::logic_error("incomplete domain");
    std::cout<<"end="<<end<<" step="<<step<<" threads="<<workers
             <<" blocks="<<blocks<<" starts="<<all.starts<<" generated="<<all.generated
             <<" left="<<all.left<<" right="<<all.right<<" pairs="<<all.pairs
             <<" hits="<<all.hits<<'\n';
    return all.hits ? 3 : 0;
} catch(const std::exception& e) {
    std::cerr<<e.what()<<'\n';
    return 2;
}
