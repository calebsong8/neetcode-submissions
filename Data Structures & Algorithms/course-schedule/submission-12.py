class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        map = {i: [] for i in range(numCourses)}
        for i in range(len(prerequisites)):
            course, prereq = prerequisites[i]
            map[course].append(prereq)
        visited = set()
        
        def dfs(course):
            if course in visited:
                return False
            if map[course] == []:
                return True
            visited.add(course)
            for nbr in map[course]:
                if not dfs(nbr):
                    return False
            visited.remove(course)
            map[course] = []
            return True
        
        for i in range(numCourses):
            if not dfs(i):
                return False
        
        return True