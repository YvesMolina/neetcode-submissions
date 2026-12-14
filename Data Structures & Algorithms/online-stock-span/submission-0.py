class StockSpanner:

    def __init__(self):
        self.stack = []
        

    def next(self, price: int) -> int:
        dist = 1
        while self.stack and price >= self.stack[-1][0]:
            prevDist = self.stack.pop()[1]
            dist += prevDist

        self.stack.append((price, dist))
        return dist
        


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)