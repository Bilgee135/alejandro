class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        ans = len(nums)+1
        total, L = 0, 0

        for R in range(len(nums)):
            total += nums[R]
            while total >= target:
                ans = min(ans, R - L + 1)
                total -= nums[L]
                L += 1

        if ans == len(nums) + 1:
            return 0
        else:
            return ans