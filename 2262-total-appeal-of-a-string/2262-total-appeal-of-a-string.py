class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        last = {}
        total = 0
        for i, ch in enumerate(s):
            left = i-last.get(ch, -1)
            total += left*(n-i)
            last[ch] = i
        return total