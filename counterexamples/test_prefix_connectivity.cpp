// Compare prefix cut tests with direct breadth-first connectivity checks.
#define main searchProgram
#include "independent.cpp"
#undef main

bool directConnected(Mask allowed) {
  array<int, limit> queue{};
  int head = 0, tail = 0;
  const int start = bit(allowed);
  queue[tail++] = start;
  Mask seen = one(start);
  while (head < tail) {
    const int v = queue[head++];
    for (int w = 0; w < n; ++w)
      if ((allowed & one(w)) && !(seen & one(w)) && (adj[v] & one(w))) {
        seen |= one(w);
        queue[tail++] = w;
      }
  }
  return seen == allowed;
}
int main() {
  Count checks = 0, graphs = 0;
  for (n = 2; n <= 6; ++n)
    for (Mask edges = 0; edges < one(n * (n - 1) / 2); ++edges) {
      fill_n(adj, limit, 0u);
      int index = 0;
      for (int v = 1; v < n; ++v)
        for (int u = 0; u < v; ++u, ++index)
          if (edges & one(index)) {
            adj[v] |= one(u);
            adj[u] |= one(v);
          }
      r = 1;
      m = n - 1;
      for (k = 1; k < n; ++k)
        for (int length = 1; length <= n; ++length) {
          const int future = n - length;
          const Mask prefix = one(length) - 1;
          bool expected = true;
          if (future && future < k) {
            const int removed = k - 1 - future;
            for (Mask cut = 0; cut <= prefix; ++cut)
              if (popcount(cut) == removed && !directConnected(prefix ^ cut))
                expected = false;
          }
          if (prefixCanBeConnected(length - 1) != expected) {
            cerr << "prefix cut mismatch\n";
            return 1;
          }
          ++checks;
        }
      ++graphs;
    }
  cout << "Prefix cuts matched direct BFS on " << graphs
       << " labelled graphs and " << checks
       << " graph/connectivity/prefix cases\n";
  return 0;
}
