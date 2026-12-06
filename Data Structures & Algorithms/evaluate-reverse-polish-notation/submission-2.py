class Solution:
    def is_int(self, s: str) -> bool:
        try:
            int(s)
            return True
        except ValueError:
            return False


    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for i in tokens:
            if self.is_int( i):
                stack.append(i)
            else:
                t1 = stack.pop()
                t2 = stack.pop()
                if i == "+":    
                    stack.append(int(t1) + int(t2))
                elif i == "-":
                    stack.append(int(t2) - int(t1))
                elif i == "*":
                    stack.append(int(t2) * int(t1))
                else: 
                    stack.append(int(t2) / int(t1))
        return int(stack[0])