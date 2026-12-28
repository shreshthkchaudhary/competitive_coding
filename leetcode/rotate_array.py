class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        k%=len(nums)
        def rev (l, h):
            while l < h:
                nums[l], nums[h] = nums[h], nums[l]
                l+=1
                h-=1
        rev(0,len(nums)-1)
        rev(0,k-1)
        rev(k,len(nums)-1)
































        # n = len(nums)
        # k %= n
        # def rev (l, r):
        #     while l < r:
        #         nums[l], nums[r] = nums[r], nums[l]
        #         l += 1
        #         r -= 1
        # rev (0, n-1)
        # rev (0, k-1)
        # rev (k, n-1)
























        # n=len(nums)
        # for i in range(k%n):
        #     nums.insert(0,nums[n-1])
        #     nums.pop(n)


        # n = len(nums)
        # k %= n

        # def reverse(left: int, right: int) -> None:
        #     while left < right:
        #         nums[left], nums[right] = nums[right], nums[left]
        #         left += 1
        #         right -= 1

        # reverse(0, n - 1)
        # reverse(0, k - 1)
        # reverse(k, n - 1)
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        # n=len(nums)-1
        # for i in range(k):
        #     nums.insert(0,nums[n])
        #     nums.pop(n+1)

        # return nums

        # n=len(nums)
        # if n>k:
        #     for i in range(k):
        #         nums.insert(0,nums[n-1])
        #         nums.pop(n)
        # elif n<=k:
        #     for i in range(k%n):
        #         nums.insert(0,nums[n-1])
        #         nums.pop(n)

        # return nums

nums = [1, 2, 3, 4, 5, 6, 7]
Solution().rotate(nums, 3)
print(nums)  # [5, 6, 7, 1, 2, 3, 4]