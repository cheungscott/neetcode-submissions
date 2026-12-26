class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2 != 0:
            return False
        dp = set()
        dp.add(0)
        target = sum(nums) // 2

        for n in nums:
            nextDP = dp.copy()
            for m in dp:
                if n + m == target:
                    return True
                elif n + m <= target:
                    nextDP.add(n + m)
            dp = nextDP
        return False