class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l, r = max(weights), sum(weights)
        res = sum(weights)

        while l <= r:
            weight = (l + r) // 2
            curDays = 1
            cur = 0
            for i in range(len(weights)):
                if cur + weights[i] > weight:
                    curDays += 1
                    cur = 0
                cur += weights[i]
            if curDays <= days:
                res = min(res, weight)
                r = weight - 1
            else:
                l = weight + 1
        return res

