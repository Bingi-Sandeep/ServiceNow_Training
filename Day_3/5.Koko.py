#875 Koko eating Bananas
def minEatingSpeed(piles, h):
        left, right = 1, max(piles)
        while left < right:
            mid = (left + right) // 2
            hrs = 0
            for p in piles:
                hrs += (p + mid - 1) // mid
            if hrs <= h:
                right = mid
            else:
                left = mid + 1
        return left
print(minEatingSpeed([3,6,7,11], 8))

