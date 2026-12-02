class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {")": "(", "}": "{", "]": "["}

        for char in s:
            if char in pairs:
                if not stack or stack.pop() != pairs[char]:
                    return False
            else: 
                stack.append(char)

        return not stack

        # stack = []
        # openers = "(", "{", "["


        # for char in s:
        #     if char in openers:
        #         stack.append(char)
        #         continue 
        #     if len(stack) > 0:
        #         if stack[-1] == "(" and char == ")":
        #             stack.pop()
        #         elif stack[-1] == "{" and char == "}":
        #             stack.pop()
        #         elif stack[-1] == "[" and char == "]":
        #             stack.pop()
        #         else:
        #             return False
        #     else:
        #         return False


        # return not stack