// Reproduce a full exclusion in one run, without reading any saved results.
// See TRACE_SEARCH.md. Inspect the emitted records with audit_traces.py.
#define PROFILES16_NO_MAIN
#include "profiles16.cpp"

namespace {
bool by_gaps(int mask) {
    if (!mask) return false;
    int previous=-1, step=0;
    for (int i=0;i<16;++i) if ((mask>>i)&1) {
        if (previous>=0) {
            if (step && i-previous!=step) return false;
            step=i-previous;
        }
        previous=i;
    }
    return true;
}
void control() {
    for (int a=0;a<=all;++a) {
        if (ap[a]!=by_gaps(a)) throw runtime_error("AP catalogue");
        for (int j=0;j<14;++j) {
            int b=a&seven[j];
            if (bool((covered[a]>>j)&1)!=(b==seven[j]) ||
                bool((bad[a]>>j)&1)!=(b && !by_gaps(b)))
                throw runtime_error("trace catalogue");
        }
    }
}
struct Task { int index, profile, required; };
}

int main(int argc, char **argv) {
    if (argc!=3) throw invalid_argument("usage: replay16 target threads");
    goal=stoi(argv[1]);
    int workers=stoi(argv[2]);
    if ((goal!=125 && goal!=126) || workers<1 || workers>32)
        throw invalid_argument("target 125 or 126, threads 1 through 32");
    refined=traces=true;
    four=(goal==125);
    init();
    prep();
    control();
    // Splitting only changes how the profile is exhausted.
    vector<int> split = goal==125 ?
        vector<int>{31,62,63,188,190,191,700,702,703,2750,2751,10943} :
        vector<int>{63,190,700};
    vector<Task> direct, jobs;
    int count=0, splits=0;
    for (int p=0;p<16384;++p) {
        if (p>reflected_profile(p) || size_of(p)<goal-121) continue;
        if (find(split.begin(),split.end(),p)==split.end()) {
            direct.push_back({count,p,0});
        } else {
            ++splits;
            for (int q=p;q;q=(q-1)&p)
                if (size_of(q)==goal-121) jobs.push_back({count,p,q});
        }
        ++count;
    }
    if (count!=(goal==125?8017:7506) || splits!=int(split.size()))
        throw runtime_error("case count");
    // All split jobs need the four-trace lemma. For 126 the unsplit
    // jobs use the basic lemma, so finish the two phases separately.
    cout<<"Target "<<goal<<" profiles "<<count<<" direct "<<direct.size()
        <<" selections "<<jobs.size()<<endl;
    auto run=[&](const vector<Task>& batch, bool full) {
        four=full;
        atomic<int> cursor{0}, finished{0};
        mutex output;
        vector<thread> threads;
        for (int w=0;w<workers;++w) threads.emplace_back([&] {
            Search search;
            for (;;) {
                int i=cursor.fetch_add(1);
                if (i>=int(batch.size())) break;
                auto [index,p,q]=batch[i];
                search.exempt=q ? p^q : 0;
                search.max_candidates=0;
                search.calls=0;
                if (search.check(p)) throw runtime_error("unresolved profile");
                lock_guard<mutex> lock(output);
                if (q) cout<<"Checked split "<<goal<<' '<<p<<' '<<q;
                else cout<<(full?"Checked four ":"Checked profile ")<<goal<<' '<<index<<' '<<p;
                cout<<' '<<search.calls<<' '<<search.max_candidates<<endl;
                ++finished;
            }
        });
        for (auto &worker:threads) worker.join();
        if (finished!=int(batch.size())) throw runtime_error("incomplete search");
    };
    run(jobs,true);
    run(direct,goal==125);
    cout<<"All "<<count<<" profiles excluded"<<endl;
}
