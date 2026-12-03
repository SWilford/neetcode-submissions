class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        stack = []
        parens = []

        def backtrack(o, c):
            if o == n and c == n:
                parens.append("".join(stack))
                return

            if o < n:
                stack.append("(")
                backtrack(o + 1, c)
                stack.pop()
            if c < o:
                stack.append(")")
                backtrack(o, c + 1)
                stack.pop()
            
        backtrack(0, 0)
        return parens