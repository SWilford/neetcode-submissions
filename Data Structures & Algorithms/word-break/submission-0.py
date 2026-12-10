class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dictionary = set(wordDict)
        maxWordLength = 0

        for word in dictionary:
            maxWordLength = max(maxWordLength, len(word))

        canSegmentFrom = {}

        def canSegment(start):
            if start in canSegmentFrom:
                return canSegmentFrom[start]
            
            if start == len(s):
                return True

            for end in range(start, min(len(s), start + maxWordLength)):
                prefix = s[start : end + 1]
                if prefix in dictionary:
                    if canSegment(end + 1):
                        canSegmentFrom[start] = True
                        return True
            canSegmentFrom[start] = False
            return False

        return canSegment(0)
            

