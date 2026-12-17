class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:

        count = 0
        currSum = 0
        subarrayCount = 0
        for i in range(len(arr)):  
            currSum = (currSum + arr[i])
            count += 1 
            if count == k:
                avg = currSum/k
                if avg >= threshold:
                    subarrayCount += 1
                currSum -= arr[i - k + 1]
                count -= 1
        return subarrayCount


        