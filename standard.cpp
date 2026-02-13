#include <cstdint>
#include <iostream>
#include <stack>
#include <vector>

/**
 * @brief Returns true if the given number is a power of two.
 *
 * @param value The number to test.
 * @return True if value is a power of two, otherwise false.
 */
static bool isPowerOfTwo(std::int64_t value) {
    return value > 0 && (value & (value - 1)) == 0;
}

/**
 * @brief Builds a rooted tree representation using an iterative DFS.
 *
 * Produces:
 * - parentVertex[vertex]: parent of vertex in the rooted tree (0 for the root).
 * - dfsOrder: discovery order where every parent appears before its descendants.
 *
 * @param rootVertex The chosen root vertex.
 * @param adjacencyList Undirected adjacency list of the tree.
 * @param parentVertex Output parent array.
 * @param dfsOrder Output DFS discovery order.
 */
static void buildParentAndOrder(
    int rootVertex,
    const std::vector<std::vector<int>>& adjacencyList,
    std::vector<int>& parentVertex,
    std::vector<int>& dfsOrder
) {
    std::stack<int> vertexStack;
    vertexStack.push(rootVertex);
    parentVertex[rootVertex] = 0;

    while (!vertexStack.empty()) {
        int currentVertex = vertexStack.top();
        vertexStack.pop();

        dfsOrder.push_back(currentVertex);

        for (int neighborVertex : adjacencyList[currentVertex]) {
            if (neighborVertex == parentVertex[currentVertex]) {
                continue;
            }
            parentVertex[neighborVertex] = currentVertex;
            vertexStack.push(neighborVertex);
        }
    }
}

/**
 * @brief Solves the stable maximum matching problem on a tree and counts optimal solutions.
 *
 * Reads input, runs a tree DP with counting, and prints:
 * - Maximum number of stable matched edges.
 * - Number of optimal matchings modulo 1e9+7.
 *
 * @return Exit status code.
 */
int main() {
    static constexpr std::int64_t kMod = 1000000007LL;

    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int vertexCount = 0;
    std::cin >> vertexCount;

    std::vector<std::int64_t> charges(vertexCount + 1, 0);
    for (int vertexIndex = 1; vertexIndex <= vertexCount; vertexIndex++) {
        std::cin >> charges[vertexIndex];
    }

    std::vector<std::vector<int>> adjacencyList(vertexCount + 1);
    for (int edgeIndex = 0; edgeIndex < vertexCount - 1; edgeIndex++) {
        int firstVertex = 0;
        int secondVertex = 0;
        std::cin >> firstVertex >> secondVertex;
        adjacencyList[firstVertex].push_back(secondVertex);
        adjacencyList[secondVertex].push_back(firstVertex);
    }

    std::vector<int> parentVertex(vertexCount + 1, 0);
    std::vector<int> dfsOrder;
    dfsOrder.reserve(vertexCount);
    buildParentAndOrder(1, adjacencyList, parentVertex, dfsOrder);

    std::vector<int> dpNotMatchedToParent(vertexCount + 1, 0);
    std::vector<int> dpMatchedToParent(vertexCount + 1, 0);
    std::vector<std::int64_t> waysNotMatchedToParent(vertexCount + 1, 1);
    std::vector<std::int64_t> waysMatchedToParent(vertexCount + 1, 1);

    for (int orderIndex = static_cast<int>(dfsOrder.size()) - 1; orderIndex >= 0; orderIndex--) {
        int currentVertex = dfsOrder[orderIndex];

        std::vector<int> childrenVertices;
        childrenVertices.reserve(adjacencyList[currentVertex].size());
        for (int neighborVertex : adjacencyList[currentVertex]) {
            if (parentVertex[neighborVertex] == currentVertex) {
                childrenVertices.push_back(neighborVertex);
            }
        }

        int baseMatchingSize = 0;
        std::int64_t baseWays = 1;
        for (int childVertex : childrenVertices) {
            baseMatchingSize += dpNotMatchedToParent[childVertex];
            baseWays = (baseWays * waysNotMatchedToParent[childVertex]) % kMod;
        }

        dpMatchedToParent[currentVertex] = baseMatchingSize;
        waysMatchedToParent[currentVertex] = baseWays;

        int bestMatchingSize = baseMatchingSize;
        std::int64_t bestWays = baseWays;

        int childrenCount = static_cast<int>(childrenVertices.size());
        if (childrenCount > 0) {
            std::vector<std::int64_t> prefixWays(childrenCount + 1, 1);
            std::vector<std::int64_t> suffixWays(childrenCount + 1, 1);

            for (int childListIndex = 0; childListIndex < childrenCount; childListIndex++) {
                int childVertex = childrenVertices[childListIndex];
                prefixWays[childListIndex + 1] =
                    (prefixWays[childListIndex] * waysNotMatchedToParent[childVertex]) % kMod;
            }
            for (int childListIndex = childrenCount - 1; childListIndex >= 0; childListIndex--) {
                int childVertex = childrenVertices[childListIndex];
                suffixWays[childListIndex] =
                    (suffixWays[childListIndex + 1] * waysNotMatchedToParent[childVertex]) % kMod;
            }

            for (int childListIndex = 0; childListIndex < childrenCount; childListIndex++) {
                int childVertex = childrenVertices[childListIndex];

                std::int64_t sumCharges = charges[currentVertex] + charges[childVertex];
                if (!isPowerOfTwo(sumCharges)) {
                    continue;
                }

                int candidateMatchingSize = baseMatchingSize
                    + 1
                    + dpMatchedToParent[childVertex]
                    - dpNotMatchedToParent[childVertex];

                std::int64_t waysExcludingChild =
                    (prefixWays[childListIndex] * suffixWays[childListIndex + 1]) % kMod;
                std::int64_t candidateWays =
                    (waysExcludingChild * waysMatchedToParent[childVertex]) % kMod;

                if (candidateMatchingSize > bestMatchingSize) {
                    bestMatchingSize = candidateMatchingSize;
                    bestWays = candidateWays;
                } else if (candidateMatchingSize == bestMatchingSize) {
                    bestWays = (bestWays + candidateWays) % kMod;
                }
            }
        }

        dpNotMatchedToParent[currentVertex] = bestMatchingSize;
        waysNotMatchedToParent[currentVertex] = bestWays;
    }

    std::cout << dpNotMatchedToParent[1] << " " << (waysNotMatchedToParent[1] % kMod) << "\n";
    return 0;
}