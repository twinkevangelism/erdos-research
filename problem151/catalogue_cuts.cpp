#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <set>
#include <stdexcept>
#include <string>
#include <tuple>
#include <utility>

using Mask = std::uint32_t;
constexpr int order = 22;
using Graph = std::array<Mask, order>;
using Counts = std::tuple<int, int, int>;  // Zero edges, singleton edges, crossing edges.

Graph parse_graph6(const std::string& line) {
    if (line.size() != 40 || line[0] != 'U') {
        throw std::runtime_error("invalid order-22 graph6 record");
    }
    Graph graph{};
    int bit = 0;
    for (int b = 1; b < order; ++b) {
        for (int a = 0; a < b; ++a, ++bit) {
            const int value = line[1 + bit / 6] - 63;
            if (value < 0 || value > 63) {
                throw std::runtime_error("invalid graph6 payload");
            }
            if (value & (1 << (5 - bit % 6))) {
                graph[a] |= Mask{1} << b;
                graph[b] |= Mask{1} << a;
            }
        }
    }
    return graph;
}

bool independent_set(const Graph& graph, Mask allowed, int size) {
    if (size == 0) {
        return true;
    }
    while (std::popcount(allowed) >= size) {
        const int v = std::countr_zero(allowed);
        allowed ^= Mask{1} << v;
        if (independent_set(graph, allowed & ~graph[v], size - 1)) {
            return true;
        }
    }
    return false;
}

int verify_record(const Graph& graph) {
    int total_degree = 0;
    for (int v = 0; v < order; ++v) {
        total_degree += std::popcount(graph[v]);
        for (Mask pending = graph[v]; pending; pending &= pending - 1) {
            const int w = std::countr_zero(pending);
            if (graph[v] & graph[w]) {
                throw std::runtime_error("record contains a triangle");
            }
        }
    }
    if (independent_set(graph, (Mask{1} << order) - 1, 7) || total_degree < 120) {
        throw std::runtime_error("record violates the catalogue bounds");
    }
    return total_degree / 2;
}

void enumerate(const Graph& graph, int total, int next, int left, Mask selected,
               int sum_degree, int inside, std::set<Counts>& counts, std::uint64_t& examined) {
    if (left == 0) {
        const int cross = sum_degree - 2 * inside;
        counts.emplace(total - inside - cross, inside, cross);
        ++examined;
        return;
    }
    for (int v = next; v <= order - left; ++v) {
        enumerate(graph, total, v + 1, left - 1, selected | (Mask{1} << v),
                  sum_degree + std::popcount(graph[v]),
                  inside + std::popcount(graph[v] & selected), counts, examined);
    }
}

bool dominates(const Counts& row, const Counts& other) {
    const auto [z, a, cross] = row;
    const auto [other_z, other_a, other_cross] = other;
    return other != row && other_z <= z && other_a <= a && other_cross <= cross;
}

int main(int argc, char** argv) {
    try {
        if (argc != 2) {
            throw std::runtime_error("usage: catalogue_cuts PATH_TO_R37_22.G6");
        }
        std::ifstream input(argv[1]);
        if (!input) {
            throw std::runtime_error("could not open catalogue");
        }
        std::array<std::set<Counts>, 2> cuts;
        std::array<std::uint64_t, 2> examined{};
        std::set<std::string> records;
        std::set<std::pair<int, int>> degree_limits;
        for (std::string line; std::getline(input, line); ) {
            if (!records.insert(line).second) {
                throw std::runtime_error("duplicate catalogue record");
            }
            const Graph graph = parse_graph6(line);
            const int total = verify_record(graph);
            int low4 = 0;
            int low5 = 0;
            for (const Mask neighbors : graph) {
                const int degree = std::popcount(neighbors);
                if (degree < 4 || degree > 6) {
                    throw std::runtime_error("record has degree outside 4 through 6");
                }
                low4 += degree <= 4;
                low5 += degree <= 5;
            }
            if (!((low4 == 0 && low5 <= 12) || (low4 <= 2 && low5 <= 4))) {
                throw std::runtime_error("record is outside the cumulative degree envelope");
            }
            degree_limits.emplace(low4, low5);
            for (int i = 0; i < 2; ++i) {
                enumerate(graph, total, 0, 5 + i, 0, 0, 0, cuts[i], examined[i]);
            }
        }
        if (records.size() != 191) {
            throw std::runtime_error("expected all 191 records");
        }
        for (const auto& [low4, low5] : degree_limits) {
            std::cerr << "cumulative_degrees=" << low4 << ',' << low5 << '\n';
        }
        std::cout << "singleton_size,zero_edges,singleton_edges,cross_edges\n";
        for (int i = 0; i < 2; ++i) {
            std::cerr << "size=" << 5 + i << " cuts=" << examined[i]
                      << " distinct_triples=" << cuts[i].size() << '\n';
            for (const auto& row : cuts[i]) {
                if (std::ranges::none_of(cuts[i], [&](const Counts& other) {
                    return dominates(row, other);
                })) {
                    const auto [z, a, cross] = row;
                    std::cout << 5 + i << ',' << z << ',' << a << ',' << cross << '\n';
                }
            }
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
