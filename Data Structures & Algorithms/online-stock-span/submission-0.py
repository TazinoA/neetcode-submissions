"""
[100, 80, 60, 70, 60, 75, 85]
"""
class StockSpanner:

    def __init__(self):
        self.stocks = []

    def next(self, price: int) -> int:
        if not self.stocks:
            self.stocks.append(price)
            return 1
        span = 0
        self.stocks.append(price)
        for i in range(len(self.stocks)-1, -1, -1):
            if self.stocks[i] <= price:
                span += 1
            else:
                break
        return span


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)