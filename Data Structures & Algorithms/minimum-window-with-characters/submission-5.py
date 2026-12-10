class Solution:
    def minWindow(self, s: str, t: str) -> str:

        counterT = {}
        counterS = {}
        for ch in t:
            counterT[ch] = counterT.get(ch, 0) + 1
        
        left, right = 0, 0 
        substringFound = False
        leftBoundary, rightBoundary = -1, -1
        while right < len(s):
            currRight = s[right]
            counterS[currRight] = counterS.get(currRight, 0) + 1
            if currRight not in counterT:
                right += 1
                continue
            elif counterT[currRight] > counterS[currRight]:
                right += 1
                continue
                 
            while left <= right:
                if substringFound:
                    currLeft = s[left]
                    counterS[currLeft] -= 1
                    BreakThisLoop = False
                    for key, value in counterT.items():
                        if counterS.get(key, -1) < value:
                            BreakThisLoop = True
                            break

                    if BreakThisLoop:
                        counterS[currLeft] += 1
                        break         
                    left += 1
                    if  (rightBoundary - leftBoundary) > (right - left):
                        leftBoundary, rightBoundary = left, right
   
                else: 
                    BreakThisLoop = False
                    for key, value in counterT.items():
                        if counterS.get(key, -1) < value:
                            BreakThisLoop = True
                            break
                    if BreakThisLoop:
                        break
                    substringFound = True
                    leftBoundary, rightBoundary = left, right
            right += 1
        
        if leftBoundary == -1 :
            return ""
        return s[leftBoundary:rightBoundary + 1]


                    


                
                
                
            

                     
                






        