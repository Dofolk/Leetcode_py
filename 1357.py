# ===== Question =====
# 設計一個收銀機類別 Cashier，初始化時給定每種商品的編號、單價，以及折扣參數 n 和 discount。
# 每次呼叫 getBill 代表一位顧客結帳，將每種商品的單價乘以購買數量後加總，得到這筆訂單的原價。
# 第 n、2n、3n... 位顧客回傳整筆原價乘以 (100 - discount) / 100 的金額，其餘顧客回傳原價。

# ===== Thoughts =====
# 這題直接把價格給建立起來就可以直接使用
# 每次結帳的時候直接從頭算一遍，並確認目前顧客是第幾位
# 符合折扣就打折並重製計算來客數量，沒有的話就持續累積數個數量

# Method - Directly Build Up
class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self. n = n
        self.discount = discount
        self.count = 0
        self.price = {}

        for i in range(len(products)):
            self.price[products[i]] = prices[i]

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.count += 1
        total = 0

        for i in range(len(product)):
            total += self.price[product[i]] * amount[i]

        if self.count % self.n == 0:
            total = total * (100-self.discount) / 100


        return total

# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
