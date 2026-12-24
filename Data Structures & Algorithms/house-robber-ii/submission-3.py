class Solution:
    def rob(self, nums: List[int]) -> int:
        dp1 = [0] * len(nums)
        dp2 = [0] * (len(nums) - 1)

        if len(dp1) == 1:
            return nums[0]
        elif len(dp2) == 1:
            return max(nums[0], nums[1])

        dp1[1] = nums[1]
        for i in range(2, len(nums)):
            dp1[i] = max(dp1[i-1], dp1[i-2] + nums[i])
        
        dp2[0] = nums[0]
        dp2[1] = max(nums[0], nums[1])
        for i in range(2, len(nums) - 1):
            dp2[i] = max(dp2[i-1], dp2[i-2] + nums[i])
        
        return max(dp1[-1], dp2[-1])