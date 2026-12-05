from functools import reduce 
import operator

class Solution:
    def arraySign(self, nums: List[int]) -> int:
        
        pro = reduce(operator.mul, nums)
        print(pro)
        return 0 if not pro else pro // abs(pro)