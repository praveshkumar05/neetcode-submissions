class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:

        dic = defaultdict(int)

        for i in range(len(nums)):
            num = nums[i]
            if num in dic: 
               j = dic[num]
               if abs(j - i) <= k:
                  return True
            else : 
                dic[num] = i
        return False
                

        