class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        substring = set()
        left = 0
        longest = 0

        for right, char in enumerate(s):
            while char in substring:
                substring.remove(s[left])
                left += 1

            substring.add(char)
            longest = max(right - left + 1, longest)

        return longest