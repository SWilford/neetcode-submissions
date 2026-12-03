class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        charCounts = {}
        maxWindowLen = 0
        left = 0

        for right in range(len(s)):
            rightChar = s[right]
            charCounts[rightChar] = charCounts.get(rightChar, 0) + 1
            
            dominantCharCount = max(charCounts.values())
            windowLen = right - left + 1

            if windowLen - dominantCharCount > k:
                leftChar = s[left]
                charCounts[leftChar] -= 1
                left += 1

            maxWindowLen = max(maxWindowLen, right - left + 1)

        return maxWindowLen
