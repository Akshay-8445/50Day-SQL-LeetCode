class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        total = 0
        n = len(nums)
        for i in range(n):
            maximum = nums[i]
            minimum = nums[i]
            for j in range(i,n):
                maximum = max(maximum, nums[j])
                minimum = min(minimum, nums[j])
                total += maximum - minimum
        return total