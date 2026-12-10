class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        temp = []
        for i, num in enumerate(nums):
            temp.append([num, i])
        
        temp.sort()

        i, j = 0, len(nums) - 1
        currSum = 0
        while i < j:
            curr = temp[i][0] + temp[j][0]
            if curr == target:
                ans = [temp[i][1], temp[j][1]]
                ans.sort()
                return ans

            elif curr > target:
                 j -= 1
            else:
                i += 1
        return []
        
        


        