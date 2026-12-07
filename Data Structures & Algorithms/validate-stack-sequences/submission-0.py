class Solution:
    def validateStackSequences(self, pushed: List[int], popped: List[int]) -> bool:
        
        stack = []
        push, pop = 0, 0

        while push < len(pushed):

            stack.append(pushed[push])
            push += 1

            while stack and pop < len(popped) and popped[pop] == stack[-1]:
                stack.pop()
                pop += 1

        return pop == len(popped)

