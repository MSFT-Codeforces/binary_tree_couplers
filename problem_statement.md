**Binary Tree Couplers**

Time Limit: **1 seconds**

Memory Limit: **32 MB**

You are given a tree with $n$ vertices and $n-1$ edges. Vertex $i$ has a positive integer value $c_i$.

You want to choose a set of edges such that no two chosen edges share a vertex (i.e., the chosen edges form a matching). An edge $(u,v)$ can be chosen only if $c_u + c_v$ is a power of two (i.e., $1,2,4,8,\dots$).

Find:

- $M$: the maximum number of edges that can be chosen.
- $W$: the number of different edge sets that achieve this maximum, modulo $10^9+7$.

Two sets are considered different if they contain different edges.

**Input Format:-**

- The first line contains an integer $n$.
- The second line contains $n$ integers $c_1,c_2,\dots,c_n$.
- The next $n-1$ lines each contain two integers $u$ and $v$, denoting an undirected edge between $u$ and $v$.

**Output Format:-**

Print two integers $M$ and $W$ where:

- $M$ is the maximum number of valid chosen edges.
- $W$ is the number of maximum solutions modulo $10^9+7$.

**Constraints:-**

- $1 \le n \le 2 \cdot 10^5$
- $1 \le c_i \le 10^9$
- The given graph is a tree.
- $W$ should be printed modulo $10^9+7$.
**Examples:-**
 - **Input:**
```
2
1000000000 73741823
1 2
```

 - **Output:**
```
0 1
```

 - **Input:**
```
5
1 1 1 1 1
1 2
1 3
2 4
3 5
```

 - **Output:**
```
2 3
```

**Note:-**
In the first example, the only edge is $(1,2)$ and its endpoint values sum to
$$c_1+c_2=1000000000+73741823=1073741823=2^{30}-1,$$
which is not a power of two. Hence no edge can be chosen, so $M=0$. The only maximum matching is the empty set, so $W=1$.

In the first example, every vertex has value $1$, so for every edge $(u,v)$ we have $c_u+c_v=1+1=2$, which is a power of two; thus all edges are eligible. The maximum matching size is $M=2$, and there are exactly $W=3$ ways to achieve it, for example:
- Choose the two leaf edges $(2,4)$ and $(3,5)$.
- Or choose $(1,2)$ together with $(3,5)$.
- Or choose $(1,3)$ together with $(2,4)$.
No matching of size $3$ is possible because picking any edge blocks both of its endpoints.