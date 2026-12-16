class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        if k <= 1:
            return 0
        product = 1
        left = 0
        count = 0

        for right in range(len(nums)):
            product *= nums[right]          # LINE A: add the new number
            while product >= k:             # LINE B: is the window too big?
                product //= nums[left]      # LINE C: remove the leftmost number
                left += 1                   # LINE D: move the left edge
            count += right - left + 1       # LINE E: count
        return count
        