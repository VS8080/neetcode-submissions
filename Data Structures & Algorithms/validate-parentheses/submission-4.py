class Solution:
    def isValid(self, s: str) -> bool:
        # Not the best implementation
        stack = []
        for l in s:
            if l in ['[', '(', '{']:
                stack.append(['[', '(', '{'].index(l))
            elif l in [']', ')', '}']:
                if stack == []: return False
                if stack[-1] != [']', ')', '}'].index(l):
                    return False
                stack.pop()
            else: return False
        return stack == []