class Solution:
    def reverse(self, x: int) -> int:
        maxi = (2**31) - 1
        mini = 2**31

        n = x
        x = abs(x)
        ans = 0

        limit = mini if n < 0 else maxi

        while x:
            m = x % 10

          
            if ans > (limit - m) // 10:
                return 0

            ans = ans * 10 + m
            x //= 10

        return -ans if n < 0 else ans