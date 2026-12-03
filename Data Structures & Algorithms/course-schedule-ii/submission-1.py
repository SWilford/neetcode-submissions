class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        
        prereqMap = {}
        for i in range(numCourses):
            prereqMap[i] = []
        for course, prereq in prerequisites:   
            prereqMap[course].append(prereq)

        order = []

        pathway = set()
        finished = set()

        def dfs(course):
            if course in pathway:
                return False
            if course in finished:
                return True
            
            pathway.add(course)
            for prereq in prereqMap[course]:
                if not dfs(prereq):
                    return False

            pathway.remove(course)
            finished.add(course)
            order.append(course)
            return True

        for course in range(numCourses):
            if not dfs(course):
                return []

        return order    