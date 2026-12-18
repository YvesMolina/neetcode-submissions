class Solution:
    def mySqrt(self, x: int) -> int:
        
        l = 0
        r = x
        while l<=r:
            m = l + (r-l) // 2
            sqr = m*m
            if sqr == x:
                return m
            elif sqr < x:
                l = m + 1
            else:
                r = m - 1
        return math.floor(r)