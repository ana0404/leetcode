class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        result = []
        for i in range(len(nums)-1):
            if nums[i] != nums[i+1]:
                result.append(nums[i])
                
                # result.append(nums[i]+1)
        result.append(nums[-1])
        # print(i,nums[i],nums[i+1],result) 
        for j in range(len(result)):
            nums[j] = result[j]
        return len(result) 
            
       

        