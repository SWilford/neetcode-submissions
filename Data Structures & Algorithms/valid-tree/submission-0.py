class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) > (n - 1):
            return False
        
        visited = set()

        adjacency = []
        for i in range(n):
            adjacency.append([])
        for u, v in edges:
            adjacency[u].append(v)
            adjacency[v].append(u)
        
        def dfs(node, parent):
            if node in visited:
                return False
            
            visited.add(node)
            for nodei in adjacency[node]:
                if nodei == parent:
                    continue
                if not dfs(nodei, node):
                    return False
            return True

        return dfs(0, -1) and len(visited) == n