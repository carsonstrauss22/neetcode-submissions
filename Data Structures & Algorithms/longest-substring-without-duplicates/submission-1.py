class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        left = 0 
        right = 0
        answer = 0

        while right < len(s):
            if s[right] in s[left:right]:
                left += 1
            else:
                answer = max(answer, right - left + 1)
                right +=1

        return answer