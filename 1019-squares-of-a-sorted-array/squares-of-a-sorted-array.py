class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        n = len(nums)
        arr = [0]*n
        pos = n-1
        l = 0
        r = n-1 

        while l<=r:
            if abs(nums[l]) > abs(nums[r]):
                arr[pos] = nums[l]**2
                l+=1

            else:
                arr[pos] = nums[r]**2
                r-=1
            pos=pos-1
        return arr
