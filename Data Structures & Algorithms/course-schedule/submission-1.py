from collections import deque

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        unlocks = [[] for _ in range(numCourses)]
        needs = [0] * numCourses

        for a, b in prerequisites:
            unlocks[b].append(a)
            needs[a] += 1

        ready = deque([])
        for i in range(numCourses):
            if needs[i] == 0:
                ready.append(i)

        taken = 0
        while ready:
            takenCourse = ready.popleft()
            taken += 1
            for unlocked in unlocks[takenCourse]:
                needs[unlocked] -= 1
                if needs[unlocked] == 0:
                    ready.append(unlocked)
        return taken == numCourses