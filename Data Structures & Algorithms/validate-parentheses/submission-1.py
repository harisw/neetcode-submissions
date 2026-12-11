class Solution:
    def isValid(self, s: str) -> bool:
        opener = { '(', '{', '['}
        closer = { ')', '}', ']'}
        pair = { ')': '(', '}': '{', ']': '['}
        chars = []
        for c in s:
            if c in opener:
                chars.append(c)
            elif c in closer:
                if not chars:
                    return False

                last_c = chars.pop()
                if last_c != pair[c]:
                    return False
        return len(chars) == 0
            