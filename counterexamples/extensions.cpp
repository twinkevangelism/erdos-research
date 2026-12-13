#include <algorithm>
#include <array>
#include <bit>
#include <iostream>
#include <string>
using namespace std;
using Graph = array<int, 12>;
constexpr int full = 4095, base = 2047;
int bit(int s) { return countr_zero(unsigned(s)); }
int sizeOf(int s) { return popcount(unsigned(s)); }
void add(Graph& g, int u, int v) {
  g[u] |= 1 << v;
  g[v] |= 1 << u;
}
Graph core(int id) {
  Graph g{};
  for (int i = 0; i < 5; i++) {
    add(g, i, (i + 1) % 5);
    add(g, i, i + 5);
    add(g, i + 5, 5 + (i + (id == 2 ? 1 : 2)) % 5);
  }
  if (id == 1)
    for (int i = 0; i < 10; i++) g[i] ^= 1023 ^ (1 << i);
  if (id == 3 || id == 4) g = {};
  if (id == 3)
    for (int i = 0; i < 10; i++) add(g, i, (i + 1) % 10);
  if (id == 4)
    for (int i = 0; i < 4; i++)
      for (int j = 4; j < 10; j++) add(g, i, j);
  return g;
}
int neighbors(const Graph& g, int s) {
  int a = 0;
  for (; s; s &= s - 1) a |= g[bit(s)];
  return a;
}
bool connected(const Graph& g, int s) {
  int reach = s & -s;
  while (reach != s) {
    int t = reach | (s & neighbors(g, reach));
    if (t == reach) return false;
    reach = t;
  }
  return true;
}
bool passes189(const Graph& g) {
  int d[12];
  for (int i = 0; i < 12; i++) d[i] = sizeOf(g[i]);
  sort(d, d + 12);
  for (int i = 0; i < 12; i++) {
    int even = 0, seen = 0;
    bool parity = true;
    for (int a = 1 << i; a; a = neighbors(g, a) & ~seen) {
      seen |= a;
      if (parity) even += sizeOf(a);
      parity = !parity;
    }
    if (even > d[1] + 1) return false;
  }
  return true;
}
array<array<int, 4096>, 13> sets{};
int cnt[13]{};
int connectivity(const Graph& g) {
  for (int k = 1; k < 11; k++)
    for (int j = 0; j < cnt[k]; j++)
      if (!connected(g, full ^ sets[k][j])) return k;
  return 11;
}
bool tree(const Graph& g, int k) {
  if (k > 12) return false;
  for (int i = 0; i < cnt[k]; i++) {
    int s = sets[k][i], twice = 0;
    for (int a = s; a; a &= a - 1) twice += sizeOf(g[bit(a)] & s);
    if (twice == 2 * (k - 1) && connected(g, s)) return true;
  }
  return false;
}
int main(int argc, char** argv) {
  if (argc != 2) return 2;
  int id = stoi(argv[1]);
  if (id < 0 || id > 4) return 2;
  for (int s = 1; s <= full; s++) {
    int k = sizeOf(s);
    sets[k][cnt[k]++] = s;
  }
  int conn = 0, non = 0, k3 = 0, ham = 0;
  for (int a = 0; a < 1024; a++) {
    Graph g = core(id);
    for (int i = a; i; i &= i - 1) add(g, 10, bit(i));
    int ends[2048]{}, pairs[11]{};
    for (int s = 1; s <= base; s++)
      for (int i = s; i; i &= i - 1) {
        int v = bit(i), t = s ^ (1 << v);
        if (!t || (ends[t] & g[v])) ends[s] |= 1 << v;
      }
    for (int s = 1; s < 1024; s++)
      for (int i = ends[s]; i; i &= i - 1) pairs[bit(i)] |= ends[base ^ s];
    for (int b = 0; b <= base; b++) {
      bool path = (ends[base] & b) != 0;
      for (int i = b; !path && i; i &= i - 1) path = (pairs[bit(i)] & b) != 0;
      if ((a == 0 || a == 7 || a == 341 || a == 1023) &&
          (b == 0 || b == 2 || b == 17 || b == 341 || b == 1024 || b == 2047))
        cout << "sample " << id << ' ' << a << ' ' << b << ' ' << path << '\n';
      if (path) {
        ham++;
        conn++;
        continue;
      }
      Graph h = g;
      for (int i = b; i; i &= i - 1) add(h, 11, bit(i));
      if (!connected(h, full)) continue;
      conn++;
      non++;
      int k = connectivity(h);
      k3 += k >= 3;
      bool p = passes189(h), q = !tree(h, k + 3);
      if (p || q) {
        cout << "candidate " << id << ' ' << a << ' ' << b << " 189=" << p
             << " 199=" << q << '\n';
        return 3;
      }
    }
  }
  cout << "core " << id << " masks " << (1 << 21) << " connected " << conn
       << " spanning " << ham << " nontraceable " << non
       << " among_them_k_ge_3 " << k3 << " candidates 0\n";
}
