class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        dic = {}
        for ch in s:
            dic[ch] = dic.get(ch, 0) + 1
        for ch in t:
            dic[ch] = dic.get(ch, 0) - 1
        
        for key, value in dic.items():
            if value != 0:
                return False

        return True