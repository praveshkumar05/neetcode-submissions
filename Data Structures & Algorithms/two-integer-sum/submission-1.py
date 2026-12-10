class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:


        dic ={}
        ans = []
        for i in range(len(nums)):
            loopupvalue = target - nums[i]
            idx = dic.get(loopupvalue, -1)
            if idx != -1:
                ans =  [idx, i]
                break
            dic[nums[i]] = i
        return ans

        
        


        