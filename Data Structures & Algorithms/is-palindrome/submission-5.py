class Solution:
    def isPalindrome(self, s: str) -> bool:
        n = len(s)
        left = 0
        right= n-1
        while(left < right):
            try:
                c = s[left]
                while(not c.isalnum()):
                    left += 1
                    c = s[left]

                sec_c = s[right]
                while(not sec_c.isalnum()):
                    right -= 1
                    sec_c = s[right]

                if c.casefold() != sec_c.casefold():
                    return False
                left += 1
                right -= 1
            except IndexError:
                return True
        return True