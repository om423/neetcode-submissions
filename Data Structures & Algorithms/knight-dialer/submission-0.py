class Solution:
    def knightDialer(self, n: int) -> int:
        if n == 1:
            return 10

        mod = 1000000007
        jumps = [
            [4, 6], [6, 8], [7, 9], [4, 8], [0, 3, 9],
            [], [0, 1, 7], [2, 6], [1, 3], [2, 4]
        ]

        dp = [1] * 10

        for i in range(n-1):
            nextdp = [0] * 10
            for n in range(10):
                for j in jumps[n]:
                    nextdp[j] = nextdp[j] + dp[n]
            dp = nextdp
        return sum(dp) % mod
