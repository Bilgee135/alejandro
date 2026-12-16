class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        length, L, chars = 0, 0, set()

        for R in range(len(s)):
            
            while s[R] in chars:
                
                chars.remove(s[L])
                L += 1
            
            chars.add(s[R])
            length = max(length, len(chars))

        return length
