class Solution:
    def search(self, nums: list[int], target: int) -> int:
        low=0
        high=len(nums)-1
        ans=-1
        while(low<=high):
            mid=low+(high-low)//2
            if(nums[mid]==target):
                return mid
            if(nums[mid]<nums[high]):
                if(nums[mid]<=target and nums[high]>=target):
                    low=mid+1
                else:
                    high=mid-1
            else:
                if(nums[mid]>target and nums[low]<=target):
                    high=mid-1
                else:
                    low=mid+1
        return ans

        