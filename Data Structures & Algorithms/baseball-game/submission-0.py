class Solution:
    def calPoints(self, operations: List[str]) -> int:
        # Try with new list
        lst = []
        size = -1
        for i in range(len(operations)):
            item = operations[i]
            if item == "C":
                lst.pop()
                size -= 1
                continue
            elif item == "+":
                item = lst[size] + lst[size - 1]
            elif item == "D":
                item = lst[size] * 2
            lst.append(int(item))
            size += 1
        return sum(lst)