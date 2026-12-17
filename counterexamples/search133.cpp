#include <array>
#include <bit>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <string>
using namespace std;
array<unsigned, 16> adj;
array<int, 16> pathVertices;
int n;
bool decode(const string& s) {
  if (s.empty()) return false;
  n = int(static_cast<unsigned char>(s[0])) - 63;
  if (n < 2 || n > 16 || int(s.size()) != 1 + (n * (n - 1) / 2 + 5) / 6)
    return false;
  for (unsigned char c : s)
    if (c < 63 || c > 126) return false;
  adj.fill(0);
  int bit = 0;
  for (int v = 1; v < n; ++v)
    for (int u = 0; u < v; ++u, ++bit)
      if (((s[1 + bit / 6] - 63) >> (5 - bit % 6)) & 1) {
        adj[u] |= 1u << v;
        adj[v] |= 1u << u;
      }
  return true;
}
int radius() {
  int result = n;
  unsigned full = (1u << n) - 1;
  for (int root = 0; root < n; ++root) {
    unsigned seen = 1u << root, frontier = seen;
    int eccentricity = 0;
    while (frontier) {
      unsigned next = 0;
      for (unsigned b = frontier; b; b &= b - 1) next |= adj[countr_zero(b)];
      frontier = next & ~seen;
      if (frontier) ++eccentricity;
      seen |= frontier;
    }
    if (seen != full) return -1;
    result = min(result, eccentricity);
  }
  return result;
}
bool extend(int v, unsigned forbidden, int depth, int target) {
  pathVertices[depth - 1] = v;
  if (depth == target) return true;
  for (unsigned choices = adj[v] & ~forbidden; choices;
       choices &= choices - 1) {
    int w = countr_zero(choices);
    if (extend(w, forbidden | adj[v] | (1u << v), depth + 1, target))
      return true;
  }
  return false;
}
int main(int argc, char** argv) {
  if (argc != 2) return 2;
  string line;
  uint64_t graphs = 0;
  while (getline(cin, line)) {
    if (!decode(line)) return 2;
    for (int u = 0; u < n; ++u)
      for (int v = 0; v < u; ++v)
        if (popcount(adj[u] & adj[v]) >= 2) return 2;
    int rad = radius(), twiceEdges = 0, triangles = 0;
    if (rad < 0) return 2;
    for (int u = 0; u < n; ++u) {
      twiceEdges += popcount(adj[u]);
      for (int v = u + 1; v < n; ++v)
        if ((adj[u] >> v) & 1)
          for (int w = v + 1; w < n; ++w)
            triangles += ((adj[u] & adj[v]) >> w) & 1;
    }
    int extra = twiceEdges - 3 * triangles;
    int target = rad + (extra + n - 1) / n;
    bool found = false;
    if (target <= n)
      for (int v = 0; v < n && !found; ++v)
        found = extend(v, 1u << v, 1, target);
    if (!found) {
      ofstream candidate(argv[1]);
      if (!candidate) return 2;
      candidate << "{\"n\":" << n << ",\"edges\":[";
      bool first = true;
      for (int v = 0; v < n; ++v)
        for (int u = 0; u < v; ++u)
          if ((adj[u] >> v) & 1) {
            candidate << (first ? "" : ",") << '[' << u << ',' << v << ']';
            first = false;
          }
      candidate << "],\"graph6\":" << quoted(line) << ",\"radius\":" << rad
                << ",\"extra\":" << extra << ",\"target\":" << target << "}\n";
      cerr << "{\"status\":\"candidate\",\"previous_graphs\":" << graphs
           << "}\n";
      return 3;
    }
    uint64_t certificate = 0;
    for (int i = 0; i < target; ++i)
      certificate |= uint64_t(pathVertices[i]) << (4 * i);
    cout << line << ' ' << target << ' ' << certificate << '\n';
    ++graphs;
    if (graphs % 100000 == 0) cerr << "{\"progress\":" << graphs << "}\n";
  }
  if (!cin.eof() || !graphs) return 2;
  cerr << "{\"status\":\"complete\",\"graphs\":" << graphs << "}\n";
}
