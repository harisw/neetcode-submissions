class Solution:
    def getSorted(self, s: str) -> str:
        return "".join(sorted(s))

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sub_lists = {}
        for s in strs:
            sorted_s = self.getSorted(s)
            if sorted_s in sub_lists:
                sub_lists[sorted_s].append(s)
            else:
                sub_lists[sorted_s] = [s]
        return list(sub_lists.values())
