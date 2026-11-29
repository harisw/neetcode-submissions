class Solution:
    def getKey(self, s: str) -> tuple:
        count = [0] * 26
        for c in s:
            count[ord(c) - ord('a')] += 1
        return tuple(count)

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sub_lists = {}
        for s in strs:
            key = self.getKey(s)
            if key in sub_lists:
                sub_lists[key].append(s)
            else:
                sub_lists[key] = [s]
        return list(sub_lists.values())
