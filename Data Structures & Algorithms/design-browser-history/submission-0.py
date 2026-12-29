class History:
    def __init__(self, web: str, next=None, prev=None):
        self.page = web
        self.next = next
        self.prev = prev

class BrowserHistory:

    def __init__(self, homepage: str):
        self.curr = History(homepage)

    def visit(self, url: str) -> None:
        if self.curr.next is not None:
            self.curr.next.prev = None
        self.curr.next = History(url, None, self.curr)
        self.curr = self.curr.next

    def back(self, steps: int) -> str:
        curr = self.curr
        i = steps
        while curr.prev is not None and i != 0:
            curr = curr.prev
            i -= 1
        self.curr = curr
        return self.curr.page

    def forward(self, steps: int) -> str:
        curr = self.curr
        i = 0
        while curr.next is not None and i != steps:
            curr = curr.next
            i += 1
        self.curr = curr
        return self.curr.page


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)