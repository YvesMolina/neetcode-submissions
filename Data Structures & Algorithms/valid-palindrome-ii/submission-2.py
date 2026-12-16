class Solution:
    def validPalindrome(self, s: str) -> bool:
        return self.isPalindrome(s)


    def isPalindrome(self, s: str, strict=False):
        l = 0
        r = len(s) - 1

        while l<r:
            if s[l] == s[r]:
                l += 1
                r -= 1
            elif not strict:
                left = self.isPalindrome(s[l+1:r + 1], True)
                right = self.isPalindrome(s[l:r], True)
                return left or right
            else:
                return False
        return True


