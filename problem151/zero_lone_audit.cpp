// Replay the sparse zero-fibre exclusions from graph6 input produced by geng.
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using Mask = std::uint32_t;
constexpr int order = 13;
constexpr Mask full = (Mask{1} << order) - 1;
constexpr int exterior = 24;
using Graph = std::array<Mask, order>;

Graph parse(const std::string& record) {
    if (record.size() != 14 || record[0] != 'L') {
        throw std::runtime_error("expected an order-13 graph6 record");
    }
    Graph graph{};
    int bit = 0;
    for (int v = 1; v < order; ++v) {
        for (int u = 0; u < v; ++u, ++bit) {
            const int group = record[1 + bit / 6] - 63;
            if (group < 0 || group > 63) {
                throw std::runtime_error("invalid graph6 payload");
            }
            if (group & (1 << (5 - bit % 6))) {
                graph[u] |= Mask{1} << v;
                graph[v] |= Mask{1} << u;
            }
        }
    }
    return graph;
}

bool independent(const Graph& graph, Mask available, int target) {
    if (target == 0) {
        return true;
    }
    while (std::popcount(available) >= target) {
        const auto v = std::countr_zero(available);
        available &= available - 1;
        if (independent(graph, available & ~graph[v], target - 1)) {
            return true;
        }
    }
    return false;
}

void cliques(const Graph& graph, Mask chosen, Mask common, Mask upper,
             std::vector<Mask>& maximal) {
    if (!common && std::popcount(chosen) >= 2) {
        maximal.push_back(chosen);
        return;
    }
    while (upper) {
        const auto v = std::countr_zero(upper);
        upper &= upper - 1;
        cliques(graph, chosen | (Mask{1} << v), common & graph[v], upper & graph[v], maximal);
    }
}

bool has_free_seven(const Graph& graph, const std::vector<Mask>& sevens) {
    std::vector<Mask> maximal;
    cliques(graph, 0, full, full, maximal);
    for (const Mask set : sevens) {
        bool free = true;
        for (const Mask clique : maximal) {
            if ((set & clique) == clique) {
                free = false;
                break;
            }
        }
        if (free) {
            return true;
        }
    }
    return false;
}

std::vector<Mask> minimal_lone_sets(const Graph& graph) {
    // alpha[S] is computed from deleting v or taking v and deleting its neighbors.
    std::array<std::uint8_t, full + 1> alpha{};
    for (Mask set = 1; set <= full; ++set) {
        const auto v = std::countr_zero(set);
        const Mask rest = set & (set - 1);
        const int without = alpha[rest];
        const int with = 1 + alpha[rest & ~graph[v]];
        alpha[set] = without >= with ? without : with;
    }
    std::vector<Mask> possible;
    for (Mask set = 0; set <= full; ++set) {
        if (alpha[set] != std::popcount(set) || alpha[full ^ set] >= 6) {
            continue;
        }
        bool minimal = true;
        for (Mask part = set; part; part &= part - 1) {
            const Mask omitted = part & (-part);
            if (alpha[(full ^ set) | omitted] < 6) {
                minimal = false;
                break;
            }
        }
        if (minimal) {
            possible.push_back(set);
        }
    }
    return possible;
}

bool capacity_obstruction(const Graph& graph, const std::vector<Mask>& alternatives) {
    std::array<int, full + 1> capacity{};
    for (Mask set = 1; set <= full; ++set) {
        const auto v = std::countr_zero(set);
        capacity[set] = capacity[set & (set - 1)] + 9 - std::popcount(graph[v]);
        const int load = capacity[set] / exterior + 1;
        bool every = true;
        for (const Mask lone : alternatives) {
            if (std::popcount(set & lone) < load) {
                every = false;
                break;
            }
        }
        if (every) {
            return true;
        }
    }
    return false;
}

struct Counts {
    int records = 0;
    int independent_seven = 0;
    int other_free_seven = 0;
    int no_lone_set = 0;
    int insufficient_capacity = 0;
    int survivors = 0;
};

int main(int argc, char** argv) {
    try {
        const bool list = argc == 2 && std::string(argv[1]) == "--survivors";
        if (argc > 2 || (argc == 2 && !list)) {
            throw std::runtime_error("usage: zero_lone_audit [--survivors] < geng-output");
        }
        std::vector<Mask> sevens;
        for (Mask set = 1; set <= full; ++set) {
            if (std::popcount(set) == 7) {
                sevens.push_back(set);
            }
        }
        std::array<Counts, 3 * order + 1> totals{};
        for (std::string record; std::getline(std::cin, record); ) {
            const Graph graph = parse(record);
            int degree_sum = 0;
            for (const Mask neighbors : graph) {
                const int degree = std::popcount(neighbors);
                if (degree > 6) {
                    throw std::runtime_error("input graph has degree greater than six");
                }
                degree_sum += degree;
            }
            Counts& counts = totals[degree_sum / 2];
            ++counts.records;
            if (independent(graph, full, 7)) {
                ++counts.independent_seven;
                continue;
            }
            if (has_free_seven(graph, sevens)) {
                ++counts.other_free_seven;
                continue;
            }
            const auto lone = minimal_lone_sets(graph);
            if (lone.empty()) {
                ++counts.no_lone_set;
            } else if (capacity_obstruction(graph, lone)) {
                ++counts.insufficient_capacity;
            } else {
                ++counts.survivors;
                if (list) {
                    std::cout << record << '\n';
                }
            }
        }
        auto& output = list ? std::cerr : std::cout;
        output << "edges,graphs,independent_seven,other_free_seven,no_lone_set,capacity,survivors\n";
        for (std::size_t e = 0; e < totals.size(); ++e) {
            const auto& c = totals[e];
            if (c.records) {
                output << e << ',' << c.records << ',' << c.independent_seven << ','
                       << c.other_free_seven << ',' << c.no_lone_set << ','
                       << c.insufficient_capacity << ',' << c.survivors << '\n';
            }
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
