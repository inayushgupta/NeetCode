class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        
        inc = [nums[0]]
        dec = [nums[0]]

        longest = 1
        prev = nums[0]

        for i in range(1, len(nums)):
            
            curr = nums[i]

            if curr > prev:
                inc.append(curr)
                dec.clear()
                dec.append(curr)
            elif curr < prev:
                dec.append(curr)
                inc.clear()
                inc.append(curr)
            else:
                inc.clear()
                dec.clear()
                inc.append(curr)
                dec.append(curr)

            prev = curr

            longest = max(longest, len(dec), len(inc))

        
        return longest





