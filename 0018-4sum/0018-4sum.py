class Solution(object):
    def fourSum(self, nums, target):
       mylist=[]
       n=len(nums)
       nums.sort()
       for i in range(0,n-3):
          if(i>0 and nums[i]==nums[i-1]):
            continue
          for j in range(i+1,n-2):
            if(j>i+1 and nums[j]==nums[j-1]):
               continue
            start=j+1
            end=n-1
            while(start<end):
                curr_sum=nums[i]+nums[j]+nums[start]+nums[end]
                if(curr_sum==target):
                    mylist.append([nums[i],nums[j],nums[start],nums[end]])
                    while(start<end and nums[start]==nums[start+1]):
                        start+=1
                    while(start<end and nums[end]==nums[end-1]):
                        end-=1
                    start+=1
                    end-=1
                elif(curr_sum<target):
                    start+=1
                else:
                    end-=1
       return mylist            
