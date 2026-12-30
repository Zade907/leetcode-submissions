class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        1,1,2
        i = 0 
        n = len(nums)
        j = 1 
        while j < n:
            if nums[i] == nums[j]:
                j += 1
                continue
            nums[i + 1], nums[j] = nums[j], nums[i + 1]
            i += 1
            j += 1
        print(nums)
        return i + 1

