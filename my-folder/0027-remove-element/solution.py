class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        i = 0 
        j = len(nums)
        while i < j:
            if nums[j - 1] == val:
                j -= 1
                continue
            if nums[i] == val:
                nums[i],nums[j - 1] = nums[j - 1], nums[i]
                j -= 1
            i += 1
   
        return j
            
