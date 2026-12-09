class Cart:
    def __init__(self):
        self.items = []

    def add(self, item, price):
        self.items.append((item, price))

    def total(self):
        return sum(price for _, price in self.items)

    def discount(self, percent):
        return self.total() * (100 - percent) / 100

    def clear(self):
        self.items = []
