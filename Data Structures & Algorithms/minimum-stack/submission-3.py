class MinStack:

    def __init__(self):
        self.stack = []
        self.mini = float('inf')

    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.mini > val: self.mini = val

    def pop(self) -> None:
        self.stack.pop()
        if self.stack == []: self.mini = float('inf')
        else: self.mini = min(self.stack)

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return int(self.mini)
