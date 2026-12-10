class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        seen = set()
        seen1 = {}

        for num in nums:
            if num in seen1:
                return True
            seen1[num] = 1
        return False


        