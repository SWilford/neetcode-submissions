class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        lastSeenAt = {}
        left = 0
        longest = 0

        for right in range(len(s)):
            if s[right] in lastSeenAt:
                left = max(left, lastSeenAt[s[right]] + 1)
            lastSeenAt[s[right]] = right
            longest = max(longest, right - left + 1)

        return longest