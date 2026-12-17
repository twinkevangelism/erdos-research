#include <algorithm>
#include <array>
#include <bit>
#include <charconv>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
using namespace std;
using Graph = vector<unsigned>;

Graph decode(int q, unsigned code) {
  Graph a(q);
  int bit = 0;
  for (int u = 0; u < q; ++u)
    for (int v = u + 1; v < q; ++v, ++bit)
      if ((code >> bit) & 1) {
        a[u] |= 1u << v;
        a[v] |= 1u << u;
      }
  return a;
}
bool connected(const Graph& a) {
  unsigned seen = 1;
  for (;;) {
    unsigned next = seen;
    for (int v = 0; v < int(a.size()); ++v)
      if ((seen >> v) & 1) next |= a[v];
    if (next == seen) return seen == (1u << a.size()) - 1;
    seen = next;
  }
}
vector<vector<int>> distances(const Graph& a) {
  int n = int(a.size());
  vector<vector<int>> d(n, vector<int>(n, n));
  for (int v = 0; v < n; ++v) {
    d[v][v] = 0;
    vector<int> queue{v};
    for (size_t j = 0; j < queue.size(); ++j)
      for (int w = 0; w < n; ++w)
        if (((a[queue[j]] >> w) & 1) && d[v][w] == n) {
          d[v][w] = d[v][queue[j]] + 1;
          queue.push_back(w);
        }
  }
  return d;
}
vector<vector<int>> compositions(int n, int q) {
  if (q == 1) return {{n}};
  vector<vector<int>> result;
  for (int first = 1; first <= n - q + 1; ++first)
    for (auto tail : compositions(n - first, q - 1)) {
      tail.insert(tail.begin(), first);
      result.push_back(move(tail));
    }
  return result;
}
struct Quotient {
  unsigned code;
  int orbit;
};
vector<Quotient> quotients() {
  vector<bool> seen(1 << 15);
  vector<Quotient> result;
  for (unsigned code = 0; code < seen.size(); ++code) {
    if (seen[code]) continue;
    auto a = decode(6, code);
    array<int, 6> p{0, 1, 2, 3, 4, 5};
    int orbit = 0;
    do {
      unsigned image = 0;
      int bit = 0;
      for (int u = 0; u < 6; ++u)
        for (int v = u + 1; v < 6; ++v, ++bit)
          if ((a[p[u]] >> p[v]) & 1) image |= 1u << bit;
      if (!seen[image]) ++orbit;
      seen[image] = true;
    } while (next_permutation(p.begin(), p.end()));
    if (connected(a)) result.push_back({code, orbit});
  }
  return result;
}
struct Metrics {
  int even, second;
  bool operator==(const Metrics&) const = default;
};
Metrics metrics(const Graph& a, const vector<vector<int>>& d,
                const vector<int>& sizes, unsigned flags) {
  int even = 0, first = 100, second = 100;
  for (int i = 0; i < int(a.size()); ++i) {
    bool clique = (flags >> i) & 1;
    int e = clique ? 1 : sizes[i], degree = clique ? sizes[i] - 1 : 0;
    for (int j = 0; j < int(a.size()); ++j) {
      if ((a[i] >> j) & 1) degree += sizes[j];
      if (i != j && d[i][j] % 2 == 0) e += sizes[j];
    }
    even = max(even, e);
    for (int repeat = 0; repeat < min(2, sizes[i]); ++repeat) {
      if (degree < first) {
        second = first;
        first = degree;
      } else if (degree < second) {
        second = degree;
      }
    }
  }
  return {even, second};
}
using Transitions = vector<vector<int>>;
Transitions transitions(const vector<int>& sizes) {
  int count = 1;
  for (int size : sizes) count *= size + 1;
  Transitions prev(count, vector<int>(sizes.size(), -1));
  for (int state = 1; state < count; ++state) {
    int stride = 1;
    for (int i = 0; i < int(sizes.size()); ++i) {
      if ((state / stride) % (sizes[i] + 1)) prev[state][i] = state - stride;
      stride *= sizes[i] + 1;
    }
  }
  return prev;
}
bool classPath(const Graph& a, unsigned flags, const Transitions& prev) {
  vector<unsigned> ends(prev.size());
  for (int state = 1; state < int(prev.size()); ++state)
    for (int i = 0; i < int(a.size()); ++i) {
      int before = prev[state][i];
      unsigned allowed = a[i] | (((flags >> i) & 1) << i);
      if (before >= 0 && (!before || (ends[before] & allowed)))
        ends[state] |= 1u << i;
    }
  return ends.back() != 0;
}
Graph expand(const Graph& a, const vector<int>& sizes, unsigned flags) {
  vector<int> classes;
  for (int i = 0; i < int(sizes.size()); ++i)
    for (int j = 0; j < sizes[i]; ++j) classes.push_back(i);
  Graph g(classes.size());
  for (int u = 0; u < int(classes.size()); ++u)
    for (int v = 0; v < u; ++v) {
      int i = classes[u], j = classes[v];
      if ((i == j ? flags >> i : a[i] >> j) & 1) {
        g[u] |= 1u << v;
        g[v] |= 1u << u;
      }
    }
  return g;
}
bool explicitPath(const Graph& g) {
  vector<unsigned> ends(1u << g.size());
  for (unsigned state = 1; state < ends.size(); ++state)
    for (int v = 0; v < int(g.size()); ++v)
      if ((state >> v) & 1) {
        unsigned before = state ^ (1u << v);
        if (!before || (ends[before] & g[v])) ends[state] |= 1u << v;
      }
  return ends.back() != 0;
}
Metrics explicitMetrics(const Graph& g) {
  auto d = distances(g);
  int even = 0;
  vector<int> degree;
  for (int i = 0; i < int(g.size()); ++i) {
    degree.push_back(popcount(g[i]));
    even = max(even, int(count_if(d[i].begin(), d[i].end(),
                                  [](int x) { return x % 2 == 0; })));
  }
  sort(degree.begin(), degree.end());
  return {even, degree[1]};
}
bool controls() {
  int count = 0;
  for (unsigned code = 0; code < 64; ++code) {
    auto a = decode(4, code);
    if (!connected(a)) continue;
    auto d = distances(a);
    for (const auto& sizes : compositions(8, 4)) {
      auto prev = transitions(sizes);
      for (unsigned flags = 0; flags < 16; ++flags) {
        auto g = expand(a, sizes, flags);
        if (metrics(a, d, sizes, flags) != explicitMetrics(g) ||
            classPath(a, flags, prev) != explicitPath(g))
          return false;
        ++count;
      }
    }
  }
  auto a = decode(2, 1);
  for (auto sizes : {vector<int>{5, 7}, vector<int>{6, 6}}) {
    auto m = metrics(a, distances(a), sizes, 0);
    bool path = classPath(a, 0, transitions(sizes));
    if (m != Metrics{sizes[1], sizes[0]} || path != (sizes[0] == 6))
      return false;
  }
  cout << "{\"kind\":\"controls\",\"assignments\":" << count
       << ",\"bipartite_controls\":2}\n";
  return count == 21280;
}
void assignment(const string& kind, unsigned code, const vector<int>& sizes,
                unsigned flags, Metrics m, bool hp) {
  cout << "{\"kind\":\"" << kind << "\",\"code\":" << code << ",\"sizes\":[";
  for (size_t i = 0; i < sizes.size(); ++i) cout << (i ? "," : "") << sizes[i];
  cout << "],\"flags\":" << flags << ",\"even\":" << m.even
       << ",\"second\":" << m.second << ",\"path\":" << int(hp) << "}\n";
}
int main(int argc, char** argv) {
  if (argc == 2 && string(argv[1]) == "--selftest") return controls() ? 0 : 1;
  auto qs = quotients();
  int limit = int(qs.size());
  if (argc != 1) {
    if (argc != 3 || string(argv[1]) != "--limit") return 2;
    string value = argv[2];
    auto parsed = from_chars(value.data(), value.data() + value.size(), limit);
    if (parsed.ec != errc{} || parsed.ptr != value.data() + value.size() ||
        limit < 1 || limit > int(qs.size()))
      return 2;
  }
  auto weights = compositions(12, 6);
  vector<Transitions> moves;
  for (const auto& sizes : weights) moves.push_back(transitions(sizes));
  unsigned long long tested = 0, passing = 0;
  for (int index = 0; index < int(qs.size()); ++index)
    cout << "{\"kind\":\"quotient\",\"index\":" << index
         << ",\"code\":" << qs[index].code << ",\"orbit\":" << qs[index].orbit
         << "}\n";
  for (int index = 0; index < limit; ++index) {
    auto a = decode(6, qs[index].code);
    auto d = distances(a);
    for (int w = 0; w < int(weights.size()); ++w)
      for (unsigned flags = 0; flags < 64; ++flags) {
        ++tested;
        auto m = metrics(a, d, weights[w], flags);
        bool pass = m.even <= m.second + 1;
        bool sample = index % 7 == 0 &&
                      (w == 0 || weights[w] == vector<int>(6, 2)) &&
                      (flags == 0 || flags == 21 || flags == 42 || flags == 63);
        bool hp = (pass || sample) && classPath(a, flags, moves[w]);
        if (sample)
          assignment("sample", qs[index].code, weights[w], flags, m, hp);
        if (pass) {
          ++passing;
          if (!hp) {
            assignment("candidate", qs[index].code, weights[w], flags, m, hp);
            cout.flush();
            return 3;
          }
        }
      }
    cout << "{\"kind\":\"progress\",\"completed_quotients\":" << index + 1
         << ",\"assignments\":" << tested << ",\"passing\":" << passing << "}\n"
         << flush;
  }
  cout << "{\"kind\":\"summary\",\"quotient_total\":" << qs.size()
       << ",\"completed_quotients\":" << limit
       << ",\"compositions\":" << weights.size()
       << ",\"assignments\":" << tested << ",\"passing\":" << passing
       << ",\"candidates\":0}\n";
}
