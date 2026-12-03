class Solution:
    def partition(self, s: str) -> List[List[str]]:
        partitions = []
        partition = []

        def isPalindrome(s, l, r):
            while l < r:
                if s[l] != s[r]:
                    return False
                l += 1
                r -= 1
            return True

        def backtrack(i):
            if i >= len(s):
                partitions.append(partition.copy())
                return
            for j in range(i, len(s)):
                if isPalindrome(s, i, j):
                    partition.append(s[i : j + 1])
                    backtrack(j + 1)
                    partition.pop()
        
        backtrack(0)
        return partitions
