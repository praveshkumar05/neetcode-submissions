class Solution:
    def trap(self, height: List[int]) -> int:

        n = len(height)
        low = 0
        lastTowerpos = 0
        currentArea = 0
        totalTrap = 0
        for i in range(n):
            if height[i] >= low:
               breadth = i - lastTowerpos - 1
               totalTrap += (low * breadth - currentArea)
               low = height[i]
               lastTowerpos = i 
               currentArea = 0
            else:
                currentArea += height[i]
        
        low = 0
        lastTowerpos = n - 1
        currentArea = 0
        for i in range(n - 1, -1 , -1):
            if height[i] > low:

               breadth = lastTowerpos - i - 1
               totalTrap += (low * breadth - currentArea)
               low = height[i]
               lastTowerpos = i 
               currentArea = 0
            else:
                currentArea += height[i]
            
        return totalTrap
        






        