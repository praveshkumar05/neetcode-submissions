class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:


        nums.sort()

        i, j = 0, len(nums) - 1
        currSum = 0
        while i < j:
            if nums[i] + nums[j] == target:
                return [i, j]
            elif nums[i] + nums[j] > target:
                 j -= 1
            else:
                i += 1
        
        


        