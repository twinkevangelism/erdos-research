#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
int main() {
  string line;
  uint64_t count = 0;
  array<uint64_t, 17> orders{};
  while (getline(cin, line)) {
    istringstream input(line);
    string encoded, trailing;
    int length;
    uint64_t certificate;
    if (!(input >> encoded >> length >> certificate) || (input >> trailing))
      return 2;
    if (encoded.empty()) return 2;
    int n = int(static_cast<unsigned char>(encoded[0])) - 63;
    if (n < 2 || n > 16 || length < 2 || length > n ||
        int(encoded.size()) != 1 + (n * (n - 1) / 2 + 5) / 6)
      return 2;
    for (unsigned char c : encoded)
      if (c < 63 || c > 126) return 2;
    bool edge[16][16]{};
    int position = 1, mask = 32;
    for (int col = 1; col < n; ++col)
      for (int row = 0; row < col; ++row) {
        edge[row][col] = edge[col][row] = bool((encoded[position] - 63) & mask);
        mask >>= 1;
        if (!mask) {
          mask = 32;
          ++position;
        }
      }
    for (int u = 0; u < n; ++u)
      for (int v = u + 1; v < n; ++v) {
        int common = 0;
        for (int w = 0; w < n; ++w) common += edge[u][w] && edge[v][w];
        if (common > 1) return 2;
      }
    int distance[16][16];
    for (int u = 0; u < n; ++u)
      for (int v = 0; v < n; ++v)
        distance[u][v] = u == v ? 0 : edge[u][v] ? 1 : 1000;
    for (int w = 0; w < n; ++w)
      for (int u = 0; u < n; ++u)
        for (int v = 0; v < n; ++v)
          distance[u][v] = min(distance[u][v], distance[u][w] + distance[w][v]);
    int radius = n;
    for (int u = 0; u < n; ++u) {
      int eccentricity = *max_element(distance[u], distance[u] + n);
      if (eccentricity >= 1000) return 2;
      radius = min(radius, eccentricity);
    }
    int totalLocal = 0;
    for (int v = 0; v < n; ++v) {
      vector<int> neighbors;
      for (int u = 0; u < n; ++u)
        if (edge[u][v]) neighbors.push_back(u);
      int best = 0;
      for (int subset = (1 << neighbors.size()) - 1; subset > 0; --subset) {
        int size = popcount(unsigned(subset));
        if (size <= best) continue;
        bool independent = true;
        for (int i = 0; i < int(neighbors.size()) && independent; ++i)
          if ((subset >> i) & 1)
            for (int j = 0; j < i; ++j)
              if (((subset >> j) & 1) && edge[neighbors[i]][neighbors[j]])
                independent = false;
        if (independent) best = size;
      }
      totalLocal += best;
    }
    if (n * (length - radius) < totalLocal) return 2;
    vector<int> path;
    for (int i = 0; i < length; ++i) {
      int v = int((certificate >> (4 * i)) & 15);
      if (v >= n || find(path.begin(), path.end(), v) != path.end()) return 2;
      path.push_back(v);
    }
    if (length < 16 && (certificate >> (4 * length))) return 2;
    for (int i = 0; i < length; ++i)
      for (int j = 0; j < i; ++j)
        if (edge[path[i]][path[j]] != (i == j + 1)) return 2;
    ++count;
    ++orders[n];
  }
  if (!cin.eof() || !count) return 2;
  cout << "{\"verified\":" << count << ",\"orders\":{";
  bool first = true;
  for (int n = 2; n <= 16; ++n)
    if (orders[n]) {
      cout << (first ? "" : ",") << '\"' << n << "\":" << orders[n];
      first = false;
    }
  cout << "}}\n";
}
