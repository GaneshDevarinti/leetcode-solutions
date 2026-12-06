from collections import defaultdict


class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        in_deg = defaultdict(int)
        out_deg = defaultdict(int)

        for start, end in pairs:
            graph[start].append(end)
            out_deg[start] += 1
            in_deg[end] += 1

        start_node = pairs[0][0]
        for node in out_deg:
            if out_deg[node] - in_deg[node] == 1:
                start_node = node
                break

        route = []

        def dfs(u: int) -> None:
            while graph[u]:
                v = graph[u].pop()
                dfs(v)
                route.append([u, v])

        dfs(start_node)
        route.reverse()
        return route
