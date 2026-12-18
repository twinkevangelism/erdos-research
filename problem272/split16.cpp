// Split a profile into cases prescribing which progressions must
// have all four traces. See TRACE_SEARCH.md for coverage and prerequisites.
#define PROFILES16_NO_MAIN
#include "profiles16.cpp"

int main(int argc, char **argv) {
    if (argc < 4) throw invalid_argument("usage: split16 target threads mask ...");
    goal = stoi(argv[1]);
    int workers = stoi(argv[2]);
    if ((goal != 125 && goal != 126) || workers < 1 || workers > 32)
        throw invalid_argument("target 125 or 126, threads 1 through 32");
    refined = traces = four = true;
    init();
    prep();
    vector<pair<int,int>> jobs;
    for (int i=3;i<argc;++i) {
        int p = stoi(argv[i]);
        if (p <= 0 || p >= (1<<14) || size_of(p) < goal-121 || p > reflected_profile(p))
            throw invalid_argument("expected canonical profile surviving the rank bound");
        for (int q=p;q;q=(q-1)&p)
            if (size_of(q) == goal-121) jobs.emplace_back(p,q);
    }
    const int count = int(jobs.size());
    atomic<int> cursor{0}, finished{0};
    mutex output;
    vector<thread> threads;
    for (int w=0;w<workers;++w) threads.emplace_back([&] {
        Search search;
        for (;;) {
            int i = cursor.fetch_add(1);
            if (i>=count) break;
            auto [p,q] = jobs[i];
            search.exempt = p ^ q;
            search.max_candidates = 0;
            search.calls = 0;
            if (search.check(p)) throw runtime_error("unresolved selection");
            lock_guard<mutex> lock(output);
            cout<<"Checked split "<<goal<<' '<<p<<' '<<q<<' '<<search.calls<<' '
                <<search.max_candidates<<endl;
            ++finished;
        }
    });
    for (auto &worker:threads) worker.join();
    if (finished != count) throw runtime_error("incomplete search");
    cout<<"All "<<count<<" selections checked"<<endl;
}
