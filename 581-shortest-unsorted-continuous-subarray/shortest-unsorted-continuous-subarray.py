class Solution:
    def findUnsortedSubarray(self, nums: list[int]) -> int:
        sort = sorted(nums)

        l = 0
        r = len(nums)-1
        while l<=r and nums[l] == sort[l]:
            l+=1

        while l<=r and nums[r] == sort[r]:
            r-=1
        return r-l+1
        