class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        seen = set()
        seen1 = dict()

        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False


        