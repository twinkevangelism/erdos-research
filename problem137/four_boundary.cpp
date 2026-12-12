// Reuse the exact production arithmetic in the same translation unit.
#ifdef NDEBUG
#error "Enable assertions when running the four-term boundary checks"
#endif
#define main four_cli_main
#include "four.cpp"
#undef main
#include <cassert>
#include <random>
using Wide=__uint128_t;
template<size_t N>
void table(const std::array<unsigned char,N>& wheel,std::initializer_list<U> primes) {
    for(U x=0;x<N;++x) {
        for (U j=1;j<=2;++j) {
            U a=N+x-j;
            Wide v=Wide(a)*(a+1)*(a+2)*(a+3);
            bool ok=true;
            for (auto p:primes) if (v%p==0 && v%(p*p)!=0) ok=false;
            assert(bool(wheel[x]&j)==ok);
        }
    }
}
int main() {
    constexpr U M=UINT64_MAX,T=UINT32_MAX,Q=T*T;
    auto chk=[](U x) {U r=root(x); assert(Wide(r)*r<=x && x<Wide(r+1)*(r+1));};
    std::mt19937_64 gen(137);
    for(int i=0;i<100000;++i) {
        U t=gen()&T;
        if (t) chk(t*t-1);
        chk(t*t);chk(t*t+1);chk(gen());
    }
    for(U t=0;t<65536;++t) { chk(M-t);chk(Q-t);chk(Q+t); }
    table(w1,{3,5,7});table(w2,{11,13});table(w3,{17,19});table(w4,{23,29});
    assert(endpoint_ok(Q)); assert(!endpoint_ok(M)); assert(endpoint_ok(1ULL<<63));
    for (U step:std::array<U,5>{1,7,12000000,T-1,T}) {
        U last=M-3, blocks=root(last-1)/step+1;
        assert(Wide(blocks-1)*step*(blocks-1)*step<last);
        assert(Wide(blocks)*step*blocks*step>=last);
        U v=(blocks-1)*step,w=v+step;
        assert((w>T ? last : std::min(last,w*w))==last);
        if(step==12000000)assert(blocks==358);
    }
    auto c=coefficients(M-1);
    assert(std::is_sorted(c.begin(),c.end()) && c.front()==1 && c.back()<=M-1);
    assert(std::adjacent_find(c.begin(),c.end())==c.end());
    U n=0; for(U t:c) n+=root((M-1)/t);
    assert(n-1==11767446511ULL);
    for (auto [lo,hi]:std::array<std::pair<U,U>,4>{{{Q-4,Q+4},{M-15,M-3},
        {1610006506595061123ULL,1610006506595061123ULL},{c.back()-3,c.back()+1}}}) {
        assert(lo<=hi && hi<=M-3);
        for (bool filter:{false,true}) {
            std::cout<<"window "<<lo<<' '<<hi<<' '<<filter<<"\n";
            Counts t;
            block(lo,hi,c,t,true,filter);
            assert(t.hits==0 && t.starts==hi-lo+1);
        }
    }
    std::cerr<<"roots, wheels, max endpoints, steps, coefficients and counts passed\n";
}
