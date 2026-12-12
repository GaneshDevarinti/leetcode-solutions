class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        mx1 = mx2 = 0
        for x in nums:
            ax = abs(x)
            if ax > mx1:
                mx2 = mx1
                mx1 = ax
            elif ax > mx2:
                mx2 = ax
        return 100000 * mx1 * mx2
