#define main searchProgram
#include "independent.cpp"
#undef main

int main() {
  learn_paths = true;
  guided_paths = true;
  all_path_starts = true;
  Count checked = 0;
  for (n = 2; n <= 6; ++n)
    for (Mask edges = 0; edges < one(n * (n - 1) / 2); ++edges) {
      Graph g{};
      int index = 0;
      for (int v = 1; v < n; ++v)
        for (int u = 0; u < v; ++u, ++index)
          if (edges & one(index)) {
            g[u] |= one(v);
            g[v] |= one(u);
          }
      for (r = 0; r <= n; ++r) {
        const Mask columns = one(r) - 1;
        bool independent = true;
        for (int v = 0; v < r; ++v)
          if (g[v] & columns) independent = false;
        if (!independent) continue;
        m = n - r;
        for (int mode = 0; mode < 2; ++mode)
          for (int start = 0; start < n; ++start) {
            int fuel = 100000;
            const bool found =
                mode ? guidedPath(g, (one(n) - 1) ^ one(start), start, fuel)
                     : quickPath(g, (one(n) - 1) ^ one(start), start, fuel);
            if (!found) continue;
            Graph reduced{};
            Certificate valid;
            for (int v = 0; v < n; ++v)
              for (int u = 0; u < v; ++u) {
                bool keep = false;
                if (v < r) continue;
                if (u < r)
                  keep = g[v] & one(u);
                else {
                  const int id = rowEdgeIndex(v, u);
                  valid.set(id);
                  keep = path_certificate.test(id);
                  if (keep && !(g[v] & one(u))) return 1;
                }
                if (keep) {
                  reduced[u] |= one(v);
                  reduced[v] |= one(u);
                }
              }
            if ((path_certificate & ~valid).any() || !exactSpanning(reduced))
              return 1;
            copy_n(g.begin(), n, adj);
            learned_paths.clear();
            rememberPath();
            const auto before = cache_hits;
            if (!alreadySpanning(m) || cache_hits != before + 1) return 1;
            learned_paths.clear();
            ++checked;
          }
      }
    }
  if (!checked) return 1;
  cout << "Validated " << checked << " learned path witnesses and cache hits\n";
  return 0;
}
