class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:

        max_sum = -1e18
        curr_sum = 0
        n = len(nums)
        sl = 0
        for i in range(2 * n):
            i = i % n
            curr_sum += nums[i]
            sl += 1
            if sl == len(nums):
                break
            max_sum = max(max_sum, curr_sum)
            if curr_sum < 0:
                curr_sum = 0
                sl = 0
        return max_sum

        