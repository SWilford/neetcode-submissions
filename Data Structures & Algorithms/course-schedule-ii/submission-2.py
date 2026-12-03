class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        
        dependentCount = [0] * numCourses
        prereqMap = []
        for i in range(numCourses):
            prereqMap.append([])
        for course, prereq in prerequisites:
            dependentCount[prereq] += 1
            prereqMap[course].append(prereq)
        
        q = collections.deque()
        for course in range(numCourses):
            if dependentCount[course] == 0:
                q.append(course)

        coursesTaken = 0
        schedule = []
        while q:
            course = q.popleft()
            schedule.append(course)
            coursesTaken += 1
            for prereq in prereqMap[course]:
                dependentCount[prereq] -= 1
                if dependentCount[prereq] == 0:
                    q.append(prereq)

        if coursesTaken != numCourses:
            return []
        return schedule[::-1]

        