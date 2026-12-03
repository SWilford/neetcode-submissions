class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        neighbors = []
        for i in range(n):
            neighbors.append([])
        for u, v in edges:
            neighbors[u].append(v)
            neighbors[v].append(u)

        visited = set()
        components = 0

        def dfs(node):
            visited.add(node)
            for neighbor in neighbors[node]:
                if neighbor not in visited:
                    dfs(neighbor)

        for node in range(n):
            if not node in visited:
                dfs(node)
                components += 1
        
        return components