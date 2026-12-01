# ===== Question =====
# 給定四個正整數 n、a、b、c，只要一個正整數能被 a、b、c 其中至少一個整除，就算是醜數。
# 把所有醜數從小到大排列，每個數只算一次，回傳第 n 個。
# 例如 a=2、b=3、c=5 時，前五個醜數是 2、3、4、5、6，所以 n=5 時回傳 6。

# ===== Thoughts =====
# 這題就是個數學題
# 令 freq(x) 表示 1 到 x 之間的醜數個數，目標是找出最小的 x，使 freq(x) >= n。
# 用排容原理計算 freq(x)：先加總 a、b、c 各自的倍數個數，再扣掉三組兩兩公倍數的個數，最後加回三者共同倍數的個數。
# 令 abc = lcm(a, b, c)，每 abc 個整數就重複一次整除規律，因此醜數的平均密度是 freq(abc) / abc。
# 排容公式中的三個減項向下取整後，每項都少扣不到 1，而加項取整只會讓結果變小或不變，所以 freq(x) < x * freq(abc) / abc + 3。
# 要讓 freq(x) >= n，必須有 x > (n - 3) * abc / freq(abc)，因此下界取 low = max((n - 3) * abc // freq(abc), 0) + 1。
# 第 n 個醜數最多是 n * min(a, b, c)，題目也保證答案不超過 2 * 10**9，所以取兩者較小值再加 1，得到 range 不包含的右端點 high。
# 二分搜尋時，若 freq(mid) < n 就往右找，否則保留 mid 並繼續往左找
# bisect_left(range(low, high), n, key=freq) + low 就會回傳第一個達標的 x，也就是第 n 個醜數。

# Method - Binary Search + Principle of Inclusion and Exclusion
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab, bc, ac = lcm(a, b), lcm(b, c), lcm(a, c)
        abc = lcm(ab, c)

        def freq(val):
            return (
                val // a + val // b + val // c
                - val // ab - val // bc - val // ac
                + val // abc
            )
        
        low = max((n - 3) * abc // freq(abc), 0) + 1
        high = min(n * min(a, b, c), 2 * 10 ** 9) + 1
        
        return bisect_left(range(low, high), n, key = freq) + low
