from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        counts = sorted(Counter(s).values())
        extra = len(counts) - k
        return sum(counts[:extra]) if extra > 0 else 0
