from math import prod
import operator

class Solution:
    def arraySign(self, nums: List[int]) -> int:
        
        pro = prod(nums)
        return 0 if not pro else -1 if pro < 0 else 1