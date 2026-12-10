class Solution:
    def isValid(self, s: str) -> bool:

        dic = {"]" : "[", ")" : "(", "}" : "{"}
        stack = []
        for c in s:
            if c in dic.values():
                stack.append(c)
            elif stack and c in dic:
                cur = stack.pop()
                if dic[c] != cur:
                    return False
            else:
                return False
        if stack:
            return False
        return True


