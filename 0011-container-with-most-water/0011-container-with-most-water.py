class Solution(object):
    def maxArea(self, height):
        n=len(height)
        left=0
        right=n-1
        best_area=0
        while(left<right):
            width=right-left
            if(height[left]<height[right]):
                min_val=height[left]
            else:
                min_val=height[right]
            curr_area=width*min_val
            if(curr_area>best_area):
                best_area=curr_area
            if(height[left]>height[right]):
                right-=1
            else:
                left+=1
        return best_area

        