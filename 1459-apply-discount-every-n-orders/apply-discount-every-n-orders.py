class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.prices = dict(zip(products, prices))
        self.customers = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customers += 1
        total = sum(self.prices[p] * a for p, a in zip(product, amount))
        if self.customers % self.n == 0:
            total *= (100 - self.discount) / 100.0
        return float(total)
