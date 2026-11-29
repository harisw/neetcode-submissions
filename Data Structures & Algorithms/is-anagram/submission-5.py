class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        counts = [0] * 26
        for sChar, tChar in zip(s, t):
            counts[ord(sChar) - ord('a')] += 1
            counts[ord(tChar) - ord('a')] -= 1

        return all(count == 0 for count in counts)