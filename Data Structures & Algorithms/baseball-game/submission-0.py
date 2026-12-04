class Solution:
    def calPoints(self, operations: List[str]) -> int:
        
        score = 0
        stack = []

        for num in operations:
            match num:
                case '+':
                    stack.append(stack[-1] + stack[-2])
                case 'C':
                    stack.pop()
                case 'D':
                    stack.append(stack[-1] * 2)
                case _:
                    stack.append(int(num))

        return sum(stack)


