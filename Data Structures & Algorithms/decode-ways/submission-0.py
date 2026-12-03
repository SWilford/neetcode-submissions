class Solution:
    def numDecodings(self, s: str) -> int:
        memo = {}
        memo[len(s)] = 1

        def f(i):
            if i in memo:
                return memo[i]
            if s[i] == "0":
                return 0
            ways = f(i + 1)
            if i + 1 < len(s) and (s[i] == "1" or (s[i] == "2" and int(s[i + 1]) < 7)):
                ways += f(i + 2)
            memo[i] = ways
            return memo[i]

        return f(0)