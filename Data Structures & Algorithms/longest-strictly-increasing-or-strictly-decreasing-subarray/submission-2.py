class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        
        inc, dec, longest = 1, 1, 1

        prev = nums[0]

        for i in range(1, len(nums)):
            
            curr = nums[i]

            if curr > prev:
                inc, dec = inc + 1, 1
            elif curr < prev:
                dec, inc = dec + 1, 1
            else:
                dec, inc = 1, 1
            prev = curr

            longest = max(longest, dec, inc)

        return longest