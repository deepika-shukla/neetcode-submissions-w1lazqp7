class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        l = 1

        for r in range(1, len(nums)):
            # find diffrent number
            if nums[r] != nums[r-1]:
                # insert of l index
                nums[l] = nums[r]
                l += 1
        
        return l # l will tell how many unique number we had