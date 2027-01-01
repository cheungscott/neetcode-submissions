class Solution:
    def maximumScore(self, nums: List[int], k: int) -> int:
        l, r = k, k
        res = nums[k]
        curMin = nums[k]

        while l > 0 or r < len(nums) - 1:
            left = nums[l-1] if l > 0 else 0
            right = nums[r + 1] if r < len(nums) - 1 else 0

            if left > right:
                l -= 1
                curMin = min(curMin, nums[l])
            else:
                r += 1
                curMin = min(curMin, nums[r])
            res = max(res, curMin * (r - l + 1))
        return res
