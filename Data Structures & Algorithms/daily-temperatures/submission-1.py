class point:
    index = 0
    value = 0
    def __init__(self, index, value):
        self.index = index
        self.value = value


class Solution:
    def dailyTemperatures(self, tt: List[int]) -> List[int]:

        stack = []
        l = len(tt)
        ans = [0] * l

        for k, v in enumerate(tt):
            tmp = point(k, v)
            if len(stack) ==  0:
                stack.append(tmp)
            else:
                while True:
                    # print(f"hello{ans} {len(stack)}")
                    if len(stack) == 0:
                        break
                    top = stack[-1]
                    if tmp.value > top.value:
                        ans[top.index] = k - top.index
                        stack.pop()
                    else:
                        break
                
                stack.append(tmp)
                # print(f"123 {len(stack)}")
        
        return ans
                

        