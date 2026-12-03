class Solution:

    def b(self, n, r):
        g = [[] for _ in range(n)]
        i = [0] * n
        for x, y in r:
            g[y].append(x)
            i[x] += 1
        return g, i

    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:

        n = numCourses
        res = []
        visited = 0
        graph, indegree = self.b(n, prerequisites)
        queue = deque()

        for i in range(n):
            if not indegree[i]:
                queue.append(i)

        while queue:

            node = queue.popleft()
            visited+=1
            res.append(node)

            for child in graph[node]:
                indegree[child]-=1
                if not indegree[child]:
                    queue.append(child)

        return res if visited == n else []

