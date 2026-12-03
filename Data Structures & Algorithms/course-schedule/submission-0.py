class Solution:
    
    def builder(self, n, requirements):
        graph = [[] for _ in range(n)]
        for child, parent in requirements:
            graph[parent].append(child)
        return graph

    
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:

        graph = self.builder(numCourses, prerequisites)
        visited = [False] * numCourses
        indegree = [0] * numCourses
        queue = deque()

        for element in graph:
            for node in element:
                indegree[node] += 1

        for i in range(numCourses):
            if indegree[i] == 0:
                queue.append(i)

        
        visited = 0

        while queue:

            node = queue.popleft()
            visited += 1

            for n in graph[node]:
                indegree[n] -= 1
                if indegree[n] == 0:
                    queue.append(n)
        
        return visited == numCourses
    