class Solution:
    def isValid(self, s: str) -> bool:
        closingBrackets = { "}": "{", ")" : "(", "]": "["}
        stack = []
        for b in s:
            if stack and b in closingBrackets:
                if stack[-1] == closingBrackets[b]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(b)
        return len(stack) == 0