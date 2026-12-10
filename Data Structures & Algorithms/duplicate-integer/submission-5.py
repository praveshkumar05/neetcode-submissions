class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        seen = set()
        seen1 = dict()

        for num in nums:
            if num in seen1:
                return True
            seen1[num] = 1
        return False


        