// Exhaust all internal graphs and all contiguous equal-mask groupings through
// five rows.
#define main searchProgram
#include "independent.cpp"
#undef main

int main() {
  r = 1;
  Count tested = 0;
  Count rejected = 0;
  for (int size = 1; size <= 5; ++size) {
    for (int split = 0; split < (1 << (size - 1)); ++split) {
      row[0] = 0;
      for (int v = 1; v < size; ++v)
        row[v] = row[v - 1] + ((split >> (v - 1)) & 1);
      for (Mask graph = 0; graph < one(size * (size - 1) / 2); ++graph) {
        Graph original{};
        int index = 0;
        for (int v = 1; v < size; ++v)
          for (int u = 0; u < v; ++u, ++index)
            if (graph & one(index)) {
              original[v] |= one(u);
              original[u] |= one(v);
            }
        vector<int> order(size);
        iota(order.begin(), order.end(), 0);
        vector<Mask> best(size);
        do {
          bool allowed = true;
          for (int v = 0; v < size; ++v) allowed &= row[v] == row[order[v]];
          if (!allowed) continue;
          vector<Mask> candidate(size);
          for (int v = 1; v < size; ++v)
            for (int u = 0; u < v; ++u)
              if (original[order[v]] & one(order[u])) candidate[v] |= one(u);
          best = max(best, candidate);
        } while (next_permutation(order.begin(), order.end()));
        fill_n(adj, limit, 0u);
        for (int v = 1; v < size; ++v)
          for (int u = 0; u < v; ++u)
            if (best[v] & one(u)) {
              adj[r + v] |= one(r + u);
              adj[r + u] |= one(r + v);
            }
        for (int length = 0; length <= size; ++length)
          if (!greatestRowPrefix(length)) {
            cerr << "removed the global maximum\n";
            return 1;
          }
        for (int v = 0; v < size; ++v) adj[r + v] = original[v] << r;
        rejected += !greatestRowPrefix(size);
        ++tested;
      }
    }
  }
  if (!rejected) return 1;
  cout << "Global maxima retained in all prefixes for " << tested
       << " graph/grouping pairs; " << rejected
       << " nonmaximal graphs rejected\n";
  return 0;
}
