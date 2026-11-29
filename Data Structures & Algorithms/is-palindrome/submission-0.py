import string

class Solution:
    def isPalindrome(self, s: str) -> bool:
        alphanumeric = set(string.ascii_letters + string.digits)
        del_map = {i: None for i in range(128) if chr(i) not in alphanumeric}
        s = s.translate(del_map)
        i = 0
        n = len(s)
        print(s)
        while(i < n/2):
            if s[i].casefold() != s[-(i+1)].casefold():
                return False
            i += 1
            
        return True