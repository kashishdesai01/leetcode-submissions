class Solution:
    def firstUniqChar(self, s: str) -> int:
        unique = defaultdict(int)

        for char in s:
            unique[char] = unique.get(char, 0) + 1

        for c in range(len(s)):
            if unique[s[c]] == 1:
                return c
        return -1
        

        