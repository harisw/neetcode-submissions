class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sCheck = {}
        for _s in s:
            if _s in sCheck:
                sCheck[_s] +=1
            else:
                sCheck[_s] = 1

        for _t in t:
            if _t in sCheck:
                sCheck[_t] -= 1
                if sCheck[_t] < 0:
                    return False
            else:
                return False
        return len(s) == len(t)