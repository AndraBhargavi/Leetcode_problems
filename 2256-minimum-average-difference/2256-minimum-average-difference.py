class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n=len(nums)
        if n<=1:
            return 0
        pre_sum=0
        for i in nums:
            pre_sum+=i
        
        mini=float('inf')
        sum1=0
        ans=-1
        for i in range(len(nums)):
            sum1+=nums[i]
            pre_sum-=nums[i]
            if pre_sum==0:
                avg = abs((sum1 // (i+1)) - 0)
            else:
                avg=abs((sum1//(i+1))-(pre_sum//(n-(i+1))))
            if avg<mini:
                mini=avg
                ans=i
        return ans

        