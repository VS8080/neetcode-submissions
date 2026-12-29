class Queue:
    def __init__(self, lst=[]):
        self.queue = lst
        self.items = len(lst)
    def getItems(self): return self.items
    def peek(self): 
        if self.queue != []:
            return self.queue[0]
        else: return -1
    def enqueue(self, val):
        self.items += 1
        self.queue.append(val)
    def dequeue(self):
        self.items -= 1
        return self.queue.pop(0)

class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        # 0 == circular
        # 1 == square
        s = Queue(sandwiches)
        q = Queue(students)
        leftover = 0

        while leftover != q.getItems():
            if s.peek() == q.peek():
                leftover = 0
                q.dequeue()
                s.dequeue()
            else: 
               q.enqueue(q.dequeue())
               leftover += 1
        return leftover

                






