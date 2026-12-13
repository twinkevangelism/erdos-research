// Compare the guided shortcut with an independent endpoint subset DP.
#define main searchProgram
#include "independent.cpp"
#undef main

int main() {
  Count graph_count = 0, path_count = 0;
  for (int size = 2; size <= 6; ++size) {
    const Mask full = one(size) - 1;
    for (Mask edges = 0; edges < one(size * (size - 1) / 2); ++edges) {
      Graph g{};
      int index = 0;
      for (int v = 1; v < size; ++v)
        for (int u = 0; u < v; ++u, ++index)
          if (edges & one(index)) {
            g[v] |= one(u);
            g[u] |= one(v);
          }
      array<Mask, 64> endpoints{};
      for (Mask s = 1; s <= full; ++s)
        for (Mask b = s; b; b &= b - 1) {
          const int v = bit(b);
          const Mask previous = s ^ one(v);
          if (!previous || (endpoints[previous] & g[v])) endpoints[s] |= one(v);
        }
      for (int v = 0; v < size; ++v) {
        int fuel = 100000;
        const bool found = guidedPath(g, full ^ one(v), v, fuel);
        if (found != bool(endpoints[full] & one(v))) {
          cerr << "guided path mismatch\n";
          return 1;
        }
        ++path_count;
      }
      ++graph_count;
    }
  }
  cout << "Guided path decisions matched endpoint DP on " << graph_count
       << " labelled graphs and " << path_count << " fixed starts\n";
  return 0;
}
