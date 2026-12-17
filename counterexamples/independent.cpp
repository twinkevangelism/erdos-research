#include <algorithm>
#include <array>
#include <bit>
#include <bitset>
#include <charconv>
#include <chrono>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <string>
#include <utility>
#include <vector>
using namespace std;
using Mask = unsigned;
using Count = unsigned long long;
constexpr int limit = 16;
using Graph = array<Mask, limit>;
int n, k, r, m;
Count shortcuts;
bool shortcut = true;
Mask row[limit], adj[limit];
vector<vector<Mask>> perms;
vector<Mask> trees[limit], cuts;
Count profiles, pair_ok, branches, leaves, connected_k, hits;
Count next_profile = 0, profiles_completed = 0, progress_ticks = 0;
Count begin_profile = 0, end_profile = 0;
bool use_range = false, exact_root_path = false, row_symmetry = false;
bool query_profile = false;
Count symmetry_pruned = 0;
bool all_path_starts = false, guided_paths = false, prefix_connectivity = false;
Count prefix_cuts = 0;
bool possible_connectivity = false;
Count possible_cuts = 0;
bool learn_paths = false;
using Certificate = bitset<128>;
Certificate path_certificate;
vector<Certificate> learned_paths;
Count cache_hits = 0, cache_stores = 0;
int rowEdgeIndex(int u, int v) {
  u -= r;
  v -= r;
  if (u < v) swap(u, v);
  return u * (u - 1) / 2 + v;
}
void rememberPath() {
  for (const auto& old : learned_paths)
    if ((old & path_certificate) == old) return;
  erase_if(learned_paths, [](const auto& old) {
    return (old & path_certificate) == path_certificate;
  });
  if (learned_paths.size() == 256) learned_paths.erase(learned_paths.begin());
  learned_paths.push_back(path_certificate);
  ++cache_stores;
}
int progress_seconds = 0;
using Clock = chrono::steady_clock;
Clock::time_point progress_start, progress_next;

void reportProgress(const char* phase) {
  if (!progress_seconds) return;
  const auto elapsed =
      chrono::duration<double>(Clock::now() - progress_start).count();
  cerr << "progress phase=" << phase << " elapsed_seconds=" << elapsed
       << " profiles_started=" << profiles
       << " profiles_completed=" << profiles_completed
       << " next_profile=" << (begin_profile + profiles_completed)
       << " canonical_seen=" << next_profile << " pair_ok=" << pair_ok
       << " branches=" << branches << " shortcuts=" << shortcuts
       << " leaves=" << leaves << " connected_at_least_k=" << connected_k
       << " candidates=" << hits << '\n';
}

void progressTick() {
  if (!progress_seconds || (++progress_ticks & 4095u)) return;
  const auto now = Clock::now();
  if (now < progress_next) return;
  reportProgress("running");
  progress_next = now + chrono::seconds(progress_seconds);
}

template <typename T>
bool readNumber(const string& s, T& value) {
  const auto* end = s.data() + s.size();
  const auto result = from_chars(s.data(), end, value);
  return result.ec == errc{} && result.ptr == end;
}
int bit(Mask x) { return countr_zero(x); }
Mask one(int x) { return 1u << x; }
bool connected(Mask s) {
  Mask reached = s & -s;
  while (reached != s) {
    Mask more = reached;
    for (Mask b = reached; b; b &= b - 1) more |= adj[bit(b)];
    more &= s;
    if (more == reached) return false;
    reached = more;
  }
  return true;
}
bool forbidden(int v) {
  for (Mask s : trees[v]) {
    int degree = 0;
    for (Mask b = s; b; b &= b - 1) degree += popcount(adj[bit(b)] & s);
    if (degree == 2 * (k + 2) && connected(s)) return true;
  }
  return false;
}
bool path(Mask s, int v) {
  progressTick();
  if (!s) return true;
  for (Mask b = adj[v] & s; b; b &= b - 1) {
    int w = bit(b);
    if (path(s ^ one(w), w)) return true;
  }
  return false;
}
bool traceable() {
  for (int v = 0; v < n; v++)
    if (path((one(n) - 1) ^ one(v), v)) return true;
  return false;
}
// Only a constructive success prunes. A timeout here keeps every completion.
bool quickPath(const Graph& g, Mask left, int end, int& fuel) {
  progressTick();
  if (!left) {
    if (learn_paths) path_certificate.reset();
    return true;
  }
  if (fuel <= 0) return false;
  --fuel;
  for (Mask s = g[end] & left; s; s &= s - 1) {
    int w = bit(s);
    if (quickPath(g, left ^ one(w), w, fuel)) {
      if (learn_paths && end >= r && w >= r)
        path_certificate.set(rowEdgeIndex(end, w));
      return true;
    }
  }
  return false;
}
// A guided shortcut still prunes the graph only by exhibiting a spanning path.
bool guidedPath(const Graph& g, Mask left, int end, int& fuel) {
  progressTick();
  if (!left) {
    if (learn_paths) path_certificate.reset();
    return true;
  }
  if (fuel <= 0) return false;
  --fuel;
  const Mask remaining = left | one(end);
  int forced_endpoints = 0;
  for (Mask b = left; b; b &= b - 1) {
    const int degree = popcount(g[bit(b)] & remaining);
    if (!degree) return false;
    if (degree == 1 && ++forced_endpoints > 1) return false;
  }
  array<pair<int, int>, limit> choices{};
  int count = 0;
  for (Mask b = g[end] & left; b; b &= b - 1) {
    const int v = bit(b);
    const int degree = popcount(g[v] & left);
    if (!degree && popcount(left) > 1) continue;
    choices[count++] = {degree, v};
  }
  sort(choices.begin(), choices.begin() + count);
  for (int i = 0; i < count; ++i)
    if (guidedPath(g, left ^ one(choices[i].second), choices[i].second, fuel)) {
      if (learn_paths && end >= r && choices[i].second >= r)
        path_certificate.set(rowEdgeIndex(end, choices[i].second));
      return true;
    }
  return false;
}
// For each subset, compute all endpoints of spanning paths in that subset.
bool exactSpanning(const Graph& g) {
  const Mask all = one(n) - 1;
  vector<Mask> ends(all + 1);
  for (int v = 0; v < n; ++v) ends[one(v)] = one(v);
  for (Mask s = 1; s < all; ++s) {
    if (!ends[s]) continue;
    for (Mask left = all ^ s; left; left &= left - 1) {
      const int v = bit(left);
      if (ends[s] & g[v]) ends[s | one(v)] |= one(v);
    }
  }
  return ends[all] != 0;
}

bool alreadySpanning(int i) {
  if (learn_paths) {
    Certificate present;
    for (int v = r; v < r + i; ++v)
      for (Mask b = adj[v] & ~(one(r) - 1) & (one(v) - 1); b; b &= b - 1)
        present.set(rowEdgeIndex(v, bit(b)));
    for (const auto& cert : learned_paths)
      if ((cert & present) == cert) {
        ++cache_hits;
        return true;
      }
  }
  Graph g{};
  copy_n(adj, n, g.begin());
  for (int j = i; j < m; j++) {
    g[r + j] = row[j];
    for (Mask t = row[j]; t; t &= t - 1) g[bit(t)] |= one(r + j);
  }
  // With more rows than columns, a cross-only path cannot start at a
  // column at order 13, k=4: a spanning alternating path starts at a row.
  if (i == 0 && exact_root_path) return exactSpanning(g);
  for (int v = 0; v < (all_path_starts ? n : r); v++) {
    int fuel = 200;
    if (guided_paths ? guidedPath(g, (one(n) - 1) ^ one(v), v, fuel)
                     : quickPath(g, (one(n) - 1) ^ one(v), v, fuel)) {
      if (learn_paths) rememberPath();
      return true;
    }
  }
  return false;
}
// A lexicographically greatest full sequence passes all introduced swaps.
bool greatestRowPrefix(int length) {
  for (int a = 0; a < length; ++a)
    for (int b = a + 1; b < length; ++b) {
      if (row[a] != row[b]) continue;
      const auto image = [a, b](int v) { return v == a ? b : v == b ? a : v; };
      for (int v = 0; v < length; ++v) {
        const Mask original = (adj[r + v] >> r) & (one(v) - 1);
        Mask swapped = 0;
        for (int u = 0; u < v; ++u)
          if (adj[r + image(v)] & one(r + image(u))) swapped |= one(u);
        if (swapped > original) return false;
        if (swapped < original) break;
      }
    }
  return true;
}
bool connectedAfterCuts(Mask pool, int count, Mask remaining) {
  if (!count) return connected(remaining);
  while (popcount(pool) >= count) {
    const Mask vertex = pool & -pool;
    pool ^= vertex;
    if (!connectedAfterCuts(pool, count - 1, remaining ^ vertex)) return false;
  }
  return true;
}
// Delete all unintroduced rows, then pad to a cut of size k-1.
bool prefixCanBeConnected(int i) {
  const int future = m - i;
  if (future >= k || !future) return true;
  const Mask prefix = one(r + i) - 1;
  return connectedAfterCuts(prefix, k - 1 - future, prefix);
}
void extend(int i) {
  if (prefix_connectivity && !prefixCanBeConnected(i)) {
    ++prefix_cuts;
    return;
  }
  if (row_symmetry && !greatestRowPrefix(i)) {
    ++symmetry_pruned;
    return;
  }
  progressTick();
  if (shortcut && (i == 0 || i >= 2) && alreadySpanning(i)) {
    ++shortcuts;
    return;
  }
  if (i == m) {
    ++leaves;
    for (Mask s : cuts)
      if (!connected(s)) return;
    ++connected_k;
    if (traceable()) return;
    ++hits;
    cout << "candidate";
    for (int v = 0; v < n; v++) cout << ' ' << adj[v];
    cout << endl;
    reportProgress("candidate");
    exit(3);
  }
  Mask must = 0, freebits = 0;
  for (int j = 0; j < i; j++) {
    int d = popcount(row[i] ^ row[j]);
    if (d > k) continue;
    if (d == k && (row[i] & row[j]))
      must |= one(r + j);
    else
      freebits |= one(r + j);
  }
  int v = r + i;
  for (Mask b = freebits;; b = (b - 1) & freebits) {
    Mask a = must | b | row[i];
    if (popcount(a) + m - i - 1 >= k) {
      ++branches;
      adj[v] = a;
      for (Mask t = a; t; t &= t - 1) adj[bit(t)] |= one(v);
      if (!forbidden(v)) extend(i + 1);
      for (Mask t = a; t; t &= t - 1) adj[bit(t)] ^= one(v);
      adj[v] = 0;
    }
    if (!b) break;
  }
}
// A maximal sorted row sequence must have maximal sorted prefixes.
bool canonical(int length) {
  progressTick();
  for (const auto& p : perms) {
    array<Mask, limit> alt{};
    for (int j = 0; j < length; j++) {
      Mask x = p[row[j]];
      int h = j;
      while (h && alt[h - 1] < x) {
        alt[h] = alt[h - 1];
        --h;
      }
      alt[h] = x;
    }
    if (lexicographical_compare(row, row + length, alt.begin(),
                                alt.begin() + length))
      return false;
  }
  return true;
}
// Every valid completion is a spanning subgraph of this allowed-edge graph.
bool possibleConnectivity() {
  Graph upper{};
  for (int v = 0; v < m; ++v) {
    upper[r + v] = row[v];
    for (Mask b = row[v]; b; b &= b - 1) upper[bit(b)] |= one(r + v);
    for (int u = 0; u < v; ++u)
      if (popcount(row[v] ^ row[u]) <= k) {
        upper[r + v] |= one(r + u);
        upper[r + u] |= one(r + v);
      }
  }
  for (int v = 0; v < n; ++v)
    if (popcount(upper[v]) < k) return false;
  for (Mask s : cuts) {
    Mask seen = s & -s;
    while (seen != s) {
      Mask more = seen;
      for (Mask b = seen; b; b &= b - 1) more |= upper[bit(b)];
      more &= s;
      if (more == seen) return false;
      seen = more;
    }
  }
  return true;
}
void generate(int i, Mask top) {
  progressTick();
  if (use_range && next_profile >= end_profile) return;
  if (i == m) {
    const auto ordinal = next_profile++;
    if (ordinal < begin_profile) return;
    ++profiles;
    if (query_profile) {
      cout << "{\"n\":" << n << ",\"k\":" << k << ",\"ordinal\":" << ordinal
           << ",\"rows\":[";
      for (int v = 0; v < m; ++v) {
        if (v) cout << ',';
        cout << row[v];
      }
      cout << "]}\n";
      ++profiles_completed;
      return;
    }
    for (int j = 0; j < m; j++)
      for (int h = 0; h < j; h++)
        if ((row[j] & row[h]) && popcount(row[j] ^ row[h]) > k) {
          ++profiles_completed;
          return;
        }
    ++pair_ok;
    if (possible_connectivity && !possibleConnectivity()) {
      ++possible_cuts;
      ++profiles_completed;
      return;
    }
    learned_paths.clear();
    extend(0);
    ++profiles_completed;
    return;
  }
  Mask required = 0;
  for (int v = 0; v < r; v++) {
    int need = k - (m - i - 1);
    for (int j = 0; j < i; j++) need -= int((row[j] >> v) & 1);
    if (need > 0) required |= one(v);
  }
  for (int a = int(top); a >= 0 && (!use_range || next_profile < end_profile);
       --a) {
    row[i] = Mask(a);
    if ((row[i] & required) != required) continue;
    if (canonical(i + 1)) generate(i + 1, row[i]);
  }
}
int main(int argc, char** argv) {
  if (argc < 3 || !readNumber(argv[1], n) || !readNumber(argv[2], k)) return 2;
  for (int i = 3; i < argc; ++i) {
    const string arg = argv[i];
    const string progress_prefix = "--progress-seconds=";
    if (arg == "--no-shortcut" && shortcut) {
      shortcut = false;
    } else if (arg == "--learn-paths" && !learn_paths) {
      learn_paths = true;
    } else if (arg == "--possible-connectivity" && !possible_connectivity) {
      possible_connectivity = true;
    } else if (arg == "--prefix-connectivity" && !prefix_connectivity) {
      prefix_connectivity = true;
    } else if (arg == "--guided-paths" && !guided_paths) {
      guided_paths = true;
    } else if (arg == "--all-path-starts" && !all_path_starts) {
      all_path_starts = true;
    } else if (arg == "--row-symmetry" && !row_symmetry) {
      row_symmetry = true;
    } else if (arg == "--exact-root-path" && !exact_root_path) {
      exact_root_path = true;
    } else if (arg.starts_with(progress_prefix) && !progress_seconds) {
      if (!readNumber(arg.substr(progress_prefix.size()), progress_seconds) ||
          progress_seconds <= 0 || progress_seconds > 86400)
        return 2;
    } else if (arg == "--query-profile" && !use_range && argc - i >= 2) {
      if (!readNumber(argv[++i], begin_profile)) return 2;
      end_profile = begin_profile + 1;
      if (!end_profile) return 2;
      use_range = query_profile = true;
    } else if (arg == "--profile-range" && !use_range && argc - i >= 3) {
      if (!readNumber(argv[++i], begin_profile) ||
          !readNumber(argv[++i], end_profile) || begin_profile >= end_profile)
        return 2;
      use_range = true;
    } else {
      return 2;
    }
  }
  if (n < 4 || n > limit || k < 1 || k > 5 || n < 2 * k + 2) return 2;
  r = k + 2;
  m = n - r;
  vector<int> q(r);
  iota(q.begin(), q.end(), 0);
  do {
    vector<Mask> p(one(r));
    for (Mask a = 1; a < one(r); a++) p[a] = p[a & (a - 1)] | one(q[bit(a)]);
    perms.push_back(move(p));
  } while (next_permutation(q.begin(), q.end()));
  for (Mask s = 1; s < one(n); s++) {
    if (popcount(s) == k + 3) trees[bit_width(s) - 1].push_back(s);
    if (popcount(s) == n - k + 1) cuts.push_back(s);
  }
  progress_start = Clock::now();
  progress_next = progress_start + chrono::seconds(progress_seconds);
  reportProgress("start");
  generate(0, one(r) - 2);
  if (use_range && next_profile != end_profile) {
    reportProgress("range-exceeds-domain");
    cerr << "profile range exceeds domain of " << next_profile << " profiles\n";
    return 2;
  }
  if (query_profile) return 0;
  reportProgress("complete");
  cout << "n " << n << " k " << k << " profiles " << profiles << " pair_ok "
       << pair_ok << " branches " << branches << " shortcuts " << shortcuts
       << " leaves " << leaves << " connected_at_least_k " << connected_k
       << " candidates " << hits;
  if (use_range)
    cout << " range_begin " << begin_profile << " range_end " << end_profile;
  if (row_symmetry) cout << " symmetry_pruned " << symmetry_pruned;
  if (all_path_starts) cout << " all_path_starts 1";
  if (guided_paths) cout << " guided_paths 1";
  if (prefix_connectivity) cout << " prefix_cuts " << prefix_cuts;
  if (possible_connectivity) cout << " possible_cuts " << possible_cuts;
  if (learn_paths)
    cout << " cache_hits " << cache_hits << " cache_stores " << cache_stores;
  cout << '\n';
  return 0;
}
