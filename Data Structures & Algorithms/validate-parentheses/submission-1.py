class Solution:
    def isValid(self, s: str) -> bool:
        ret = False

        stack = []

        for ch in s:
            if ch == '(' or ch == '{' or ch == '[':
                stack.append(ch)
            else:
                if len(stack) == 0:
                    return False
                top = stack[-1]
                if (top == '(' and ch == ')') or (top == '{' and ch == '}') or (top == '[' and ch == ']'):
                    stack.pop()
                else:
                    return False
        if len(stack) == 0:
            return True
        return ret
        