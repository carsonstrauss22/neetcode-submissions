class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        groups = {}

        for string in strs:
            anagram = "".join(sorted(string))
            if anagram not in groups:
                groups[anagram] = [string]
            else:
                groups[anagram].append(string)

        return list(groups.values())


        

                

        