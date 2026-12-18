class Solution:
    def findUnsortedSubarray(self, nums: list[int]) -> int:
     

        

        n = len(nums)
        max_seen = float('-inf')   # smaller than any number
        min_seen = float('inf')    # bigger than any number
        end = -1
        start = 0

        for i in range(n):
            # left -> right: find the right edge
            if nums[i] < max_seen:
                end = i
            else:
                max_seen = nums[i]

            # right -> left: find the left edge
            j = n - 1 - i
            if nums[j] > min_seen:
                start = j
            else:
                min_seen = nums[j]

        return end - start + 1