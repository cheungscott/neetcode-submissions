class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2 != 0:
            return False
        dp = set()
        dp.add(0)
        target = sum(nums) // 2

        for n in nums:
            nextDP = set()
            for m in dp:
                nextDP.add(m)
                if n + m <= target:
                    nextDP.add(n + m)
            dp = nextDP
        return True if target in dp else False