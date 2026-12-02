class Solution:
    def knightDialer(self, n: int) -> int:
        if n == 1:
            return 10
        mod = 1000000007

        jumps = [[4, 6], [6, 8], [7, 9], [4, 8], [3, 9, 0], [], [1, 0, 7], [2, 6], [1, 3], [2, 4]]

        dp = [[0] * (n) for i in range(10)]

        for j in range(10):
            dp[j][0] = 1
        for k in range(1, n):
            for d in range(10):
                dp[d][k] = sum(dp[i][k-1] for i in jumps[d]) % mod
        return sum(dp[d][n-1] for d in range(10)) % mod