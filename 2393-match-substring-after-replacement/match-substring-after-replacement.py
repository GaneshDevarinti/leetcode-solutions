class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n, m = len(s), len(sub)
        if m > n:
            return False

        allowed = [[False] * 128 for _ in range(128)]
        for old, new in mappings:
            allowed[ord(old)][ord(new)] = True

        for i in range(n - m + 1):
            ok = True
            for j in range(m):
                a = sub[j]
                b = s[i + j]
                if a != b and not allowed[ord(a)][ord(b)]:
                    ok = False
                    break
            if ok:
                return True

        return False
