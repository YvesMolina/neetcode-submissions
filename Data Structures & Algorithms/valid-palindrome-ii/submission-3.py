class Solution:
    def validPalindrome(self, s: str) -> bool:
        return self.isPalindrome(s, 0, len(s) - 1)

    def isPalindrome(self, s: str, l: int, r: int, strict=False):
        while l < r:
            if s[l] == s[r]:
                l += 1
                r -= 1
            elif not strict:
                return self.isPalindrome(s, l + 1, r, True) or self.isPalindrome(s, l, r - 1, True)
            else:
                return False
        return True
