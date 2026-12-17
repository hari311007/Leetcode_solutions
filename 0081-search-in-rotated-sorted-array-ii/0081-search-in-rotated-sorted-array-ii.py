class Solution:
    def search(self, nums: list[int], target: int) -> bool:
        n=len(nums)
        l=0
        r=n-1
        while l<=r:
            mid=(l+r)//2
            
            if nums[mid]==target:
                return True
            if nums[l] == nums[mid] == nums[r]:
                       l += 1
                       r -= 1
            elif nums[mid]>nums[r]: #left side sorted so search in there
                if(nums[l]<=target<nums[mid]):
                    r=mid-1
                else:
                    l=mid+1
                
            else:#right side sorted
                if nums[mid] < target <= nums[r]:
                     l = mid + 1
                else:
                     r = mid - 1
        return False

        
        