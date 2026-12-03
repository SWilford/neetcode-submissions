class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = {}

        def f(a):
            if a == 0:
                return 0
            if a in memo:
                return memo[a]

            best = float('inf')
            for coin in coins:
                if a - coin >= 0:
                    best = min(best , f(a - coin) + 1)
            
            memo[a] = best
            return memo[a]

        numCoins = f(amount)
        if numCoins != float('inf'):
            return numCoins
        return -1


