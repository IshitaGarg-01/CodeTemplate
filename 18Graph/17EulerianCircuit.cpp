
/*
============================================================
                 EULERIAN PATH & CIRCUIT
============================================================

1. BASIC CONCEPT
------------------------------------------------------------

Think of a graph as cities connected by roads.

Eulerian Path:
- A traversal that uses EVERY EDGE exactly once.
- We can start and end at different vertices.
- Vertices can be visited multiple times.

Eulerian Circuit:
- A traversal that uses EVERY EDGE exactly once.
- We must return to the starting vertex.

IMPORTANT:
Eulerian -> Every EDGE exactly once.
Hamiltonian -> Every VERTEX exactly once.


2. EULERIAN PATH VS CIRCUIT
------------------------------------------------------------

Example: A -> B -> C -> D

This is an Eulerian Path:
- Every edge is used exactly once.
- Start = A, End = D.

Example: A -> B -> C -> A

This is an Eulerian Circuit:
- Every edge is used exactly once.
- Start = End = A.


3. CONDITIONS FOR UNDIRECTED GRAPH
------------------------------------------------------------

Degree = Number of edges connected to a vertex.

Eulerian Circuit:
- Every vertex must have EVEN degree.
- All vertices having edges must belong to one
  connected component.

Eulerian Path:
- Exactly TWO vertices have ODD degree.
- All other vertices have EVEN degree.
- All vertices having edges must belong to one
  connected component.

Neither:
- More than two odd-degree vertices.

Special case:
- Zero odd-degree vertices -> Eulerian Circuit.
- Two odd-degree vertices -> Eulerian Path only.


4. CONDITIONS FOR DIRECTED GRAPH
------------------------------------------------------------

Indegree  = Number of incoming edges.
Outdegree = Number of outgoing edges.

Eulerian Circuit:
- Indegree == Outdegree for every vertex.
- All vertices having edges must be connected
  when directions are ignored.

Eulerian Path:
- Exactly ONE vertex has:
      outdegree - indegree = +1
  This is the START vertex.

- Exactly ONE vertex has:
      outdegree - indegree = -1
  This is the END vertex.

- Every other vertex has:
      outdegree - indegree = 0

- All vertices having edges must be connected
  when directions are ignored.

Why these conditions?

Consider:

1 -> 2 -> 3 -> 4

Vertex 1:
    Outdegree = 1, Indegree = 0
    Difference = +1 (START)

Vertex 2:
    Outdegree = 1, Indegree = 1
    Difference = 0

Vertex 3:
    Outdegree = 1, Indegree = 1
    Difference = 0

Vertex 4:
    Outdegree = 0, Indegree = 1
    Difference = -1 (END)

The starting vertex needs one extra outgoing edge.
The ending vertex needs one extra incoming edge.
Every intermediate vertex must have equal incoming
and outgoing edges.


5. HIERHOLZER'S ALGORITHM
------------------------------------------------------------

Purpose:
- Finds an Eulerian Path or Eulerian Circuit.
- Works in O(V + E).

CORE IDEA:

1. Start from the correct starting vertex.
2. Keep following unused outgoing edges.
3. Remove an edge as soon as we use it.
4. When a vertex has no more unused outgoing edges,
   add it to the answer.
5. Reverse the answer at the end.

WHY DO WE REMOVE EDGES?

We need to use every edge exactly once.

Removing an edge ensures we never use it again.

WHY NOT USE visited[]?

Because vertices can be visited multiple times.
We need to track USED EDGES, not visited vertices.

WHY REVERSE THE ANSWER?

We push a vertex only after all its outgoing edges
have been exhausted.

This gives us the reverse finishing order.
Reversing it produces the actual Eulerian traversal.

For cycles, Hierholzer's algorithm effectively stitches
completed cycles into the final traversal.


============================================================
6. DIRECTED GRAPH - HIERHOLZER TEMPLATE
============================================================

Use this for directed Eulerian Path / Circuit.

*/

#include <bits/stdc++.h>
using namespace std;

class EulerianDirected {
public:

    unordered_map<int, vector<int>> adj;
    unordered_map<int, int> indegree, outdegree;
    vector<int> path;

    // Hierholzer's DFS
    void dfs(int node)
    {
        while(!adj[node].empty())
        {
            int next = adj[node].back();

            // Consume this edge
            adj[node].pop_back();

            dfs(next);
        }

        // Add node after all outgoing edges are used
        path.push_back(node);
    }

    vector<int> findEulerianPath(vector<vector<int>>& edges)
    {
        adj.clear();
        indegree.clear();
        outdegree.clear();
        path.clear();

        if(edges.empty())
            return {};

        // STEP 1: Build graph and calculate degrees
        for(auto &e : edges)
        {
            int u = e[0];
            int v = e[1];

            adj[u].push_back(v);

            outdegree[u]++;
            indegree[v]++;
        }

        // STEP 2: Find starting vertex
        // For Eulerian Path: outdegree - indegree = +1
        // For Eulerian Circuit: any vertex with an edge

        int start = edges[0][0];

        for(auto &e : edges)
        {
            int node = e[0];

            if(outdegree[node] - indegree[node] == 1)
            {
                start = node;
                break;
            }
        }

        // STEP 3: Apply Hierholzer
        dfs(start);

        // STEP 4: Reverse the path
        reverse(path.begin(), path.end());

        // STEP 5: Check whether all edges were used
        if(path.size() != edges.size() + 1)
            return {};

        // STEP 6: Validate degree conditions
        int plus = 0;
        int minus = 0;

        for(auto &it : outdegree)
        {
            int node = it.first;

            int diff = outdegree[node] - indegree[node];

            if(diff == 1)
                plus++;

            else if(diff == -1)
                minus++;

            else if(diff != 0)
                return {};
        }

        // Either Eulerian Path or Eulerian Circuit
        if(!((plus == 1 && minus == 1) ||
             (plus == 0 && minus == 0)))
        {
            return {};
        }

        return path;
    }
};


/*
============================================================
7. UNDIRECTED GRAPH - HIERHOLZER TEMPLATE
============================================================

Important difference:

In an undirected graph, every edge appears twice
in the adjacency list:
    u -> v
    v -> u

We assign a unique ID to every edge.

used[id] ensures that the same undirected edge
is not traversed twice.

*/

class EulerianUndirected {
public:

    // {neighbour, edge ID}
    vector<vector<pair<int,int>>> adj;

    vector<bool> used;
    vector<int> path;

    void dfs(int node)
    {
        while(!adj[node].empty())
        {
            auto [next, id] = adj[node].back();

            adj[node].pop_back();

            // Skip if this edge was already used
            if(used[id])
                continue;

            used[id] = true;

            dfs(next);
        }

        path.push_back(node);
    }

    vector<int> findEulerianPath(
        int n, vector<vector<int>>& edges)
    {
        adj.assign(n, {});
        used.assign(edges.size(), false);
        path.clear();

        if(edges.empty())
            return {};

        vector<int> degree(n, 0);

        // STEP 1: Build graph
        for(int i = 0; i < edges.size(); i++)
        {
            int u = edges[i][0];
            int v = edges[i][1];

            adj[u].push_back({v, i});
            adj[v].push_back({u, i});

            degree[u]++;
            degree[v]++;
        }

        // STEP 2: Find starting vertex
        // Eulerian Path: start at an odd-degree vertex.
        // Eulerian Circuit: start at any non-isolated vertex.

        int start = -1;
        int oddCount = 0;

        for(int i = 0; i < n; i++)
        {
            if(degree[i] > 0 && start == -1)
                start = i;

            if(degree[i] % 2 == 1)
            {
                oddCount++;
                start = i;
            }
        }

        if(oddCount != 0 && oddCount != 2)
            return {};

        // STEP 3: Apply Hierholzer
        dfs(start);

        // STEP 4: Reverse answer
        reverse(path.begin(), path.end());

        // STEP 5: Check all edges were used
        if(path.size() != edges.size() + 1)
            return {};

        return path;
    }
};


/*
============================================================
8. DRY RUN - DIRECTED GRAPH
============================================================

Input:

edges = {
    {1,2},
    {2,1},
    {1,3}
};

Graph:

1 -> 2
2 -> 1
1 -> 3

Degrees:

Vertex 1:
    Outdegree = 2
    Indegree = 1
    Difference = +1

Vertex 2:
    Outdegree = 1
    Indegree = 1
    Difference = 0

Vertex 3:
    Outdegree = 0
    Indegree = 1
    Difference = -1

Start = 1
End   = 3

One valid traversal:

1 -> 2 -> 1 -> 3

Every edge is used exactly once.


9. COMPLEXITY
------------------------------------------------------------

V = Number of vertices
E = Number of edges

Building adjacency list: O(V + E)
Calculating degrees:     O(E)
Hierholzer traversal:    O(E)
Reversing path:          O(E)

Total Time Complexity:   O(V + E)
Space Complexity:        O(V + E)


10. QUICK REVISION
------------------------------------------------------------

Eulerian Path:
- Every edge exactly once.
- Start and end can be different.

Eulerian Circuit:
- Every edge exactly once.
- Start and end are the same.

Directed Graph:
- Path: one +1, one -1, rest 0.
- Circuit: all differences are 0.

Undirected Graph:
- Path: exactly 2 odd-degree vertices.
- Circuit: 0 odd-degree vertices.

Hierholzer:
- Consume edges.
- No vertex visited[].
- Push node after exhausting outgoing edges.
- Reverse final path.

============================================================
*/
