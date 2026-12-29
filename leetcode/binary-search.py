class Solution:
    def search(self, nums: list[int], target: int) -> int:
        l,h=0,len(nums)-1
        while l<=h:
            m=(l+h)//2
            if nums[m]==target:
                return m
            elif nums[m]<target:
                l=m+1
            else:
                h=m-1

        return -1


result=Solution()
print(result.search([-1,0,3,5,9,12],9))