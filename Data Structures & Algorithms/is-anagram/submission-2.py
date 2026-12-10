class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        n , m = len(s), len(t)
        if n != m:
            return False

        dic1, dic2 = {}, {}

        for ch in s:
            dic1[ch] = dic1.get(ch, 0) + 1
        for ch in t:
            dic2[ch] = dic2.get(ch, 0) + 1
        
       
        for ch in t:
            if dic1.get(ch) != dic2.get(ch):
                return False


        return True