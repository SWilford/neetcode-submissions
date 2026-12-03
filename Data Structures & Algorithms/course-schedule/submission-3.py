class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        prereqMap = {}
        for i in range(numCourses):
            prereqMap[i] = []
        for course, prereq in prerequisites:
            prereqMap[course].append(prereq)
            
        pathway = set()

        def dfs(course):
            if course in pathway:
                return False
            if prereqMap[course] == []:
                return True
            
            pathway.add(course)
            for prereq in prereqMap[course]:
                if not dfs(prereq):
                    return False
            pathway.remove(course)
            prereqMap[course] = []
            return True

        for course in range(numCourses):
            if not(dfs(course)):
                return False

        return True
