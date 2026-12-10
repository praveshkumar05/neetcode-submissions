class Solution:
    def minWindow(self, s: str, t: str) -> str:

        window = Counter()
        need = Counter(t)
        left = 0
        ans = ""
        l, r = -1e6, 1e6
        def is_valid():
            for key, count in need.items():
                if window.get(key, -1) < count:
                    return False
            return True
        for right in range(len(s)):
            window[s[right]] += 1
            if need[s[right]] == 0 or window[s[right]] < need[s[right]]:
                continue
            while left <= right and is_valid():
                if (r - l) > (right - left):
                    l, r = left, right
                window[s[left]] -=1
                left += 1

        if l == -1e6:
            return ""
        return s[l: r + 1]
            