class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:

        dq = deque()
        left , right = 0, 0
        count = k
        ans = []
        while right < len(nums):     
            while dq:             
                    currRight = dq.pop()
                    if nums[currRight] > nums[right]:
                        dq.append(currRight)
                        break

            dq.append(right)
            right += 1
            if count > 0:
                count -= 1
            if count == 0:
                leftMost = dq[0]
                ans.append(nums[leftMost])

                if (right - leftMost + 1) > k:
                    dq.popleft()
        return ans
            

            
            


            




                    






        