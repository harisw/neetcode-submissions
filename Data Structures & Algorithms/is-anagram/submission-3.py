class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        sCheck = {}
        for _s in s:
            if _s not in t:
                return False
            if _s in sCheck:
                sCheck[_s] +=1
            else:
                sCheck[_s] = 1

        for _t in t:
            if _t in sCheck:
                sCheck[_t] -= 1
                if sCheck[_t] < 0:
                    return False
        return True