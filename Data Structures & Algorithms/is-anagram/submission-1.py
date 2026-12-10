class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        s = "".join(sorted(s))
        t = "".join(sorted(t))

        n, m = len(s), len(t)
        if n != m :
            return False

        short = min(n, m)

        j = 0
        for i in range(short):
            if s[i] != t[j]:
                return False
            j += 1
        


        return True