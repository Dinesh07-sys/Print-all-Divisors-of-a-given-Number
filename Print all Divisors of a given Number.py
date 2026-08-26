import math
class Solution:
    def getDivisors(self, N):
        res = []
        for i in range(1, int(math.isqrt(N)) + 1):
            if N % i == 0:
                res.append(i)
                if i != N // i:
                    res.append(N // i)
        return res
sol = Solution()
N = 40
result = sol.getDivisors(N)
print("Divisors of", N, ":", *result)
