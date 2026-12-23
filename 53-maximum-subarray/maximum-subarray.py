class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        l = 0 
        r = 0 
        curr = 0 
        best = float('-inf')

        for r in range(len(nums)):
            curr = curr + nums[r]

            best = max(best,curr)

            if curr < 0 :
                curr = 0
            
                l = l+1
        
        sub = nums[l:r + 1]
        print("subarray:", sub, "| elements:", len(sub))
        return best
        