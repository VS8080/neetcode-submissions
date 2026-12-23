class Solution:
    def calPoints(self, operations: List[str]) -> int:
        # Try with new list
        lst = []
        for i in range(len(operations)):
            item = operations[i]
            if item == "C":
                lst.pop()
                continue
            elif item == "+":
                item = lst[len(lst)-1] + lst[len(lst)-2]
            elif item == "D":
                item = lst[len(lst)-1] * 2
            lst.append(int(item))
        return sum(lst)