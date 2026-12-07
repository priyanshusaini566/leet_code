class Solution(object):
    def findMin(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        left=0
        right=len(nums)-1
        mid=(left+right)//2

        if nums[mid]>nums[right]:
            min=nums[mid]
            for i in range(mid,len(nums)):
                if nums[i]<min:
                    min=nums[i]

        else:
            min=nums[mid]
            for i in range(0,mid):
                if nums[i]<min:
                    min=nums[i]

        return min

        