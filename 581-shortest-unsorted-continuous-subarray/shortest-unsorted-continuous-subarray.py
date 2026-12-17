class Solution:
    def findUnsortedSubarray(self, nums: list[int]) -> int:
        l = 0
        r = len(nums)-1
        s = sorted(nums)
        n = len(nums)

        

        while l<n and nums[l] == s[l]:
            l+=1
            print(l)

        if l ==n:
            return 0

        while r>0 and nums[r] == s[r]:
            r-=1
            print(r)
        return r-l+1