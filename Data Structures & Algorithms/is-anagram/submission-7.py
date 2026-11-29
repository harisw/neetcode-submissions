class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        counts = [0] * 26
        for sChar, tChar in zip(s, t):
            counts[self.getCharIndex(sChar)] += 1
            counts[self.getCharIndex(tChar)] -= 1

        return all(count == 0 for count in counts)

    def getCharIndex(self, c: str) -> int:
        return ord(c) - ord('a')