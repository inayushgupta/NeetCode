class Solution:
    def diffWaysToCompute(self, expression: str) -> list[int]:

        warehouse = {}

        def calculator(num1, num2, operator):
            match operator:
                case '+':
                    return num1 + num2
                case '-':
                    return num1 - num2
                case '*':
                    return num1 * num2
        
        def findcombinations(start, end):

            key = expression[start:end]

            if key in warehouse:
                return warehouse[key]
            
            warehouse[key] = []
            
            for i in range(start, end):

                if expression[i] in "*-+":
                    operator = expression[i]
                    left_side = findcombinations(start, i)
                    right_side = findcombinations(i+1, end)
                
                    for l in left_side:
                        for r in right_side:
                            warehouse[key].append(calculator(l, r, operator))

            if not warehouse[key]:
                warehouse[key].append(int(key))
            
            return warehouse[key]

        findcombinations(0, len(expression))
        print(warehouse)
        return warehouse[expression]   

                

