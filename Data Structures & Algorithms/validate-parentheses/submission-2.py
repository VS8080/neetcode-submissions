class Solution:
    def isValid(self, s: str) -> bool:
        # Not the best implementation
        start = ['[', '(', '{']
        end = [']', ')', '}']

        stack = []
        for l in s:
            if l in start:
                stack.append(start.index(l))
            elif l in end:
                if stack == []: return False
                if stack[-1] != end.index(l):
                    return False
                stack.pop()
            else: return False
        return stack == []