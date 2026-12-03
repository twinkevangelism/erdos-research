#include <algorithm>
#include <bit>
#include <charconv>
#include <cstdint>
#include <iostream>
#include <optional>
#include <stdexcept>
#include <string>
#include <string_view>
#include <vector>

using Mask = std::uint64_t;

Mask vertex_bit(int vertex) {
    return Mask{1} << vertex;
}

Mask take_lowest(Mask& vertices) {
    const Mask bit = vertices & (Mask{0} - vertices);
    vertices ^= bit;
    return bit;
}

struct Graph {
    explicit Graph(int order) : neighbors(order) {}

    void add_edge(int u, int v) {
        neighbors[u] |= vertex_bit(v);
        neighbors[v] |= vertex_bit(u);
    }

    Mask vertices() const {
        return neighbors.size() == 64 ? ~Mask{0} : vertex_bit(neighbors.size()) - 1;
    }

    std::vector<Mask> neighbors;
};

void maximal_cliques(const Graph& graph, Mask clique, Mask pending, Mask visited,
                     std::vector<Mask>& result) {
    if ((pending | visited) == 0) {
        if (std::popcount(clique) >= 2) {
            result.push_back(clique);
        }
        return;
    }

    int best_count = -1;
    Mask branches = pending;
    for (Mask pivots = pending | visited; pivots != 0; ) {
        const Mask pivot = take_lowest(pivots);
        const Mask neighbors = graph.neighbors[std::countr_zero(pivot)];
        const int count = std::popcount(pending & neighbors);
        if (count > best_count) {
            best_count = count;
            branches = pending & ~neighbors;
        }
    }
    while (branches != 0) {
        const Mask bit = take_lowest(branches);
        const Mask neighbors = graph.neighbors[std::countr_zero(bit)];
        maximal_cliques(graph, clique | bit, pending & neighbors, visited & neighbors, result);
        pending ^= bit;
        visited |= bit;
    }
}

class FreeSets {
public:
    explicit FreeSets(const Graph& graph) : vertices_(graph.vertices()) {
        maximal_cliques(graph, 0, vertices_, 0, cliques_);
        std::sort(cliques_.begin(), cliques_.end());
    }

    std::optional<Mask> find(int size) const {
        return find(size, vertices_, 0);
    }

    bool contains_clique(Mask vertices) const {
        return std::ranges::any_of(cliques_, [vertices](Mask clique) {
            return (vertices & clique) == clique;
        });
    }

    void write_dimacs(int order, int size, std::ostream& out) const {
        auto prefix = [order, size](int i, int j) {
            return order + i * (size + 1) + j + 1;
        };
        const auto clauses = cliques_.size() + order + size + 2 + 4 * order * size;
        out << "p cnf " << prefix(order, size) << ' ' << clauses << '\n';
        for (Mask clique : cliques_) {
            while (clique != 0) {
                out << -(std::countr_zero(take_lowest(clique)) + 1) << ' ';
            }
            out << "0\n";
        }

        for (int i = 0; i <= order; ++i) {
            out << prefix(i, 0) << " 0\n";
        }
        for (int j = 1; j <= size; ++j) {
            out << -prefix(0, j) << " 0\n";
        }
        for (int i = 1; i <= order; ++i) {
            for (int j = 1; j <= size; ++j) {
                const int p = prefix(i, j);
                const int a = prefix(i - 1, j);
                const int b = prefix(i - 1, j - 1);
                // p is equivalent to a or (i and b).
                out << -a << ' ' << p << " 0\n"
                    << -i << ' ' << -b << ' ' << p << " 0\n"
                    << -p << ' ' << a << ' ' << i << " 0\n"
                    << -p << ' ' << a << ' ' << b << " 0\n";
            }
        }
        out << prefix(order, size) << " 0\n";
    }

private:
    std::optional<Mask> find(int size, Mask allowed, Mask forced) const {
        if (std::popcount(allowed) < size) {
            return std::nullopt;
        }

        Mask conflict = 0;
        int best_count = 65;
        for (const Mask clique : cliques_) {
            if ((allowed & clique) == clique) {
                const Mask optional = clique & ~forced;
                const int count = std::popcount(optional);
                if (count == 0) {
                    return std::nullopt;
                }
                if (count < best_count) {
                    best_count = count;
                    conflict = optional;
                }
            }
        }

        int forced_size = std::popcount(forced);
        if (conflict == 0) {
            Mask optional = allowed & ~forced;
            for (; forced_size < size; ++forced_size) {
                forced |= take_lowest(optional);
            }
            return forced;
        }

        // The branches partition k-sets by the first omitted conflict vertex.
        while (conflict != 0 && forced_size < size) {
            const Mask bit = take_lowest(conflict);
            if (const auto witness = find(size, allowed ^ bit, forced)) {
                return witness;
            }
            forced |= bit;
            ++forced_size;
        }
        if (forced_size == size && !contains_clique(forced)) {
            return forced;
        }
        return std::nullopt;
    }

    Mask vertices_;
    std::vector<Mask> cliques_;
};

Graph read_graph(int order, std::istream& input) {
    Graph graph(order);
    input >> std::ws;
    while (!input.eof()) {
        int u, v;
        if (!(input >> u >> v) || u < 0 || u >= order || v < 0 || v >= order || u == v) {
            throw std::invalid_argument("expected an edge between two distinct vertices in range");
        }
        if ((graph.neighbors[u] & vertex_bit(v)) != 0) {
            throw std::invalid_argument("duplicate undirected edge");
        }
        graph.add_edge(u, v);
        input >> std::ws;
    }
    return graph;
}

void calibrate(std::ostream& out) {
    out << "n,edge_mask,beta\n";
    for (int n = 1; n <= 5; ++n) {
        const Mask graph_count = vertex_bit(n * (n - 1) / 2);
        for (Mask edge_mask = 0; edge_mask < graph_count; ++edge_mask) {
            Graph graph(n);
            int edge = 0;
            for (int u = 0; u < n; ++u) {
                for (int v = u + 1; v < n; ++v, ++edge) {
                    if ((edge_mask & vertex_bit(edge)) != 0) {
                        graph.add_edge(u, v);
                    }
                }
            }

            const FreeSets free(graph);
            int beta = 0;
            for (int k = 1; k <= n; ++k) {
                if (const auto witness = free.find(k)) {
                    if (beta != k - 1 || std::popcount(*witness) != k ||
                        (graph.vertices() & *witness) != *witness || free.contains_clique(*witness)) {
                        throw std::logic_error("invalid calibration result");
                    }
                    beta = k;
                }
            }
            out << n << ',' << edge_mask << ',' << beta << '\n';
        }
    }
}

int parse_int(std::string_view str, int limit) {
    int value = 0;
    const auto [end, error] = std::from_chars(str.data(), str.data() + str.size(), value);
    if (error != std::errc{} || end != str.data() + str.size() || value < 0 || value > limit) {
        throw std::invalid_argument("expected an integer in [0, " + std::to_string(limit) + "]");
    }
    return value;
}

int main(int argc, char* argv[]) {
    try {
        if (argc == 2 && std::string_view(argv[1]) == "calibrate") {
            calibrate(std::cout);
            return 0;
        }
        if (argc != 4) {
            throw std::invalid_argument("usage: search calibrate | search (query|dimacs) ORDER SIZE");
        }
        const std::string_view mode = argv[1];
        if (mode != "query" && mode != "dimacs") {
            throw std::invalid_argument("expected query or dimacs");
        }
        const int order = parse_int(argv[2], 64);
        const int size = parse_int(argv[3], order);
        const FreeSets free(read_graph(order, std::cin));
        if (mode == "dimacs") {
            free.write_dimacs(order, size, std::cout);
        } else if (auto witness = free.find(size)) {
            std::cout << "FREE";
            while (*witness != 0) {
                std::cout << ' ' << std::countr_zero(take_lowest(*witness));
            }
            std::cout << '\n';
        } else {
            std::cout << "NO FREE SET\n";
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
