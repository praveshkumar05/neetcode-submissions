class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:

        dic = defaultdict(int)

        for i in range(len(nums)):
            num = nums[i]
            if dic[num] != 0 and abs(dic[num] - (i + 1)) <= k :
                  return True
            else : 
                dic[num] = i + 1
        return False
                

        