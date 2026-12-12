// Erdos 272 at order 16. See PROFILES.md for the signed-rank input,
// the profile partition and the completion search.
#include <algorithm>
#include <array>
#include <atomic>
#include <thread>
#include <mutex>
#include <string>
#include <bit>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <tuple>
#include <vector>

using namespace std;
namespace {
constexpr int N = 16, all = (1 << N) - 1;
int goal = 132;
bool refined = false, traces = false, four = false, centre = false;
constexpr int root = 1023 << 3;
constexpr int words = 256; // Checked before inserting any candidate.
using Word = uint64_t;
struct Bits {
    Word b[words];
    Word &operator[](int i) { return b[i]; }
    void add(int i) { b[i / 64] |= Word(1) << (i % 64); }
    void remove(int i) { b[i / 64] &= ~(Word(1) << (i % 64)); }
};
int size_of(int m) { return popcount(unsigned(m)); }
int low(int m) { return countr_zero(unsigned(m)); }
int reflect(int m) {
    int r = 0;
    for (int i = 0; i < N; ++i) r = 2 * r + ((m >> i) & 1);
    return r;
}
bool ap[all + 1];
int hull[all + 1];
void init() {
    for (int m = 1; m <= all; ++m) {
        int a = low(m), b = bit_width(unsigned(m)) - 1, step = 0;
        for (int t = m; t; t &= t - 1) step = gcd(step, low(t) - a);
        for (int i = a; i <= b; i += max(step, 1)) hull[m] |= 1 << i;
        ap[m] = hull[m] == m;
    }
}
vector<int> seven;
int covered[all + 1], bad[all + 1];
bool longrow[all + 1];
[[maybe_unused]] int reflected_profile(int p) {
    int r = 0;
    for (int t = p; t; t &= t - 1) r |= covered[reflect(seven[low(t)])];
    return r;
}
int mob[all+1];
unsigned char compatible[all+1];
void prep() {
    for(int i=1;i<=all;i++)mob[i]=compatible[i]=ap[i]&&size_of(i)<=9;
    for(int step=1;step<=all;step*=2)
        for(int i=0;i<=all;i+=2*step)
            for(int j=i;j<i+step;++j)mob[j+step]-=mob[j];
    for (int m = 1; m <= all; ++m)
        if (ap[m] && size_of(m) == 7) seven.push_back(m);
    if (seven.size() != 14) throw runtime_error("seven-term AP count");
    for (int m = 1; m <= all; ++m) {
        longrow[m] = ap[m] && (size_of(m) == 9 || size_of(m) == 10);
        for (int i = 0; i < 14; ++i) {
            int t = m & seven[i];
            if (t == seven[i]) covered[m] |= 1 << i;
            if (t && !ap[t]) bad[m] |= 1 << i;
        }
    }
}
struct Search {
    vector<int> v;
    vector<Bits> adj;
    array<Bits, N> miss{};
    uint64_t calls = 0;
    int max_candidates = 0;

    vector<int> chosen;
    array<Bits, 14> witness{};
    Bits longap{};
    int wanted, lower;
    int exempt = 0; // split16.cpp may leave some progressions unrestricted.
    struct Requirement { int mask, trace, id; Bits members; };
    vector<Requirement> mandatory, minimal;
    // Temporary bitsets are reused only before descent into children.
    array<Bits,14> viable, lost;
    // KERNEL16.md supplies the rank and trace tests.
    // TRACE_SEARCH.md proves the additional minimality conditions.
    void prepare_requirements(int profile) {
        mandatory.clear();
        minimal.clear();
        if (traces) {
            vector<int> subsets;
            for (int p=profile;p;p&=p-1) {
                int q = seven[low(p)];
                subsets.push_back(q);
                subsets.push_back(q ^ (q & -q));
                subsets.push_back(q ^ int(bit_floor(unsigned(q))));
            }
            sort(subsets.begin(),subsets.end());
            subsets.erase(unique(subsets.begin(),subsets.end()),subsets.end());
            for (int u : subsets) {
                if (centre && (u&root)==u) continue;
                Requirement test{u,0,0,{}};
                for (int i=0;i<int(v.size());++i)
                    if (v[i]==u || !(v[i]&u)) test.members.add(i);
                minimal.push_back(test);
            }
        }
        if (goal > 127 || (!traces && size_of(profile) != goal-121)) return;
        vector<pair<int,int>> tests;
        if (!traces || size_of(profile)==goal-121) {
            for (int i=0;i<N;++i) for (int j=0;j<i;++j) {
                int pairmask=(1<<i)|(1<<j);
                tests.emplace_back(pairmask,pairmask);
            }
        }
        for (int m=profile;m;m&=m-1) {
            if (exempt & (1 << low(m))) continue;
            int q=seven[low(m)];
            tests.emplace_back(q,q^(q&-q));
            tests.emplace_back(q,q^int(bit_floor(unsigned(q))));
            if (traces) {
                int a = low(q);
                int step = low(q ^ (1 << a)) - a;
                if (four || step==1) {
                    int ends = (1 << a) | (1 << (a+6*step));
                    tests.emplace_back(q, ends | (1 << (a+2*step)) | (1 << (a+4*step)));
                    if (four) tests.emplace_back(q, ends | (1 << (a+3*step)));
                }
            }
        }
        vector<pair<int,int>> order;
        for (int i=0;i<int(tests.size());++i) {
            auto [mask,trace]=tests[i];
            int hits=0;
            for (int a:v) hits+=((a&mask)==trace);
            order.emplace_back(hits,i);
        }
        sort(order.begin(),order.end());
        // A subset of necessary conditions is enough for pruning.
        for (auto [hits,i]:order) {
            if (mandatory.size()>=16 && (!traces || size_of(tests[i].first)==2)) continue;
            auto [mask,trace]=tests[i];
            Requirement test{mask,trace,covered[mask],{}};
            for (int j=0;j<int(v.size());++j)
                if ((v[j]&mask)==trace) test.members.add(j);
            mandatory.push_back(test);
        }
    }

    // A branch must add 'need' rows forming a clique. 'common' tracks
    // the intersection of all chosen rows.
    bool extend(Bits &s, int k, int need, int common) {
        ++calls;
        if (!need) return common == 0;
        while (k && !s[k - 1]) --k;
        int count = 0;
        for (int j = 0; j < k; ++j) count += popcount(s[j]);
        if (count < need) return false;
        int least = count + 1, point = -1;
        for (int p = 0; p < N; ++p) {
            int omitted = 0, shared = all ^ (1 << p);
            for (int m : chosen) if (!(m & (1 << p))) {
                shared &= m;
                ++omitted;
            }
            int required = max(1, goal - 105 - min(p, N - 1 - p) / 2
                                  - (refined ? min(1, size_of(shared)) : size_of(shared))) - omitted;
            if (required <= 0) continue;
            int n = 0;
            for (int j = 0; j < k; ++j) n += popcount(miss[p][j] & s[j]);
            if (n < required) return false;
            if (n < least) { least = n; point = p; }
        }

        // Every still uncovered progression needs a witness. The rank
        // bound also imposes a minimum number of 9- or 10-AP members.
        int targets = wanted, leftlong = lower;
        for (int m : chosen) {
            targets &= ~covered[m];
            leftlong -= longrow[m];
        }
        Bits *forced = point < 0 ? nullptr : &miss[point];
        auto force = [&](Bits &set, int minimum) {
            int n = 0;
            for (int j = 0; j < k; ++j) n += popcount(s[j] & set[j]);
            if (n < minimum) return false;
            // Keep each possible witness and its neighbors. This union
            // contains every clique meeting the outstanding requirement.
            if (traces && minimum==1 && n<=64) {
                Bits allowed;
                for (int j=0;j<k;++j) allowed[j]=s[j]&set[j];
                for (int j=0;j<k;++j) for (Word t=s[j]&set[j];t;t&=t-1) {
                    int i=64*j+countr_zero(t);
                    for (int r=0;r<k;++r) allowed[r]|=adj[i][r];
                }
                for (int j=0;j<k;++j) s[j]&=allowed[j];
            }
            if (n < least) { least = n; forced = &set; }
            return true;
        };
        if (leftlong > 0 && !force(longap, leftlong)) return false;
        for (int t = targets; t; t &= t - 1)
            if (!force(witness[low(t)], 1)) return false;

        // Each progression with any unavailable trim costs one unit.
        // At equality every trace is mandatory.
        int losses = 0, budget = traces ? -lower - size_of(exempt) : 0;
        int seen = 0;
        for (auto &test:mandatory) {
            if (losses & test.id) continue;
            bool met=false;
            for (int m:chosen) if ((m&test.mask)==test.trace) {met=true;break;}
            if (met) continue;
            if (budget==0) {
                if (!force(test.members,1)) return false;
                continue;
            }
            int n=0;
            for (int j=0;j<k;++j) n+=popcount(s[j]&test.members[j]);
            if (n==0) {
                losses |= test.id;
                if (size_of(losses)>budget) return false;
            }
            if (n<=48 && budget<=4) {
                int bit = low(test.id);
                if (!(seen&test.id)) {
                    copy_n(s.b,k,viable[bit].b);
                    seen |= test.id;
                }
                Bits allow;
                for (int j=0;j<k;++j) allow[j]=s[j]&test.members[j];
                for (int j=0;j<k;++j) for (Word t=s[j]&test.members[j];t;t&=t-1) {
                    int i=64*j+countr_zero(t);
                    for (int r=0;r<k;++r) allow[r]|=adj[i][r];
                }
                for (int j=0;j<k;++j) viable[bit][j]&=allow[j];
            }
        }
        // lost[d] marks candidates failing at least d tests on distinct APs.
        if (size_of(seen)>budget) {
            for (int d=1;d<=budget+1;++d) fill_n(lost[d].b,k,Word(0));
            for (int bits=seen;bits;bits&=bits-1) {
                const int bit=low(bits);
                for (int d=budget+1;d>=2;--d) for (int j=0;j<k;++j)
                    lost[d][j]|=lost[d-1][j]&~viable[bit][j];
                for (int j=0;j<k;++j) lost[1][j]|=s[j]&~viable[bit][j];
            }
            for (int j=0;j<k;++j) s[j]&=~lost[budget+1][j];
        }

        // Among budget+1 groups one must realize every trace.
        Bits alternatives;
        if (four && budget>0 && budget<=4 && size_of(seen)>budget) {
            Bits *sets[14]={};
            int lengths[14];
            fill_n(lengths,14,100000);
            for(auto &test:mandatory){
                if(!(test.id&seen))continue;
                bool met=false;
                for(int m:chosen)if((m&test.mask)==test.trace){met=true;break;}
                if(met)continue;
                int a=low(test.id), n=0;
                for(int j=0;j<k;j++)n+=popcount(s[j]&viable[a][j]&test.members[j]);
                if(n<lengths[a]){lengths[a]=n;sets[a]=&test.members;}
            }
            int avail=seen;
            fill_n(alternatives.b,k,Word(0));
            for(int d=0;d<=budget;d++) {
                int best=low(avail);
                for(int i=avail;i;i&=i-1)if(lengths[low(i)]<lengths[best])best=low(i);
                if (!sets[best]) throw runtime_error("missing pending trace");
                avail^=1<<best;
                for(int j=0;j<k;j++)alternatives[j]|=viable[best][j]&(*sets[best])[j];
            }
            if(!force(alternatives,1))return false;
        }
        for (auto &test : minimal) {
            bool met = false;
            for (int m : chosen) if (m==test.mask || !(m&test.mask)) { met=true; break; }
            if (!met && !force(test.members,1)) return false;
        }
        if (traces && forced) {
            least=0;
            for (int j=0;j<k;++j) least+=popcount(s[j]&(*forced)[j]);
            if (!least) return false;
        }
        // Greedily pack need - 1 independent classes. A clique of the
        // required size must contain some vertex left uncoloured.
        Bits left, pool;
        copy_n(s.b, k, left.b);
        int first = 0;
        for (int c = 1; c < need; ++c) {
            while (first < k && !left[first]) ++first;
            if (first == k) return false;
            copy(left.b + first, left.b + k, pool.b + first);
            int j = first;
            while (j < k) {
                if (!pool[j]) { ++j; continue; }
                int i = 64 * j + countr_zero(pool[j]);
                left.remove(i);
                pool.remove(i);
                for (int r = j; r < k; ++r) pool[r] &= ~adj[i][r];
            }
        }
        while (first < k && !left[first]) ++first;
        if (first == k) return false;

        // Each pending requirement gives an alternative branching set.
        int uncoloured = 0;
        if (traces) for (int j=first;j<k;++j) uncoloured+=popcount(left[j]);
        if (forced && least <= (traces ? min(80,uncoloured) : 80)) {
            first = 0;
            for (int j = 0; j < k; ++j) left[j] = s[j] & (*forced)[j];
        }
        for (int j = k - 1; j >= first; --j) {
            while (left[j]) {
                int i = 64 * j + 63 - countl_zero(left[j]);
                left.remove(i);
                s.remove(i);
                Bits next;
                for (int r = 0; r < k; ++r) next[r] = s[r] & adj[i][r];
                chosen.push_back(v[i]);
                if (extend(next, k, need - 1, common & v[i])) return true;
                chosen.pop_back();
            }
        }
        return false;
    }

    bool check(int profile) {
        wanted = profile;
        lower = goal - 121 - size_of(profile);
        v.clear();
        chosen.clear();
        witness = {};
        longap = {};
        for (int m = 1; m <= all; ++m) {
            if (size_of(m) < 2 || size_of(m) > 11 || (size_of(m) == 11 && ap[m]))
                continue;
            if (refined && size_of(m) > 10) continue;
            if (centre && (m==root || !ap[m&root])) continue;
            if ((covered[m] & ~profile) || (bad[m] & profile)) continue;
            v.push_back(m);
        }
        const int n = int(v.size());
        max_candidates = max(max_candidates, n);
        if (n > 64 * words) throw runtime_error("candidate bitset overflow");

        // Reverse minimum-degree order is only a colouring heuristic.
        // Intersections with i have compatibility f(i & j). If g is
        // the subset Moebius transform of f, then f(i & j) is
        // sum_{t subseteq i, t subseteq j} g(t).
        // Unsigned arithmetic implements the transforms modulo 2^32.
        // Each final degree is below 2^14, so its residue is exact.
        vector<uint32_t> freq(all+1);
        for(int x:v) ++freq[x];
        for(int step=1;step<=all;step*=2)
            for(int i=0;i<=all;i+=2*step)
                for(int j=i;j<i+step;++j)freq[j]+=freq[j+step];
        for(int i=0;i<=all;++i)freq[i]*=mob[i];
        for(int step=1;step<=all;step*=2)
            for(int i=0;i<=all;i+=2*step)
                for(int j=i;j<i+step;++j)freq[j+step]+=freq[j];
        constexpr unsigned inc = 1u<<18;
        // Pack the tuple (degree, 11 - size, original index)
        // into one unsigned key. With at most 16384 vertices,
        // degree and index each fit 14 bits. Original order
        // is ascending mask, so the tie-break is unchanged.
        static_assert(64 * words <= (1 << 14));
        if (!n) { ++calls; return false; }
        vector<unsigned> keys(n);
        vector<unsigned> positions(n);iota(positions.begin(),positions.end(),0u);
        for(int j=0;j<n;++j) {
            unsigned d = freq[v[j]] - compatible[v[j]];
            if (d>=unsigned(n)) throw runtime_error("degree out of range");
            keys[j] = d*inc + unsigned(11-size_of(v[j]))*(1u<<14)+j;
        }
        unsigned best=*min_element(keys.begin(),keys.end());
        for(int i=n-1;i>=0;--i) {
            int r=positions[best&16383];
            int x = v[r];
            swap(v[i],v[r]); positions[keys[i]&16383]=r;keys[r]=keys[i];
            unsigned next=~0u;
            int j=0;
            unsigned lanes[8];fill_n(lanes,8,~0u);
            for(;j+7<i;j+=8) {
                for(int h=0;h<8;++h) {
                    keys[j+h]-=inc*compatible[x&v[j+h]];
                    lanes[h]=min(lanes[h],keys[j+h]);
                }
            }
            next=*min_element(lanes,lanes+8);
            for(;j<i;++j){
                keys[j]-=inc*compatible[x&v[j]];
                next=min(next,keys[j]);
            }
            best=next;
        }
        adj.assign(n, Bits{});
        // Pad the final word with mask zero. The lookup entry at
        // zero is false, so all padded adjacency bits remain clear.
        v.resize((n+63)/64*64);
        miss = {};
        Bits s{};
        for (int i = 0; i < n; ++i) {
            s.add(i);
            if (longrow[v[i]]) longap.add(i);
            for (int t = covered[v[i]]; t; t &= t - 1) witness[low(t)].add(i);
            for (int j=0;j<n;j+=64) {
                Word bits=0;
                for(int start=0;start<8;++start) {
                    const int *row = v.data()+j+8*start;
                    unsigned val=0;
                    for(int t=0;t<8;++t)val|=unsigned(compatible[v[i]&row[t]])<<t;
                    bits|=Word(val)<<(8*start);
                }
                adj[i][j/64]=bits;
            }
            adj[i].remove(i);
            if (refined && size_of(v[i])==2) for(int j=0;j<n;++j) if(size_of(v[j])==2)adj[i].remove(j);
            for (int p = 0; p < N; ++p)
                if (!(v[i] >> p & 1)) miss[p].add(i);
        }
        v.resize(n);
        prepare_requirements(profile);
        if (centre) {
            chosen.push_back(root);
            return extend(s, (n + 63) / 64, goal-1, root);
        }
        return extend(s, (n + 63) / 64, goal, all);
    }
};
} // namespace

#ifndef PROFILES16_NO_MAIN
int main(int argc, char **argv) {
    int start = 0, stop = 0;
    four = argc >= 2 && string(argv[1]) == "--four";
    centre = argc >= 2 && string(argv[1]) == "--centre";
    if (centre || four || (argc >= 2 && string(argv[1]) == "--traces")) {
        traces = true;
        if (argc < 4 || argc > 6)
            throw invalid_argument("usage: profiles16 {--traces|--four|--centre} target threads [start [stop]]");
        if (argc >= 5) start = stoi(argv[4]);
        if (argc >= 6) stop = stoi(argv[5]);
        ++argv;
        argc = 3;
    }
    if (argc > 3) throw invalid_argument("usage: profiles16 [target [threads]]");
    if (argc >= 2) goal = stoi(argv[1]);
    int workers = argc == 3 ? stoi(argv[2]) : 1;
    if (goal < 125 || goal > 132 || workers < 1 || workers > 32)
        throw invalid_argument("target 125 through 132, threads 1 through 32");
    if (traces && goal > 126) throw invalid_argument("trace target 125 or 126");
    refined = goal < 132;
    init();
    prep();
    vector<int> long_rows, jobs;
    for (int m = 1; m <= all; ++m) if (longrow[m]) long_rows.push_back(m);
    int canonical = 0;
    array<int, 15> counts{};
    for (int p = 0; p < (1 << 14); ++p) {
        if (p > reflected_profile(p)) continue;
        ++canonical;
        int available = 0;
        for (int m : long_rows) available += !(covered[m] & ~p);
        if (goal <= 127) available = 0; // KERNEL16.md
        if (121 + size_of(p) + available < goal) continue;
        if (centre && (covered[root]&p) != covered[root]) continue;
        jobs.push_back(p);
        ++counts[size_of(p)];
    }
    const int tested = int(jobs.size());
    if (canonical != 8256 || (goal == 132 && tested != 1882)
        || (goal == 127 && tested != 6505) || (goal == 130 && tested != 3259) || (goal == 129 && tested != 4309))
        throw runtime_error("profile count");
    if (centre && (goal != 125 || tested != 528)) throw runtime_error("centre profile count");
    if (!centre && traces && tested != (goal == 125 ? 8017 : 7506))
        throw runtime_error("trace profile count");
    if (!stop) stop = tested;
    if (start < 0 || start >= stop || stop > tested) throw invalid_argument("job range");
    cout << "Target " << goal << ", profiles to search " << tested << endl;
    atomic<int> cursor{start}, finished{0};
    vector<uint64_t> nodes(workers);
    vector<int> largest(workers);
    mutex output;
    vector<thread> threads;
    for (int w = 0; w < workers; ++w) threads.emplace_back([&,w] {
        Search search;
        for (;;) {
            int i = cursor.fetch_add(1);
            if (i >= stop) break;
            auto before = search.calls;
            search.max_candidates = 0;
            if (search.check(jobs[i])) {
                lock_guard<mutex> lock(output);
                cerr << "Unresolved profile " << jobs[i] << endl;
                throw runtime_error("unresolved profile");
            }
            largest[w] = max(largest[w],search.max_candidates);
            int done = ++finished;
            if (traces) {
                lock_guard<mutex> lock(output);
                cout << (centre ? "Checked centre " : four ? "Checked four " : "Checked profile ") << goal << ' ' << i << ' ' << jobs[i] << ' '
                     << search.calls-before << ' ' << search.max_candidates << endl;
            }
            if (done % 200 == 0) {
                lock_guard<mutex> lock(output);
                cout << "Checked " << done << " profiles" << endl;
            }
        }
        nodes[w] = search.calls;
    });
    for (auto& worker: threads) worker.join();
    if (finished != stop-start) throw runtime_error("incomplete search");
    if (traces) {
        cout << "Profile range [" << start << ", " << stop << ") excluded out of "
             << tested << ", nodes " << accumulate(nodes.begin(), nodes.end(), uint64_t(0))
             << ", largest candidate list " << *max_element(largest.begin(), largest.end()) << endl;
        return 0;
    }
    for (int i = 0; i <= 14; ++i)
        if (counts[i]) cout << "Size " << i << ", " << counts[i] << " tested\n";
    cout << "Profiles " << canonical << ", rank exclusions " << canonical - tested
         << ", search exclusions " << tested << ", nodes "
         << accumulate(nodes.begin(), nodes.end(), uint64_t(0))
         << ", largest candidate list " << *max_element(largest.begin(), largest.end()) << endl;
    return 0;
}
#endif
