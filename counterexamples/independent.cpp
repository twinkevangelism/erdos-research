#include <algorithm>
#include <array>
#include <bit>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <string>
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
  if (!left) return true;
  if (fuel <= 0) return false;
  --fuel;
  for (Mask s = g[end] & left; s; s &= s - 1) {
    int w = bit(s);
    if (quickPath(g, left ^ one(w), w, fuel)) return true;
  }
  return false;
}
bool alreadySpanning(int i) {
  Graph g{};
  copy_n(adj, n, g.begin());
  for (int j = i; j < m; j++) {
    g[r + j] = row[j];
    for (Mask t = row[j]; t; t &= t - 1) g[bit(t)] |= one(r + j);
  }
  for (int v = 0; v < r; v++) {
    int fuel = 200;
    if (quickPath(g, (one(n) - 1) ^ one(v), v, fuel)) return true;
  }
  return false;
}
void extend(int i) {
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
void generate(int i, Mask top) {
  if (i == m) {
    ++profiles;
    for (int j = 0; j < m; j++)
      for (int h = 0; h < j; h++)
        if ((row[j] & row[h]) && popcount(row[j] ^ row[h]) > k) return;
    ++pair_ok;
    extend(0);
    return;
  }
  Mask required = 0;
  for (int v = 0; v < r; v++) {
    int need = k - (m - i - 1);
    for (int j = 0; j < i; j++) need -= int((row[j] >> v) & 1);
    if (need > 0) required |= one(v);
  }
  for (int a = int(top); a >= 0; --a) {
    row[i] = Mask(a);
    if ((row[i] & required) != required) continue;
    if (canonical(i + 1)) generate(i + 1, row[i]);
  }
}
int main(int argc, char** argv) {
  if (argc == 4 && string(argv[3]) == "--no-shortcut")
    shortcut = false;
  else if (argc != 3)
    return 2;
  n = stoi(argv[1]);
  k = stoi(argv[2]);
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
  generate(0, one(r) - 2);
  cout << "n " << n << " k " << k << " profiles " << profiles << " pair_ok "
       << pair_ok << " branches " << branches << " shortcuts " << shortcuts
       << " leaves " << leaves << " connected_at_least_k " << connected_k
       << " candidates " << hits << '\n';
}
