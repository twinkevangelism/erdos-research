// Independently rebuild each allowed-edge graph and check all small vertex
// cuts.
#define main searchProgram
#include "independent.cpp"
#undef main

bool directUpperConnected(const vector<vector<int>>& neighbors,
                          Mask remaining) {
  vector<int> queue{bit(remaining)};
  vector<bool> seen(n);
  seen[queue.front()] = true;
  for (size_t i = 0; i < queue.size(); ++i)
    for (int v : neighbors[queue[i]])
      if ((remaining & one(v)) && !seen[v]) {
        seen[v] = true;
        queue.push_back(v);
      }
  for (int v = 0; v < n; ++v)
    if ((remaining & one(v)) && !seen[v]) return false;
  return true;
}
int main() {
  Count tested = 0;
  for (k = 1; k <= 2; ++k) {
    r = k + 2;
    for (m = k; m <= 4; ++m) {
      n = r + m;
      const Mask full = one(n) - 1;
      cuts.clear();
      for (Mask s = 0; s <= full; ++s)
        if (popcount(s) == n - k + 1) cuts.push_back(s);
      for (Mask matrix = 0; matrix < one(r * m); ++matrix) {
        for (int v = 0; v < m; ++v) row[v] = (matrix >> (r * v)) & (one(r) - 1);
        vector<vector<int>> neighbors(n);
        for (int v = 0; v < n; ++v)
          for (int u = 0; u < v; ++u) {
            bool edge = false;
            if (u < r && v >= r) edge = bool(row[v - r] & one(u));
            if (u >= r) {
              int difference = 0;
              for (int c = 0; c < r; ++c)
                difference +=
                    bool(row[v - r] & one(c)) != bool(row[u - r] & one(c));
              edge = difference <= k;
            }
            if (edge) {
              neighbors[u].push_back(v);
              neighbors[v].push_back(u);
            }
          }
        bool expected = true;
        for (Mask remove = 0; remove <= full; ++remove)
          if (popcount(remove) == k - 1 &&
              !directUpperConnected(neighbors, full ^ remove))
            expected = false;
        if (possibleConnectivity() != expected) {
          cerr << "possible-completion cut mismatch\n";
          return 1;
        }
        ++tested;
      }
    }
  }
  cout << "Possible-completion connectivity matched direct cuts on " << tested
       << " small incidence matrices\n";
  return 0;
}
