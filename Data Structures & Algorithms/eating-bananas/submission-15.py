class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        L, R, k = 1, max(piles), max(piles)

        while L <= R:
            mid = (L + R) // 2

            total = 0 
            for p in piles:
                total += p // mid
                total += 1 if p % mid != 0 else 0

            if total > h:
                L = mid + 1
            else:
                k = mid
                R = mid - 1

        return k