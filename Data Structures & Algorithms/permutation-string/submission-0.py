class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1Letters = {}
        s2Letters = {}

        for i in range(len(s1)):
            s1Letters[s1[i]] = s1Letters.get(s1[i], 0) + 1
            s2Letters[s2[i]] = s2Letters.get(s2[i], 0) + 1

        if s1Letters == s2Letters:
            return True

        left = 0
        for right in range(len(s1), len(s2)):
            s2Letters[s2[right]] = s2Letters.get(s2[right], 0) + 1

            leftChar = s2[left]
            s2Letters[leftChar] -= 1
            if s2Letters[leftChar] == 0:
                del s2Letters[leftChar]
            left += 1

            if s1Letters == s2Letters:
                return True

        return False

        