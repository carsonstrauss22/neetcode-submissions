class Solution:
    def isValid(self, s: str) -> bool:

        charStack = []

        matching = {
            '}' : '{',
            ')' : '(',
            ']' : '['
        }

        for c in s:
            if c in "({[":
                charStack.append(c)
            else:
                if not charStack:
                    return False

                if charStack[-1] != matching[c]:
                    return False

                charStack.pop()

        return not charStack
        